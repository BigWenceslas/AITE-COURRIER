# -*- coding: utf-8 -*-
"""La conservation ne contourne pas les dossiers réservés (S-11)."""
import importlib.util

from odoo.exceptions import AccessError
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
