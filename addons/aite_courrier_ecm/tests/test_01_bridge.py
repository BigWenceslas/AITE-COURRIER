# -*- coding: utf-8 -*-
import base64
import hashlib

from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged

PDF1 = base64.b64encode(b"%PDF-1.4\n%pont v1\n%%EOF\n")
PDF2 = base64.b64encode(b"%PDF-1.4\n%pont v2\n%%EOF\n")


@tagged('post_install', '-at_install', 'aite_courrier_ecm')
class TestCourrierEcmBridge(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        ctype = cls.env['aite.courrier.type'].search([('code', '=', 'ENTR')],
                                                     limit=1)
        cls.courrier = cls.env['aite.courrier'].create({
            'subject': "Demande d'agrément", 'type_id': ctype.id,
            'sender': "ETS KAMDEM",
            'confidentiality_id': cls.env.ref(
                'aite_courrier_base.confidentiality_internal').id})
        cls.piece = cls.env['aite.courrier.document'].create({
            'name': "Demande signée", 'courrier_id': cls.courrier.id})
        cls.piece.add_version("demande.pdf", PDF1)

    def test_01_mirror(self):
        ecm = self.piece.ecm_document_id
        self.assertTrue(ecm)
        self.assertEqual((ecm.res_model, ecm.res_id),
                         ('aite.courrier', self.courrier.id))
        self.assertEqual(ecm.type_id.code, 'COUR')
        self.assertIn("Courrier", ecm.folder_id.complete_name)
        self.assertEqual(ecm.confidentiality_id, self.courrier.confidentiality_id)
        self.assertEqual(ecm.latest_version_id.attachment_id,
                         self.piece.latest_version_id.attachment_id)
        self.assertEqual(self.env['ir.attachment'].search_count(
            [('id', '=', ecm.latest_version_id.attachment_id.id)]), 1)

    def test_02_versions(self):
        self.piece.add_version("demande_v2.pdf", PDF2)
        ecm = self.piece.ecm_document_id
        self.assertEqual(ecm.version_count, 2)
        self.assertEqual(ecm.latest_version_id.attachment_id,
                         self.piece.latest_version_id.attachment_id)
        ecm.add_version("depuis_ecm.pdf", PDF1)
        self.assertEqual(self.piece.version_count, 3)
        self.assertEqual(self.piece.latest_version_id.attachment_id,
                         ecm.latest_version_id.attachment_id)

    def test_03_rename_and_confidentiality(self):
        self.piece.write({'name': "Demande signée et datée"})
        self.assertEqual(self.piece.ecm_document_id.name,
                         "Demande signée et datée")
        secret = self.env.ref('aite_courrier_base.confidentiality_confidential')
        self.courrier.write({'confidentiality_id': secret.id})
        self.assertEqual(self.piece.ecm_document_id.confidentiality_id, secret)

    def test_05_unlink_to_trash(self):
        ecm = self.piece.ecm_document_id
        self.piece.unlink()
        ecm.invalidate_recordset()
        self.assertTrue(ecm.exists())
        self.assertFalse(ecm.active)

    def test_06_backfill(self):
        piece = self.env['aite.courrier.document'].with_context(
            ecm_from_courrier=True).create({
                'name': "Pièce héritée", 'courrier_id': self.courrier.id})
        piece.with_context(ecm_from_courrier=True).add_version("h.pdf", PDF1)
        piece.sudo().write({'ecm_document_id': False})
        self.assertGreaterEqual(
            self.env['aite.courrier.document']._ecm_mirror_all(), 1)
        piece.invalidate_recordset()
        self.assertTrue(piece.ecm_document_id)


@tagged('post_install', '-at_install', 'aite_courrier_ecm')
class TestBridgeRights(TransactionCase):
    """Le miroir vu par un agent : liens tenus par le système, verrou."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.agent = cls._user('agent')
        cls.compta = cls._user('compta')
        cls.manager = cls._user('manager')
        cls.internal = cls.env.ref('aite_courrier_base.confidentiality_internal')
        cls.conf = cls.env.ref('aite_courrier_base.confidentiality_confidential')
        cls.piece = cls._piece(cls.internal, cls.agent)
        cls.secret = cls._piece(cls.conf, cls.env.user)
        cls.target = cls.env['aite.ecm.document'].with_user(cls.manager).create({
            'name': "Décision signée", 'confidentiality_id': cls.conf.id})
        cls.target.add_version("decision.pdf", PDF2)
        cls.target.action_mark_final()
        cls.env.flush_all()
        cls.env.invalidate_all()

    @classmethod
    def _user(cls, role):
        login = 'pont_%s' % role
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': '%s@aite.test' % login,
            'groups_id': [(6, 0, [
                cls.env.ref('aite_courrier_base.group_%s' % role).id])]})

    @classmethod
    def _piece(cls, confidentiality, user):
        courrier = cls.env['aite.courrier'].with_user(user).create({
            'subject': "Courrier miroir",
            'type_id': cls.env.ref('aite_courrier_base.type_entr').id,
            'confidentiality_id': confidentiality.id})
        piece = cls.env['aite.courrier.document'].with_user(user).create({
            'name': "Pièce", 'courrier_id': courrier.id})
        piece.add_version("piece.pdf", PDF1)
        return piece

    def _refused(self, func, *args, **kwargs):
        with self.assertRaises(AccessError), self.cr.savepoint():
            func(*args, **kwargs)
            self.env.flush_all()
        self.env.invalidate_all()

    def test_01_links_are_system_fields(self):
        self._refused(self.piece.with_user(self.agent).write,
                      {'ecm_document_id': self.target.id})
        ecm = self.piece.sudo().ecm_document_id.with_user(self.agent)
        self._refused(ecm.write, {'courrier_piece_id': self.secret.id})
        self._refused(ecm.create, {
            'name': "Leurre", 'courrier_piece_id': self.secret.id})

    def test_02_context_cannot_bind_a_foreign_document(self):
        piece = self.env['aite.courrier.document'].with_user(
            self.agent).with_context(
                default_ecm_document_id=self.target.id).create({
                    'name': "Leurre",
                    'courrier_id': self.piece.sudo().courrier_id.id})
        self.env.flush_all()
        self.assertTrue(piece.sudo().ecm_document_id)
        self.assertNotEqual(piece.sudo().ecm_document_id, self.target)
        piece.unlink()
        target = self.target.sudo()
        self.assertEqual((target.name, target.active, target.state),
                         ("Décision signée", True, 'final'))

    def test_03_mirror_never_feeds_a_locked_piece(self):
        """Courrier archivé : le double ECM peut être resté en brouillon."""
        piece = self.piece.sudo()
        ecm = piece.ecm_document_id
        piece.courrier_id.write({'state': 'ar'})
        ecm.write({'state': 'draft'})
        self.assertTrue(piece.is_locked)
        for user in (self.compta, self.manager):
            self._refused(ecm.with_user(user).add_version, "x.pdf", PDF2)
        # Les éditeurs en ligne passent en sudo pour le compte de quelqu'un.
        self._refused(ecm.with_user(self.compta).sudo().add_version,
                      "x.pdf", PDF2)
        self.assertEqual(piece.version_count, 1)

    def test_04_preservation_copy_stays_on_the_ecm_side(self):
        piece = self.piece.with_env(self.env)       # tâche planifiée
        piece.action_mark_final()
        ecm = piece.ecm_document_id
        self.assertEqual(ecm.state, 'final')
        ecm.add_version("piece_PDFA.pdf", PDF2)
        self.assertEqual(ecm.version_count, 2)
        self.assertEqual(piece.version_count, 1)
        # Deux fichiers différents ne portent jamais le même numéro.
        piece.action_reset_draft()
        piece.add_version("correction.pdf", PDF1)
        self.assertEqual(sorted(ecm.version_ids.mapped('version')),
                         ['v1', 'v2', 'v3'])

    def test_05_mirrored_version_has_a_fingerprint(self):
        version = self.piece.sudo().ecm_document_id.latest_version_id
        self.assertEqual(version.sha256, hashlib.sha256(
            base64.b64decode(PDF1)).hexdigest())

    # ----------------------------- non-régression ---------------------- #
    def test_20_mirror_both_ways_for_an_agent(self):
        piece = self.piece.with_user(self.agent)
        piece.add_version("v2.pdf", PDF2)
        ecm = piece.sudo().ecm_document_id
        self.assertEqual(ecm.version_count, 2)
        ecm.with_user(self.agent).add_version("v3.pdf", PDF1)
        self.assertEqual(piece.sudo().version_count, 3)
        self.assertEqual(piece.sudo().latest_version_id.attachment_id,
                         ecm.latest_version_id.attachment_id)
        self.assertTrue(piece.unlink())
        self.assertFalse(ecm.exists().active)

    def test_21_final_double_stays_final(self):
        """Le document ECM est finalisé, la pièce est encore en brouillon."""
        ecm = self.piece.sudo().ecm_document_id
        ecm.with_user(self.manager).action_mark_final()
        self.env.flush_all()
        self.env.invalidate_all()
        piece = self.piece.with_user(self.agent)
        piece.write({'name': "Pièce bis"})
        piece.courrier_id.write({'subject': "Objet modifié"})
        self.assertEqual(ecm.state, 'final')
        self._refused(piece.add_version, "suite.pdf", PDF2)
        self.assertEqual(ecm.version_count, 1)

    def test_22_locked_or_held_double_keeps_its_file(self):
        ecm = self.piece.sudo().ecm_document_id
        attachment = ecm.latest_version_id.attachment_id
        for state in ('final', 'archived'):
            ecm.write({'state': state})
            self._refused(self.piece.with_user(self.agent).unlink)
        self.assertTrue(attachment.exists())
        if 'aite.ecm.legal.hold' not in self.env:
            return
        ecm.write({'state': 'draft'})
        self.env['aite.ecm.legal.hold'].create({
            'name': "Contentieux pièce",
            'document_ids': [(6, 0, ecm.ids)]}).action_activate()
        for user in (self.agent, self.env.ref('base.user_root')):
            with self.assertRaises(UserError), self.cr.savepoint():
                self.piece.with_user(user).unlink()
        self.assertTrue(attachment.exists())

    def test_23_reopening_the_piece_reopens_the_double(self):
        piece = self.piece.sudo()
        piece.action_mark_final()
        self.assertEqual(piece.ecm_document_id.state, 'final')
        piece.action_reset_draft()
        self.assertEqual(piece.ecm_document_id.state, 'draft')
        piece.courrier_id.write({'state': 'ar'})
        self.assertEqual(piece.ecm_document_id.state, 'archived')
        piece.courrier_id.write({'state': 'nw'})
        self.assertEqual(piece.ecm_document_id.state, 'draft')

    def test_24_archived_courrier_ignores_client_flags(self):
        courrier = self.piece.sudo().courrier_id
        courrier.write({'state': 'ar'})
        self.env.flush_all()
        self.env.invalidate_all()
        for value in (True, 1, "SYSTEM_CALL"):
            with self.assertRaises(UserError), self.cr.savepoint():
                courrier.with_user(self.agent).with_context(
                    skip_courrier_audit=value).write({'subject': "Réécrit"})

    def test_25_state_and_dates_go_together(self):
        """La conservation part de ces dates : le miroir les tient aussi."""
        courrier = self.piece.sudo().courrier_id
        ecm = self.piece.sudo().ecm_document_id
        courrier.write({'state': 'ar'})
        self.assertEqual(ecm.state, 'archived')
        self.assertTrue(ecm.final_date and ecm.archived_date)
        courrier.write({'state': 'nw'})
        self.assertEqual(ecm.state, 'draft')
        self.assertFalse(ecm.final_date or ecm.archived_date)

    def test_26_preservation_copy_of_a_final_double(self):
        """Pièce encore en brouillon : la copie reste quand même côté ECM."""
        piece = self.piece.sudo()
        ecm = piece.ecm_document_id.with_env(self.env)
        ecm.action_mark_final()
        ecm.add_version("piece_PDFA.pdf", PDF2)
        self.assertEqual((ecm.version_count, piece.version_count), (2, 1))

    def test_27_legal_hold(self):
        """Le gel du double fige la pièce ; un courrier classé dans un dossier
        gelé garde son double complet."""
        if 'aite.ecm.legal.hold' not in self.env:
            self.skipTest("gel juridique non installé")
        Hold = self.env['aite.ecm.legal.hold']
        ecm = self.piece.sudo().ecm_document_id
        Hold.create({'name': "Pièce",
                     'document_ids': [(6, 0, ecm.ids)]}).action_activate()
        for piece in (self.piece, self.piece.sudo(),
                      self.piece.with_context(records_bypass=True)):
            with self.assertRaises(UserError), self.cr.savepoint():
                piece.add_version("demande_v2.pdf", PDF2)
        self.assertEqual((ecm.version_count, self.piece.version_count), (1, 1))
        Hold.create({'name': "Dossier", 'folder_ids': [
            (6, 0, ecm.folder_id.ids)]}).action_activate()
        second = self.env['aite.courrier.document'].create({
            'name': "Arrivée après", 'courrier_id': self.piece.courrier_id.id})
        second.add_version("apres.pdf", PDF1)
        double = second.sudo().ecm_document_id
        self.assertEqual(double.version_count, 1)
        self.assertTrue(double.legal_hold_active)
        with self.assertRaises(UserError), self.cr.savepoint():
            second.add_version("apres_v2.pdf", PDF2)
        with self.assertRaises(UserError), self.cr.savepoint():
            self.piece.courrier_id.sudo().unlink()

    def test_28_level_during_a_hold(self):
        """Un courrier devenu secret ferme son double, même gelé ; le reste
        est rattrapé à la levée."""
        if 'aite.ecm.legal.hold' not in self.env:
            self.skipTest("gel juridique non installé")
        ecm = self.piece.sudo().ecm_document_id
        courrier = self.piece.courrier_id.with_user(self.agent)
        hold = self.env['aite.ecm.legal.hold'].create({
            'name': "Pièce", 'document_ids': [(6, 0, ecm.ids)]})
        hold.action_activate()
        secret = self.conf
        # Une version pas encore reflétée n'empêche pas de fermer le double.
        late = self.piece.sudo().version_ids[:1].copy({'version': "v9", 'attachment_id': self.env[
            'ir.attachment'].create({'name': "tard.pdf", 'datas': PDF2}).id})
        courrier.write({'confidentiality_id': secret.id,
                        'subject': "Objet revu"})
        self.assertEqual(ecm.confidentiality_id, secret)
        self.assertNotEqual(ecm.description, "Objet revu")
        courrier.sudo().write({'confidentiality_id': self.internal.id})
        self.assertEqual(ecm.confidentiality_id, secret)
        hold.lift_reason = "Clos"
        hold.action_lift()
        self.assertEqual((ecm.confidentiality_id, ecm.description),
                         (self.internal, "Objet revu"))
        self.assertIn(late.attachment_id, ecm.version_ids.attachment_id)
