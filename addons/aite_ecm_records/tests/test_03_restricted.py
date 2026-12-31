# -*- coding: utf-8 -*-
"""La conservation ne contourne pas les dossiers réservés (S-11)."""
import importlib.util
from unittest.mock import patch

from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged
from odoo.tools import file_path


@tagged('post_install', '-at_install', 'aite_ecm_records')
class TestRestrictedRecords(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        base = 'aite_courrier_base.group_'
        cls.agent, cls.archivist, cls.manager = (
            cls.env['res.users'].with_context(no_reset_password=True).create({
                'name': g, 'login': "res_" + g, 'email': "res_%s@aite.test" % g,
                'groups_id': [(6, 0, [cls.env.ref(base + g).id])]})
            for g in ('agent', 'archive', 'manager'))
        cls.closed = cls.env['aite.ecm.folder'].create({
            'name': "Réservé", 'read_group_ids': [
                (6, 0, [cls.env.ref(base + 'manager').id])]})
        cls.open = cls.env['aite.ecm.folder'].create({'name': "Commun"})
        cls.secret, cls.common = cls.env['aite.ecm.document'].create([
            {'name': "Réservé", 'folder_id': cls.closed.id},
            {'name': "Commun", 'folder_id': cls.open.id}])
        (cls.secret | cls.common).write(
            {'retention_state': 'expired', 'final_fate': 'destroy'})
        cls.env.flush_all()

    def _titles(self, slip, user):
        self.env.flush_all()
        self.env.invalidate_all()
        return set(self.env['aite.ecm.disposition.line'].with_user(user).search(
            [('disposition_id', '=', slip.id)]).mapped('title'))

    def test_01_slip_follows_the_documents(self):
        Slip = self.env['aite.ecm.disposition']
        slip = Slip.with_user(self.archivist).create({})
        slip.action_collect()
        self.assertEqual(self._titles(slip, self.manager) & {
            "Réservé", "Commun"}, {"Commun"})
        slip.sudo().unlink()
        slip = Slip.with_user(self.manager).create({})
        slip.action_collect()
        slip.line_ids.filtered(
            lambda l: l.document_id not in self.secret | self.common).unlink()
        for step in ('before', 'after'):
            with self.subTest(step=step):
                self.assertEqual(self._titles(slip, self.manager),
                                 {"Réservé", "Commun"})
                for user in (self.agent, self.archivist):
                    self.assertEqual(self._titles(slip, user), {"Commun"})
            if step == 'before':
                slip.action_submit()
                slip.action_approve()
                slip.action_execute()
        self.assertFalse((self.secret | self.common).exists())
        certificate = slip.certificate_document_id
        if certificate:
            self.assertEqual(certificate.confidentiality_code, 'CONF')

    def test_02_fate_of_a_document_one_cannot_open(self):
        for name in ('action_retention_keep', 'action_retention_extend'):
            with self.assertRaises(AccessError):
                getattr(self.secret.with_user(self.archivist), name)()
        self.common.with_user(self.archivist).action_retention_keep()
        self.assertEqual(self.common.retention_state, 'permanent')

    def test_03_deleted_outside_the_slip(self):
        slip = self.env['aite.ecm.disposition'].with_user(
            self.manager).create({})
        slip.action_collect()
        (self.secret | self.common).with_user(self.manager).unlink()
        self.assertLessEqual({"Réservé", "Commun"},
                             self._titles(slip, self.manager))
        titles = self._titles(slip, self.agent)
        self.assertIn("Commun", titles)
        self.assertNotIn("Réservé", titles)

    def test_04_upgrade_of_an_executed_slip(self):
        """Lignes et certificat d'un ancien bordereau, même archivé."""
        internal = self.env.ref('aite_courrier_base.confidentiality_internal')
        certificate = self.env['aite.ecm.document'].create({
            'name': "Certificat", 'folder_id': self.open.id,
            'confidentiality_id': internal.id})
        certificate.add_version("c.pdf", b'JVBERi0xLjQ=')
        certificate.action_mark_final()
        certificate.action_mark_archived()
        slip = self.env['aite.ecm.disposition'].create({
            'certificate_document_id': certificate.id, 'line_ids': [
                (0, 0, {'reference': "R1", 'title': "Sanction",
                        'folder': self.closed.complete_name}),
                (0, 0, {'reference': "R2", 'title': "Facture",
                        'folder': self.open.complete_name})]})
        path = file_path(
            'aite_ecm_records/migrations/18.0.2.1.3/post-migrate.py')
        spec = importlib.util.spec_from_file_location('post_migrate', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.env.flush_all()
        module.migrate(self.cr, '18.0.2.1.2')
        self.assertEqual(self._titles(slip, self.agent), {"Facture"})
        self.assertEqual(certificate.confidentiality_code, 'CONF')


@tagged('post_install', '-at_install', 'aite_ecm_records')
class TestSlipCompanies(TransactionCase):
    """Un bordereau ne cite les documents que dans leur société."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.here = cls.env.company
        cls.other = cls.env['res.company'].create({'name': "Autre société"})
        cls.agent = cls._user('agent', cls.here)
        cls.local = cls._user('manager', cls.here)
        cls.boss = cls._user('manager', cls.here | cls.other, 'deux')
        cls.near, cls.away = cls.env['aite.ecm.document'].create([
            {'name': "Ici", 'company_id': cls.here.id},
            {'name': "Ailleurs", 'company_id': cls.other.id}])
        cls.boss_env = cls.env(user=cls.boss.id, context=dict(
            cls.env.context,
            allowed_company_ids=(cls.here | cls.other).ids))

    @classmethod
    def _user(cls, role, companies, suffix=''):
        login = 'bordereau_%s%s' % (role, suffix)
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': '%s@aite.test' % login,
            'company_id': cls.here.id, 'company_ids': [(6, 0, companies.ids)],
            'groups_id': [(6, 0, [cls.env.ref(
                'aite_courrier_base.group_' + role).id])]})

    def _slip(self, docs):
        slip = self.boss_env['aite.ecm.disposition'].create({'line_ids': [
            (0, 0, {'document_id': doc.id, 'reference': doc.reference,
                    'title': doc.name}) for doc in docs]})
        slip.action_submit()
        return slip

    def _titles(self, slip, user):
        self.env.flush_all()
        self.env.invalidate_all()
        return set(self.env['aite.ecm.disposition.line'].with_user(user).search(
            [('disposition_id', '=', slip.id)]).mapped('title'))

    def _as_local(self, records):
        return records.with_user(self.local).with_context(
            allowed_company_ids=self.here.ids)

    def _execute(self, slip):
        with patch.object(type(self.env['ir.actions.report']),
                          '_render_qweb_pdf',
                          lambda *args, **kwargs: (b'%PDF-1.4', 'pdf')):
            slip.action_execute()
        return slip.sudo().certificate_document_id

    def test_10_before_and_after_destruction(self):
        common = self.env['aite.ecm.document'].create(
            {'name': "Commun", 'company_id': False})
        slip = self._slip(self.away | common)
        for step in ('before', 'after'):
            with self.subTest(step=step):
                for user in (self.agent, self.local):
                    self.assertEqual(self._titles(slip, user), {"Commun"})
                self.assertEqual(self._titles(slip, self.boss),
                                 {"Commun", "Ailleurs"})
                self.assertEqual(self._as_local(slip).line_count, 2)
            if step == 'before':
                slip.action_approve()
                certificate = self._execute(slip)
        # Le certificat cite les titres : il reste avec les documents.
        self.assertEqual(certificate.company_id, self.other)
        self.assertFalse(self.env['aite.ecm.document'].with_user(
            self.local).search([('id', '=', certificate.id)]))

    def test_11_only_what_one_sees_in_full(self):
        """Ni validation, ni exécution, ni suppression à l'aveugle."""
        slip = self._slip(self.away)
        local = self._as_local(slip)
        for action in ('action_approve', 'unlink'):
            with self.assertRaises(UserError):
                getattr(local, action)()
        slip.action_approve()
        for user in (self.local, self.boss):
            with self.assertRaises(UserError):
                slip.with_user(user).with_context(
                    allowed_company_ids=self.here.ids).action_execute()
        self.assertEqual(slip.state, 'approved')
        self.assertTrue(self.away.exists())

    def test_12_one_company_per_slip(self):
        slip = self._slip(self.near | self.away)
        with self.assertRaises(UserError):
            slip.action_approve()
        slip.sudo().state = 'approved'
        with self.assertRaises(UserError):
            slip.action_execute()
        self.assertTrue((self.near | self.away).exists())
        slip.action_cancel()
        # Annulé, il libère ses documents ; on les rassemble par société, et
        # rassembler deux fois donne le même résultat.
        common, taken = self.env['aite.ecm.document'].create([
            {'name': "Commun", 'company_id': False}, {'name': "Déjà pris"}])
        self._slip(taken)
        docs = self.near | self.away | common | taken
        docs.sudo().write(
            {'retention_state': 'expired', 'final_fate': 'destroy'})
        for company, doc in ((self.here, self.near | common),
                             (self.other, self.away)):
            new = self.boss_env['aite.ecm.disposition'].with_context(
                allowed_company_ids=(company | self.here | self.other).ids
            ).create({})
            for _click in range(2):
                new.action_collect()
                self.assertEqual(new.line_ids.document_id & docs, doc)
        # Le bordereau d'une autre société ne se complète pas à l'aveugle.
        self.env.flush_all()
        self.env.invalidate_all()
        with self.assertRaises(UserError), self.cr.savepoint():
            self._as_local(new).action_collect()
        self.assertEqual(new.line_ids.document_id & docs, self.away)

    def test_17_mixed_slip_after_a_purge(self):
        """Un document détruit entre-temps compte encore dans le mélange."""
        slip = self._slip(self.near | self.away)
        self.away.sudo().unlink()
        self.env.invalidate_all()
        with self.assertRaises(UserError):
            slip.action_approve()
        with self.assertRaises(AccessError):
            slip.with_user(self.agent).with_context(
                allowed_company_ids=self.here.ids).unlink()

    def test_13_partial_copy_says_so(self):
        slip = self._slip(self.near | self.away)
        report = self.env.ref('aite_ecm_records.report_disposition')
        for user, partial in ((self.local, True), (self.boss, False)):
            self.env.flush_all()
            self.env.invalidate_all()
            html = report.with_user(user)._render_qweb_html(
                report.report_name, slip.ids)[0].decode()
            self.assertEqual("Exemplaire partiel" in html, partial)
            self.assertEqual("Ailleurs" in html, not partial)

    def test_14_system_fields(self):
        """Ce qui décide de la lecture d'une ligne ne s'écrit pas."""
        line = self._as_local(self._slip(self.near).line_ids)
        line.write({'title': "Libre"})
        for vals in ({'company_id': self.other.id}, {'restricted': True},
                     {'destroyed': True}, {'sha256': "x"}):
            with self.assertRaises(AccessError):
                line.write(vals)

    def test_15_upgrade(self):
        """Société d'origine inconnue : lignes et certificat aux managers."""
        certificate = self.env['aite.ecm.document'].create(
            {'name': "Certificat"})
        slip = self.env['aite.ecm.disposition'].create({
            'certificate_document_id': certificate.id, 'line_ids': [
                (0, 0, {'reference': "ANCIEN", 'title': "Ancien",
                        'destroyed': True}),
                (0, 0, {'document_id': self.near.id, 'title': "Ici",
                        'reference': self.near.reference})]})
        old = slip.line_ids.filtered('destroyed')
        self.assertEqual(self._titles(slip, self.agent), {"Ancien", "Ici"})
        spec = importlib.util.spec_from_file_location('post_migrate', file_path(
            'aite_ecm_records/migrations/18.0.2.2.2/post-migrate.py'))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        # Une seule société : la ligne lui revient, rien d'autre ne change.
        Company = type(self.env['res.company'])
        with patch.object(Company, 'search', lambda *a, **k: self.here):
            module.migrate(self.cr, '18.0.2.2.1')
        self.assertEqual((old.company_id, old.restricted), (self.here, False))
        self.assertEqual(certificate.confidentiality_code, 'INT')
        old.company_id = False
        module.migrate(self.cr, '18.0.2.2.1')
        self.assertEqual(self._titles(slip, self.agent), {"Ici"})
        self.assertEqual(self._titles(slip, self.local), {"Ancien", "Ici"})
        self.assertEqual(certificate.confidentiality_code, 'CONF')

    def test_16_reviewer_can_open_the_document(self):
        rule = self.env['aite.ecm.retention.rule'].create({
            'name': "Revue", 'review_user_id': self.local.id})
        self.away.write({'owner_id': self.agent.id})
        self.away.retention_rule_id = rule
        reviewer = self.away._retention_reviewer()
        self.assertNotIn(reviewer, self.local | self.agent)
        self.assertTrue(reviewer and self.away._can_open(reviewer))
        self.away.owner_id = self.boss
        self.assertEqual(self.away._retention_reviewer(), self.boss)

    def test_18_review_changes_hands(self):
        """La tâche planifiée confie la revue à qui peut ouvrir le document."""
        self.env['aite.ecm.retention.rule'].search([]).active = False
        rule = self.env['aite.ecm.retention.rule'].create({
            'name': "Revue", 'review_user_id': self.local.id})
        docs = self.near | self.away
        docs.write({'retention_rule_id': rule.id, 'owner_id': self.agent.id})
        Document = type(self.env['aite.ecm.document'])

        def review(doc):
            docs.write({'retention_state': 'expired', 'final_fate': 'review'})
            with patch.object(Document, '_retention_recompute',
                              lambda *args, **kwargs: 0):
                self.env['aite.ecm.document']._cron_retention()
            return doc.activity_ids.filtered(
                lambda a: a.summary.startswith("[Conservation]"))

        self.assertEqual(review(self.near).user_id, self.local)
        self.assertNotIn(review(self.away).user_id, self.local | self.agent)
        self.assertEqual(len(review(self.near)), 1)
        self.near.company_id = self.other
        activity = review(self.near)
        self.assertEqual(len(activity), 1)
        self.assertTrue(self.near._can_open(activity.user_id))
        self.assertNotEqual(activity.user_id, self.local)
