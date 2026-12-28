# -*- coding: utf-8 -*-
"""Qui voit, règle et ferme un lien de partage, avec de vrais comptes."""
import importlib.util
from datetime import timedelta

from odoo import Command, fields
from odoo.exceptions import AccessError
from odoo.modules.module import get_module_path
from odoo.tests import HttpCase, tagged

from .test_01_share import _pdf


@tagged('post_install', '-at_install', 'aite_ecm_share')
class TestEcmShareAccess(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        for role, name in (('agent', 'agent'), ('agent', 'colleague'),
                           ('agent', 'owner'), ('compta', 'compta'),
                           ('archive', 'archive'), ('audit', 'audit'),
                           ('manager', 'manager'), ('admin', 'admin_aite')):
            setattr(cls, name, cls._user(role, name))
        cls.internal = cls.env.ref('aite_courrier_base.confidentiality_internal')
        cls.conf = cls.env.ref('aite_courrier_base.confidentiality_confidential')
        cls.doc = cls._doc("Note interne", cls.owner, cls.internal)
        cls.secret = cls._doc("Certificat", cls.manager, cls.conf)
        Share = cls.env['aite.ecm.share']
        cls.share = Share.with_user(cls.agent).create(
            {'document_id': cls.doc.id, 'name': "Lien interne"})
        cls.secret_share = Share.with_user(cls.manager).create(
            {'document_id': cls.secret.id, 'name': "Lien confidentiel"})
        cls._cold()

    @classmethod
    def _cold(cls):
        """Cache vidé : un cache chaud fausse les contrôles d'accès."""
        cls.env.flush_all()
        cls.env.invalidate_all()

    @classmethod
    def _user(cls, role, name):
        login = 'partage_%s' % name
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': '%s@aite.test' % login,
            'groups_id': [Command.set(
                [cls.env.ref('aite_courrier_base.group_%s' % role).id])]})

    @classmethod
    def _doc(cls, name, owner, confidentiality, **vals):
        doc = cls.env['aite.ecm.document'].with_user(owner).create(dict(
            {'name': name, 'confidentiality_id': confidentiality.id}, **vals))
        doc.add_version("%s.pdf" % name, _pdf(name))
        return doc

    def _refused(self, func, *args, **kwargs):
        with self.assertRaises(AccessError), self.cr.savepoint():
            func(*args, **kwargs)
            self.env.flush_all()
        self._cold()

    def _status(self, token):
        self.env.flush_all()
        return self.opener.request(
            'GET', self.base_url() + '/ecm/share/%s/file' % token,
            timeout=30).status_code

    # ------------------------------ lecture ---------------------------- #
    def test_01_a_link_follows_its_document(self):
        Share = self.env['aite.ecm.share']
        for user in (self.agent, self.compta, self.archive, self.audit):
            seen = Share.with_user(user).search([])
            self.assertIn(self.share, seen)
            self.assertNotIn(self.secret_share, seen)
            self._refused(self.secret_share.with_user(user).read,
                          ['token', 'url'])
        for user in (self.manager, self.admin_aite):
            self.assertIn(self.secret_share, Share.with_user(user).search([]))

    def test_02_list_opens_for_an_agent(self):
        shares = self.env['aite.ecm.share'].with_user(self.agent).search([])
        rows = shares.web_read({
            'name': {}, 'is_valid': {}, 'url': {},
            'document_id': {'fields': {'display_name': {}}}})
        self.assertIn(self.share.id, [row['id'] for row in rows])

    def test_03_named_reader_sees_the_link(self):
        self.secret.write({'shared_user_ids': [Command.link(self.agent.id)]})
        self._cold()
        self.assertTrue(self.secret_share.with_user(self.agent).token)

    def test_04_company(self):
        other = self.env['res.company'].create({'name': "Autre société"})
        self.secret.sudo().write({'company_id': other.id})
        self._cold()
        shares = self.env['aite.ecm.share'].with_user(self.manager).search([])
        self.assertNotIn(self.secret_share, shares)
        self.assertTrue(shares.read(['name', 'is_valid', 'document_id']))

        # Un manager d'une autre société ne ferme pas non plus ce lien.
        self._refused(
            self.secret_share.with_user(self.admin_aite).action_deactivate)

    # ------------------------------ gestion ---------------------------- #
    def test_05_a_colleague_cannot_change_a_link(self):
        link = self.share.with_user(self.colleague)
        later = fields.Datetime.now() + timedelta(days=90)
        for vals in ({'expiry_date': later}, {'watermark': False},
                     {'active': False}, {'max_downloads': 0}):
            self._refused(link.write, vals)
        self._refused(link.action_deactivate)
        # Ni en se déclarant propriétaire du document.
        self._refused(self.doc.with_user(self.colleague).write,
                      {'owner_id': self.colleague.id})
        self.doc.with_user(self.owner).write({'owner_id': self.agent.id})
        self.assertEqual(self.doc.sudo().owner_id, self.agent)

    def test_06_a_link_stays_on_its_document(self):
        for user in (self.agent, self.manager):
            self._refused(self.share.with_user(user).write,
                          {'document_id': self.secret.id})
        self._refused(self.doc.with_user(self.owner).write, {
            'share_ids': [Command.link(self.secret_share.id)]})
        self.share.with_user(self.agent).write({'document_id': self.doc.id})

    def test_07_technical_fields(self):
        for user in (self.agent, self.manager):
            for vals in ({'token': 'choisi'}, {'download_count': 0},
                         {'last_access': False}):
                self._refused(self.share.with_user(user).write, vals)
        Share = self.env['aite.ecm.share'].with_user(self.agent)
        vals = {'document_id': self.doc.id, 'name': "Leurre"}
        self._refused(Share.create, dict(vals, token='choisi'))
        forced = Share.with_context(default_token='choisi',
                                    default_download_count=-50).create(vals)
        self.assertNotEqual(forced.token, 'choisi')
        self.assertEqual(forced.download_count, 0)

    def test_08_no_link_on_a_refused_document(self):
        self.secret.sudo().read(['name'])            # cache chaud
        self._refused(self.env['aite.ecm.share'].with_user(self.agent).create,
                      {'document_id': self.secret.id, 'name': "Leurre"})

    def test_09_closed_means_closed(self):
        Log = self.env['aite.courrier.audit.log'].sudo()
        domain = [('name', '=', "Lien de partage désactivé")]
        before = Log.search_count(domain)
        self.share.with_user(self.manager).action_archive()
        self.assertEqual(Log.search_count(domain), before + 1)
        self._refused(self.share.with_user(self.agent).write, {'active': True})
        self.assertFalse(self.share.with_user(self.colleague).can_manage)
        self.share.with_user(self.manager).write({'active': True})
        self.assertTrue(self.share.sudo().active)

    def test_10_who_closes(self):
        self.share.with_user(self.owner).action_deactivate()
        self.assertFalse(self.share.sudo().active)
        link = self.env['aite.ecm.share'].with_user(self.agent).create(
            {'document_id': self.doc.id, 'name': "Second lien"})
        # Le créateur perd l'accès au document : il ferme encore son lien.
        self.doc.sudo().write({'confidentiality_id': self.conf.id})
        self._cold()
        self._refused(link.with_user(self.agent).read, ['token'])
        link.with_user(self.agent).action_deactivate()
        self.assertFalse(link.sudo().active)

    def test_11_only_the_document_s_own_file_is_served(self):
        """Pointeur incohérent en base : rien n'est servi."""
        self.env.flush_all()
        self.cr.execute(
            "UPDATE aite_ecm_document SET latest_version_id = %s WHERE id = %s",
            (self.secret.sudo().latest_version_id.id, self.doc.id))
        self.env.invalidate_all()
        self.assertNotEqual(self._status(self.share.sudo().token), 200)

    def test_12_migration_renews_every_token(self):
        off = self.share.sudo().copy({'active': False})
        links = self.share.sudo() | self.secret_share.sudo() | off
        before = links.mapped('token')
        path = "%s/migrations/18.0.2.1.0/post-migrate.py" % get_module_path(
            'aite_ecm_share')
        spec = importlib.util.spec_from_file_location('renew_tokens', path)
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        script.migrate(self.cr, '18.0.2.0.0')
        self._cold()
        self.assertFalse(set(before) & set(links.mapped('token')))
        self.assertEqual(self._status(before[0]), 404)
        self.assertEqual(self._status(self.share.sudo().token), 200)

    # ----------------------------- non-régression ---------------------- #
    def test_20_share_button(self):
        self.doc.with_user(self.owner).action_mark_final()
        for call in ('action_create_share', None):
            doc = self.doc.with_user(self.colleague)
            action = doc.action_create_share() if call \
                else doc.explorer_share(doc.id)
            link = self.env['aite.ecm.share'].with_user(
                self.colleague).browse(action['res_id'])
            link.write({'max_downloads': 3, 'recipient': "Me Fotso"})
            self.assertEqual(self._status(link.token), 200)
            link.action_deactivate()
            self.assertEqual(self._status(link.token), 404)
