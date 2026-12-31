# -*- coding: utf-8 -*-
"""Immuabilité des versions ECM, vue par de vrais comptes.

Le superutilisateur des tests passe outre les droits : ces essais emploient
donc ``with_user`` partout.
"""
import base64

from odoo import Command
from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

PDF = base64.b64encode(b"%PDF-1.4\n%immuable v1\n%%EOF\n")
PDF2 = base64.b64encode(b"%PDF-1.4\n%immuable v2\n%%EOF\n")


@tagged('post_install', '-at_install', 'aite_ecm_document')
class TestEcmVersionImmuable(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.agent = cls._user('agent')
        cls.agent_b = cls._user('agent', 'b')
        cls.compta = cls._user('compta')
        cls.manager = cls._user('manager')
        cls.admin_aite = cls._user('admin')
        cls.internal = cls.env.ref('aite_courrier_base.confidentiality_internal')
        cls.conf = cls.env.ref('aite_courrier_base.confidentiality_confidential')
        Document = cls.env['aite.ecm.document']
        cls.doc = Document.with_user(cls.agent).create({
            'name': "Note interne", 'confidentiality_id': cls.internal.id})
        cls.v1 = cls.doc.add_version("note.pdf", PDF)
        cls.secret = Document.with_user(cls.manager).create({
            'name': "Note confidentielle", 'confidentiality_id': cls.conf.id})
        cls.v_secret = cls.secret.add_version("secret.pdf", PDF2)
        cls.env.flush_all()
        cls.env.invalidate_all()

    @classmethod
    def _user(cls, role, suffix=''):
        login = 'immuable_%s%s' % (role, suffix)
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': '%s@aite.test' % login,
            'groups_id': [Command.set(
                [cls.env.ref('aite_courrier_base.group_%s' % role).id])]})

    def _refused(self, func, *args, exc=AccessError, **kwargs):
        """``func`` est refusé, y compris au moment d'écrire en base."""
        with self.assertRaises(exc), self.cr.savepoint():
            func(*args, **kwargs)
            self.env.flush_all()
        self.env.invalidate_all()

    def _intact(self, version, content):
        version = version.sudo()
        self.assertTrue(version.exists())
        self.assertEqual(version.attachment_id.datas, content)

    def test_01_fields_are_frozen_for_every_role(self):
        other = self.v_secret.sudo().attachment_id
        for user in (self.agent, self.manager, self.admin_aite):
            version = self.v1.with_user(user)
            for vals in ({'attachment_id': other.id}, {'sha256': 'f' * 64},
                         {'document_id': self.secret.id},
                         {'uploaded_by': self.agent_b.id}, {'comment': "x"}):
                self._refused(version.write, vals)
        self._intact(self.v1, PDF)

    def test_02_even_server_code_cannot_swap_the_file(self):
        self._refused(self.v1.sudo().write, {
            'attachment_id': self.v_secret.sudo().attachment_id.id},
            exc=UserError)
        self._refused(self.v1.sudo().write, {'sha256': 'f' * 64}, exc=UserError)

    def test_03_no_direct_creation(self):
        att = self.env['ir.attachment'].with_user(self.agent).create({
            'name': "libre.pdf", 'datas': PDF2,
            'res_model': 'aite.ecm.document', 'res_id': self.doc.id})
        vals = {'version': 'v9', 'attachment_id': att.id}
        Version = self.env['aite.ecm.document.version'].with_user(self.agent)
        self._refused(Version.create, dict(vals, document_id=self.doc.id))
        doc = self.doc.with_user(self.agent)
        self._refused(doc.write, {'version_ids': [Command.create(vals)]})
        self._refused(doc.write, {'version_ids': [
            Command.update(self.v1.id, {'sha256': 'f' * 64})]})
        self._refused(doc.write, {'version_ids': [
            Command.link(self.v_secret.id)]})
        self.assertEqual(self.doc.version_count, 1)

    def test_04_file_is_frozen(self):
        for user in (self.agent, self.manager):
            att = self.v1.with_user(user).attachment_id
            for vals in ({'raw': b'autre'}, {'datas': PDF2}, {'name': "x.exe"},
                         {'res_id': self.secret.id}, {'public': True},
                         {'access_token': 'jeton'}):
                self._refused(att.write, vals)
            self._refused(att.unlink)
        self._intact(self.v1, PDF)

    def test_05_file_is_frozen_when_final(self):
        self.doc.action_mark_final()
        self._refused(self.v1.with_user(self.agent).attachment_id.write,
                      {'raw': b'autre'})
        self._intact(self.v1, PDF)

    def test_06_no_deletion_even_with_technical_flag(self):
        self.doc.action_mark_final()
        for user in (self.agent, self.manager, self.admin_aite):
            self._refused(self.v1.with_user(user).unlink)
            self._refused(self.v1.with_user(user).with_context(
                force_unlink=True).unlink)
        self._intact(self.v1, PDF)

    def test_07_latest_version_is_a_system_field(self):
        doc = self.doc.with_user(self.agent)
        self._refused(doc.write, {'latest_version_id': self.v_secret.id})
        self._refused(doc.write, {'version_count': 5})
        self._refused(doc.write, {'confidentiality_code': 'PUB'})
        self._refused(doc.create, {
            'name': "Leurre", 'latest_version_id': self.v_secret.id})
        self.assertEqual(self.doc.latest_version_id, self.v1)

    def test_08_defaults_cannot_set_a_system_field(self):
        Document = self.env['aite.ecm.document'].with_user(self.agent)
        vals = {'name': "Leurre", 'confidentiality_id': self.internal.id}
        lure = Document.with_context(
            default_latest_version_id=self.v_secret.id).create(vals)
        self.env.flush_all()
        self.assertFalse(lure.sudo().latest_version_id)
        self.env['ir.default'].with_user(self.agent).set(
            'aite.ecm.document', 'latest_version_id', self.v_secret.id,
            user_id=True)
        self.assertFalse(Document.create(vals).sudo().latest_version_id)

    def test_09_final_is_final(self):
        self.doc.action_mark_final()
        doc = self.doc.with_user(self.agent)
        self._refused(doc.write, {'state': 'draft'})
        self._refused(doc.write, {'active': False})
        self.assertEqual(self.doc.sudo().state, 'final')
        self.doc.with_user(self.manager).action_reset_draft()
        self.assertEqual(self.doc.sudo().state, 'draft')

    # ----------------------------- non-régression ---------------------- #
    def test_20_add_version_still_works(self):
        for user in (self.agent, self.compta, self.manager):
            doc = self.doc.with_user(user)
            before = doc.version_count
            version = doc.add_version("suite.pdf", PDF2, "suite")
            self.assertFalse(version.env.su, "version rendue en sudo")
            self.assertEqual(version.version, 'v%d' % (before + 1))
            self.assertEqual(version.uploaded_by, user)
            self.assertEqual(version.create_uid, user)
            self.assertEqual(self.doc.latest_version_id, version)

    def test_21_ordinary_attachment_is_untouched(self):
        att = self.env['ir.attachment'].with_user(self.agent).create({
            'name': "annexe.pdf", 'datas': PDF,
            'res_model': 'aite.ecm.document', 'res_id': self.doc.id})
        att.write({'name': "annexe 2.pdf"})
        self.assertTrue(att.unlink())

    def test_22_archiving_by_an_agent_goes_forward(self):
        self.doc.action_mark_final()
        self.doc.with_user(self.agent).action_mark_archived()
        self.assertEqual(self.doc.state, 'archived')

    def test_23_document_deletion_takes_versions_along(self):
        att = self.v_secret.sudo().attachment_id
        self.secret.sudo().with_context(
            force_unlink=SYSTEM_CALL, disposition=SYSTEM_CALL).unlink()
        self.assertFalse(self.v_secret.sudo().exists())
        self.assertFalse(att.exists())

    def test_24_duplicates_do_not_name_unreadable_documents(self):
        version = self.doc.with_user(self.agent).add_version("copie.pdf", PDF2)
        self.assertTrue(version)
        self.env.invalidate_all()
        self.assertNotIn(self.secret,
                         self.doc.with_user(self.agent).duplicate_ids.sudo())
        self.assertFalse(self.doc.sudo().message_ids.filtered(
            lambda m: self.secret.sudo().reference in (m.body or '')))

    def test_25_duplicate_in_another_company(self):
        """Un doublon d'une autre société ne bloque ni le dépôt ni la fiche."""
        other = self.env['res.company'].create({'name': "Autre société"})
        self.secret.sudo().write({'company_id': other.id})
        self.env.invalidate_all()
        doc = self.doc.with_user(self.manager)
        doc.add_version("copie.pdf", PDF2)
        self.env.flush_all()
        self.env.invalidate_all()
        self.assertNotIn(self.secret, doc.duplicate_ids.sudo())

    def test_26_the_thread_never_names_a_duplicate(self):
        """Le fil est lu par des personnes qui n'ont pas les mêmes droits."""
        self.doc.with_user(self.manager).add_version("copie.pdf", PDF2)
        self.assertIn(self.secret,
                      self.doc.with_user(self.manager).duplicate_ids)
        bodies = " ".join(self.doc.sudo().message_ids.mapped(
            lambda m: str(m.body or '')))
        self.assertIn("Contenu identique", bodies)
        self.assertNotIn(self.secret.sudo().reference, bodies)

    def test_27_lifecycle_fields_belong_to_the_actions(self):
        """Dates, corbeille et réservation : par les actions, pas en direct."""
        doc = self.doc.with_user(self.agent_b)
        old = '2000-01-01 00:00:00'
        for vals in ({'active': False, 'trashed_date': old},
                     {'final_date': old}, {'archived_date': old},
                     {'checkout_user_id': self.agent_b.id}):
            self._refused(doc.write, vals)
            self._refused(doc.with_context(aite_system_write=True).write, vals)
        self.doc.with_user(self.agent).action_checkout()
        self._refused(doc.add_version, "x.pdf", PDF2)

    def test_28_actions_still_work(self):
        doc = self.doc.with_user(self.agent)
        doc.action_checkout()
        self.assertTrue(doc.checked_out_by_me)
        doc.action_checkin()
        self.assertFalse(doc.is_checked_out)
        doc.action_trash()
        self.assertEqual(doc.trashed_uid, self.agent)
        doc.action_restore()
        self.assertTrue(doc.active)
        self.assertFalse(doc.trashed_date)
        copy = doc.copy()
        self.assertFalse(copy.version_ids)
        doc.action_mark_final()
        self.assertTrue(doc.final_date)
        doc.with_user(self.manager).action_reset_draft()
        self.assertFalse(doc.final_date)
        doc.action_mark_archived()
        self.assertTrue(doc.archived_date)
        # Une action n'ouvre rien à qui n'a pas le droit d'écrire.
        self.doc.sudo().write({'state': 'draft'})
        self.doc.sudo().write({'confidentiality_id': self.conf.id})
        self.env.flush_all()
        self.env.invalidate_all()
        self._refused(self.doc.with_user(self.agent_b).action_mark_final)


@tagged('post_install', '-at_install', 'aite_ecm_document')
class TestEcmCompanies(TransactionCase):
    """Versions et relations restent dans la société de leur document."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.here = cls.env.company
        cls.other = cls.env['res.company'].create({'name': "Autre société"})
        cls.users = {}
        for role in ('agent', 'assistant', 'compta', 'signer', 'archive',
                     'audit', 'manager', 'admin'):
            cls.users[role] = cls._user(role, cls.here)
        cls.both = cls._user('agent', cls.here | cls.other, 'deux')
        cls.away, cls.common, cls.near = cls.env['aite.ecm.document'].create([
            {'name': "Ailleurs", 'company_id': cls.other.id},
            {'name': "Commun", 'company_id': False},
            {'name': "Ici", 'company_id': cls.here.id}])
        cls.docs = cls.away | cls.common | cls.near
        for doc in cls.docs:
            doc.add_version("%s.pdf" % doc.name, PDF)
        cls.link_type = cls.env['aite.ecm.link.type'].search([], limit=1)
        cls.links = cls.env['aite.ecm.document.link'].create([
            {'document_id': source.id, 'target_id': target.id,
             'link_type_id': cls.link_type.id}
            for source, target in ((cls.near, cls.common),
                                   (cls.near, cls.away),
                                   (cls.away, cls.near),
                                   (cls.common, cls.near))])
        cls.env.flush_all()
        cls.env.invalidate_all()

    @classmethod
    def _user(cls, role, companies, suffix=''):
        login = 'societe_%s%s' % (role, suffix)
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': '%s@aite.test' % login,
            'company_id': cls.here.id, 'company_ids': [Command.set(companies.ids)],
            'groups_id': [Command.set(
                [cls.env.ref('aite_courrier_base.group_%s' % role).id])]})

    def test_30_versions_stay_in_their_company(self):
        version = self.away.version_ids
        domain = [('document_id', 'in', self.docs.ids)]
        for role, user in self.users.items():
            with self.subTest(role=role):
                self.env.invalidate_all()
                Version = version.with_user(user).browse()
                self.assertEqual(Version.search(domain).document_id,
                                 self.common | self.near)
                for name in ('file_data', 'file_name', 'comment'):
                    with self.assertRaises(AccessError):
                        version.with_user(user).read([name])
                self.assertTrue(
                    self.common.with_user(user).version_ids.file_data)

    def test_31_only_the_active_companies(self):
        """Avec les deux sociétés, on lit celles qui sont activées."""
        Version = self.env['aite.ecm.document.version'].with_user(self.both)
        domain = [('document_id', 'in', self.docs.ids)]
        self.assertEqual(len(Version.with_context(allowed_company_ids=(
            self.here | self.other).ids).search(domain)), 3)
        self.assertEqual(Version.with_context(
            allowed_company_ids=self.other.ids).search(domain).document_id,
            self.away | self.common)
        self.away.with_user(self.both).with_context(
            allowed_company_ids=self.other.ids).add_version("v2.pdf", PDF2)
        self.assertEqual(len(self.away.version_ids), 2)

    def test_32_links_stay_in_their_company(self):
        for role in ('agent', 'audit', 'manager'):
            with self.subTest(role=role):
                self.env.invalidate_all()
                user = self.users[role]
                self.assertEqual(self.links.with_user(user).search(
                    [('id', 'in', self.links.ids)]),
                    self.links[0] | self.links[3])
                near = self.near.with_user(user)
                self.assertEqual(near.link_ids, self.links[0])
                self.assertEqual(near.reverse_link_ids, self.links[3])
                with self.assertRaises(AccessError):
                    self.links[1].with_user(user).read(['target_id'])
        with self.assertRaises(AccessError):
            self.links.with_user(self.users['agent']).create({
                'document_id': self.common.id, 'target_id': self.away.id,
                'link_type_id': self.link_type.id})
