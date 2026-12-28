# -*- coding: utf-8 -*-
"""Immuabilité des versions de pièces de courrier, vue par de vrais comptes."""
import base64

from odoo import Command
from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged

PDF = base64.b64encode(b"%PDF-1.4\n%piece v1\n%%EOF\n")
PDF2 = base64.b64encode(b"%PDF-1.4\n%piece v2\n%%EOF\n")


@tagged('post_install', '-at_install')
class TestCourrierVersionImmuable(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.agent = cls._user('agent')
        cls.admin_aite = cls._user('admin')
        cls.internal = cls.env.ref('aite_courrier_base.confidentiality_internal')
        cls.conf = cls.env.ref('aite_courrier_base.confidentiality_confidential')
        cls.piece = cls._piece(cls.internal, cls.agent)
        cls.v1 = cls.piece.add_version("piece.pdf", PDF)
        cls.secret = cls._piece(cls.conf, cls.env.user)
        cls.v_secret = cls.secret.add_version("secret.pdf", PDF2)
        cls.env.flush_all()
        cls.env.invalidate_all()

    @classmethod
    def _user(cls, role):
        login = 'piece_%s' % role
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': '%s@aite.test' % login,
            'groups_id': [Command.set(
                [cls.env.ref('aite_courrier_base.group_%s' % role).id])]})

    @classmethod
    def _piece(cls, confidentiality, user):
        courrier = cls.env['aite.courrier'].with_user(user).create({
            'subject': "Courrier immuable",
            'type_id': cls.env.ref('aite_courrier_base.type_entr').id,
            'confidentiality_id': confidentiality.id})
        return cls.env['aite.courrier.document'].with_user(user).create({
            'name': "Pièce", 'courrier_id': courrier.id})

    def _refused(self, func, *args, **kwargs):
        with self.assertRaises(AccessError), self.cr.savepoint():
            func(*args, **kwargs)
            self.env.flush_all()
        self.env.invalidate_all()

    def test_01_version_and_file_are_frozen(self):
        other = self.v_secret.sudo().attachment_id
        for user in (self.agent, self.admin_aite):
            version = self.v1.with_user(user)
            self._refused(version.write, {'attachment_id': other.id})
            self._refused(version.write, {'uploaded_by': self.admin_aite.id})
            self._refused(version.unlink)
            self._refused(version.attachment_id.write, {'raw': b'autre'})
            self._refused(version.attachment_id.write, {'access_token': 'x'})
        self.assertEqual(self.v1.sudo().attachment_id.datas, PDF)

    def test_02_no_direct_creation(self):
        att = self.env['ir.attachment'].with_user(self.agent).create({
            'name': "outil.exe", 'datas': PDF2,
            'res_model': 'aite.courrier.document', 'res_id': self.piece.id})
        vals = {'version': 'v9', 'attachment_id': att.id}
        self._refused(self.env['aite.courrier.document.version'].with_user(
            self.agent).create, dict(vals, document_id=self.piece.id))
        self._refused(self.piece.with_user(self.agent).write,
                      {'version_ids': [Command.create(vals)]})

    def test_03_system_fields(self):
        piece = self.piece.with_user(self.agent)
        for vals in ({'latest_version_id': self.v_secret.id},
                     {'version_count': 7}, {'is_locked': False},
                     {'confidentiality_id': self.internal.id}):
            self._refused(piece.write, vals)

    def test_04_lock_holds(self):
        self.piece.action_mark_final()
        piece = self.piece.with_user(self.agent)
        elsewhere = self._piece(self.internal, self.agent).courrier_id
        self._refused(piece.write, {'state': 'draft'})
        self._refused(piece.action_reset_draft)
        self._refused(piece.write, {'courrier_id': elsewhere.id})
        self._refused(piece.unlink)
        self.assertEqual(self.piece.sudo().state, 'final')
        self.piece.with_user(self.admin_aite).action_reset_draft()
        self.assertFalse(self.piece.sudo().is_locked)

    def test_05_archived_courrier_stays_archived(self):
        courrier = self.piece.courrier_id
        courrier.sudo().write({'state': 'ar'})
        self._refused(courrier.with_user(self.agent).write, {'state': 'pr'})
        self._refused(self.piece.with_user(self.agent).unlink)
        self.assertTrue(self.piece.sudo().is_locked)
        courrier.with_user(self.admin_aite).write({'state': 'pr'})
        self.assertFalse(self.piece.sudo().is_locked)

    # ----------------------------- non-régression ---------------------- #
    def test_20_agent_deposits_and_deletes_a_draft_piece(self):
        piece = self.piece.with_user(self.agent)
        version = piece.add_version("suite.pdf", PDF2)
        self.assertFalse(version.env.su)
        self.assertEqual(version.create_uid, self.agent)
        self.assertEqual(piece.latest_version_id, version)
        piece.action_mark_final()
        piece.action_mark_archived()
        draft = self._piece(self.internal, self.agent)
        draft.add_version("a.pdf", PDF)
        self.assertTrue(draft.unlink())

    def test_21_admin_deletes_a_final_piece(self):
        self.piece.action_mark_final()
        self.assertTrue(self.piece.with_user(self.admin_aite).unlink())
