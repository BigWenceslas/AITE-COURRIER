# -*- coding: utf-8 -*-
"""Un gel juridique tient côté serveur, quel que soit le chemin (E-05)."""
import base64
from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import Form, TransactionCase, tagged

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

PDF = base64.b64encode(b"%PDF-1.4\n%gel v1\n%%EOF\n")
PDF2 = base64.b64encode(b"%PDF-1.4\n%gel v2\n%%EOF\n")


@tagged('post_install', '-at_install', 'aite_ecm_records')
class TestLegalHold(TransactionCase):

    @classmethod
    def _user(cls, group):
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': "Gel " + group, 'login': "gel_" + group,
            'email': "gel_%s@aite.test" % group,
            'groups_id': [(6, 0, [cls.env.ref(
                'aite_courrier_base.group_' + group).id])]})

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.agent, cls.manager, cls.archivist, cls.admin = (
            cls._user(g) for g in ('agent', 'manager', 'archive', 'admin'))
        cls.internal = cls.env.ref('aite_courrier_base.confidentiality_internal')
        cls.Folder = cls.env['aite.ecm.folder']
        cls.root = cls.Folder.create({'name': "Litige"})
        cls.folder = cls.Folder.create(
            {'name': "Pièces", 'parent_id': cls.root.id})
        cls.doc = cls._doc()
        cls.hold = cls._hold(document_ids=[(6, 0, cls.doc.ids)])

    @classmethod
    def _doc(cls, **vals):
        doc = cls.env['aite.ecm.document'].with_user(cls.agent).create(dict({
            'name': "Preuve", 'folder_id': cls.folder.id,
            'confidentiality_id': cls.internal.id}, **vals))
        doc.add_version("preuve.pdf", PDF)
        return doc

    @classmethod
    def _hold(cls, activate=True, **vals):
        hold = cls.env['aite.ecm.legal.hold'].with_user(cls.manager).create(
            dict({'name': "Litige"}, **vals))
        if activate:
            hold.action_activate()
        return hold

    def _held(self, doc):
        self.env.flush_all()
        self.env.invalidate_all()
        return doc.sudo().legal_hold_active

    def _refused(self, error, *actions):
        for i, action in enumerate(actions):
            with self.subTest(i=i), self.assertRaises(error), \
                    self.cr.savepoint():
                action()
                self.env.flush_all()
        self.env.invalidate_all()

    # -- le document --------------------------------------------------- #
    def test_01_document_cannot_leave_its_hold(self):
        for user in (self.agent, self.archivist, self.manager, self.admin):
            doc = self.doc.with_user(user)
            self._refused(
                AccessError,
                lambda: doc.write({'legal_hold_ids': [(5,)]}),
                lambda: doc.write({'legal_hold_ids': [(3, self.hold.id)]}),
                lambda: doc.with_context(records_bypass=True).write(
                    {'legal_hold_ids': [(5,)]}))
        self.assertTrue(self._held(self.doc))

    def test_02_nor_be_put_in_one(self):
        """Un agent ne fige pas non plus le document d'un collègue."""
        other = self._doc()
        self._refused(
            AccessError,
            lambda: other.write({'legal_hold_ids': [(4, self.hold.id)]}))
        created = self.env['aite.ecm.document'].with_user(
            self.agent).with_context(
                default_legal_hold_ids=[(6, 0, self.hold.ids)]).create(
                    {'name': "X", 'confidentiality_id': self.internal.id})
        self.assertFalse(self._held(created))

    def test_03_copy_starts_free(self):
        copy = self.doc.with_user(self.agent).copy({'folder_id': False})
        self.assertFalse(self._held(copy))

    def test_04_no_new_version(self):
        for doc in (self.doc.with_user(self.agent),
                    self.doc.with_user(self.manager),
                    self.doc.sudo(),
                    # Contexte venu du client, que ``sudo`` conserve.
                    self.doc.sudo().with_context(records_bypass=True)):
            self._refused(
                UserError, lambda d=doc: d.add_version("preuve.pdf", PDF2),
                lambda d=doc: d.action_checkout())
        self._refused(
            UserError,
            lambda: self.doc.with_user(self.manager).with_context(
                records_bypass=True).add_version("preuve.pdf", PDF2))
        self.assertEqual(self.doc.version_count, 1)
        self.hold.lift_reason = "Clos"
        self.hold.action_lift()
        self.doc.add_version("preuve.pdf", PDF2)
        self.assertEqual(self.doc.version_count, 2)

    def test_05_versions_themselves(self):
        """Ni ajout ni retrait en passant à côté du document."""
        version = self.doc.sudo().latest_version_id
        self._refused(
            UserError,
            lambda: version.with_context(force_unlink=True).unlink(),
            lambda: version.create({
                'document_id': self.doc.id, 'version': "v9",
                'attachment_id': version.attachment_id.id}))

    def test_06_preservation_copy_is_allowed(self):
        self.doc.sudo().with_context(records_bypass=SYSTEM_CALL).add_version(
            "preuve_PDFA.pdf", PDF2)
        self.assertEqual(self.doc.version_count, 2)

    def test_07_first_deposit_in_a_held_folder(self):
        """Un dossier gelé reçoit de nouvelles pièces, figées aussitôt. Le
        fichier vide que crée d'abord Windows ne compte pas."""
        self._hold(folder_ids=[(6, 0, self.root.ids)])
        doc = self.env['aite.ecm.document'].with_user(self.agent).create({
            'name': "Nouvelle", 'folder_id': self.folder.id,
            'confidentiality_id': self.internal.id})
        doc.add_version("nouvelle.pdf", b'')
        doc.action_checkout()
        doc.add_version("nouvelle.pdf", PDF)
        doc.action_checkin()
        self.assertTrue(self._held(doc))
        self._refused(UserError,
                      lambda: doc.add_version("nouvelle.pdf", PDF2),
                      lambda: doc.action_checkout())

    def test_08_reservation_can_be_released(self):
        doc = self._doc()
        doc.action_checkout()
        self._hold(document_ids=[(6, 0, doc.ids)])
        doc.action_checkin()
        self.assertFalse(doc.is_checked_out)

    # -- le gel -------------------------------------------------------- #
    def test_10_only_actions_change_the_state(self):
        for user in (self.archivist, self.manager, self.admin):
            hold = self.hold.with_user(user)
            self._refused(
                AccessError,
                lambda: hold.write({'state': 'lifted'}),
                lambda: hold.write({'state': 'draft'}),
                lambda: hold.write({'date_start': False}),
                lambda: hold.create({'name': "X", 'state': 'active'}))
        self._refused(
            AccessError, lambda: self.hold.with_user(self.archivist).action_lift())
        self._refused(
            UserError, lambda: self.hold.with_user(self.manager).action_lift(),
            lambda: self.hold.with_user(self.admin).unlink(),
            lambda: self.hold.with_user(self.manager).action_activate())
        self.assertTrue(self._held(self.doc))
        self.assertEqual(self.hold.copy().state, 'draft')

    def test_11_scope_of_an_active_hold(self):
        archivist = self.hold.with_user(self.archivist)
        self._refused(
            AccessError,
            lambda: archivist.write({'document_ids': [(5,)]}),
            lambda: archivist.write({'folder_ids': [(4, self.root.id)]}))
        draft = self._hold(activate=False)
        draft.with_user(self.archivist).write(
            {'document_ids': [(6, 0, self.doc.ids)]})
        # Le manager le peut, et c'est tracé.
        other = self._doc(name="Autre")
        self.hold.with_user(self.manager).write(
            {'folder_ids': [(4, self.root.id)], 'document_ids': [(5,)]})
        self.assertTrue(self._held(other) and self._held(self.doc))
        self.hold.with_user(self.manager).write({'folder_ids': [(5,)]})
        self.assertFalse(self._held(other) or self._held(self.doc))
        logs = self.env['aite.courrier.audit.log'].sudo().search(
            [('name', '=', "Retiré du gel juridique")])
        self.assertEqual(len(logs), 2)

    # -- les dossiers de classement ------------------------------------- #
    def test_20_folder_stays_in_its_held_branch(self):
        self.hold.lift_reason = "Clos"
        self.hold.action_lift()
        self._hold(folder_ids=[(6, 0, self.root.ids)])
        self.assertTrue(self._held(self.doc))
        for user in (self.archivist, self.manager, self.admin):
            self._refused(
                UserError, lambda u=user: self.folder.with_user(u).write(
                    {'parent_id': False}))
        self._refused(
            UserError, lambda: self.root.with_user(self.admin).unlink())
        # Archiver le dossier gelé ne lève rien.
        self.root.with_user(self.archivist).write({'active': False})
        self.env.invalidate_all()
        self.doc.sudo()._legal_hold_recompute()
        self.assertTrue(self._held(self.doc))
        self._refused(UserError,
                      lambda: self.doc.write({'name': "Renommé"}))

    def test_21_folder_entering_a_held_branch(self):
        outside = self.Folder.create({'name': "Dehors"})
        doc = self._doc(folder_id=outside.id)
        self._hold(folder_ids=[(6, 0, self.root.ids)])
        self.assertFalse(self._held(doc))
        outside.with_user(self.manager).write({'parent_id': self.root.id})
        self.assertTrue(self._held(doc))

    def test_22_trash_of_a_held_folder_is_not_purged(self):
        doc = self._doc()
        doc.action_trash()
        self._hold(folder_ids=[(6, 0, self.root.ids)])
        self.assertTrue(self._held(doc))
        doc.sudo().with_context(records_bypass=SYSTEM_CALL).write(
            {'trashed_date': fields.Datetime.now() - timedelta(days=90)})
        self.env['aite.ecm.document']._cron_purge_trash()
        self.assertTrue(doc.exists())
        doc.with_user(self.agent).action_restore()
        self.assertTrue(doc.active and self._held(doc))

    # -- écran et reste ------------------------------------------------- #
    def test_30_form(self):
        """Créer, poser et lever un gel depuis la fiche."""
        for user in (self.archivist, self.manager, self.admin):
            form = Form(self.env['aite.ecm.legal.hold'].with_user(user))
            form.name = "Contrôle fiscal"
            form.document_ids.add(self.doc)
            hold = form.save()
            self.assertEqual(hold.state, 'draft')
        hold.action_activate()
        with Form(hold) as form:
            form.lift_reason = "  "
        self._refused(UserError, hold.action_lift)
        with Form(hold) as form:
            form.lift_reason = "Clos"
        hold.action_lift()
        self.assertEqual(hold.state, 'lifted')

    def test_31_lift_reason(self):
        self._refused(AccessError, lambda: self.hold.with_user(
            self.archivist).write({'lift_reason': "X"}),
            lambda: self.hold.with_user(self.archivist).create(
                {'name': "Y", 'lift_reason': "X"}))
        self.hold.lift_reason = "Clos"
        self.hold.action_lift()
        self._refused(UserError,
                      lambda: self.hold.write({'lift_reason': "Autre"}),
                      lambda: self.hold.write({'document_ids': [(5,)]}))

    def test_32_relations(self):
        kind = self.env['aite.ecm.link.type'].search([], limit=1)
        free, target = self._doc(name="Libre"), self._doc(name="Cible")
        Link = self.env['aite.ecm.document.link'].with_user(self.agent)
        vals = {'target_id': target.id, 'link_type_id': kind.id}
        link = Link.create(dict(vals, document_id=free.id))
        self._refused(
            UserError,
            lambda: Link.create(dict(vals, document_id=self.doc.id)),
            lambda: link.write({'document_id': self.doc.id}))
        self._hold(document_ids=[(6, 0, free.ids)])
        self._refused(UserError, lambda: link.write({'note': "X"}),
                      lambda: link.unlink())
