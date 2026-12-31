# -*- coding: utf-8 -*-
"""Les dossiers du personnel sont réservés aux RH et aux managers (S-11)."""
import importlib.util
import os

from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged

from odoo.addons.aite_ecm_dossier import hooks

BASE = 'aite_courrier_base.group_'


@tagged('post_install', '-at_install', 'aite_ecm_dossier')
class TestEcmDossierAccess(TransactionCase):

    @classmethod
    def _user(cls, login, *groups):
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': "%s@aite.test" % login,
            'groups_id': [(6, 0, [cls.env.ref(BASE + g).id for g in groups])]})

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.others = [cls._user("rh_test_" + g, g) for g in (
            'agent', 'assistant', 'compta', 'signer', 'archive', 'audit')]
        cls.agent, cls.archivist, cls.audit = \
            cls.others[0], cls.others[4], cls.others[5]
        cls.hr = cls._user("rh_test_rh", 'agent', 'rh')
        cls.manager = cls._user("rh_test_manager", 'manager')
        cls.staff = cls.env.ref('aite_ecm_dossier.dossier_type_salarie')
        cls.supplier = cls.env.ref('aite_ecm_dossier.dossier_type_fournisseur')
        cls.folder = cls.env.ref('aite_ecm_document.folder_rh_dossiers')
        cls.Dossier = cls.env['aite.ecm.dossier']
        cls.file = cls.Dossier.with_user(cls.hr).create({
            'name': "Dossier du personnel — Essai", 'type_id': cls.staff.id})

    def _seen(self, record, user):
        self.env.flush_all()
        return bool(record.with_user(user).search([('id', '=', record.id)]))

    def test_01_only_hr_and_managers_read(self):
        piece = self.file.piece_ids[0]
        for user in self.others:
            for record in (self.file, piece):
                self.assertFalse(self._seen(record, user), user.login)
                with self.assertRaises(AccessError):
                    record.with_user(user).read(['name'])
        for user in (self.hr, self.manager):
            for record in (self.file, piece):
                self.assertTrue(self._seen(record, user), user.login)

    def test_02_nobody_else_changes_or_opens_one(self):
        piece = self.file.piece_ids[0]
        actions = (
            lambda: self.file.with_user(self.agent).write({'name': "X"}),
            lambda: self.file.with_user(self.agent).action_open(),
            lambda: self.file.with_user(self.agent).message_post(body="X"),
            lambda: piece.with_user(self.agent).write({'validated': True}),
            lambda: piece.with_user(self.agent).unlink(),
            lambda: self.Dossier.with_user(self.agent).create(
                {'name': "X", 'type_id': self.staff.id}),
        )
        for action in actions:
            with self.assertRaises(AccessError), self.cr.savepoint():
                action()
                self.env.flush_all()

    def test_03_other_dossiers_stay_open(self):
        dossier = self.Dossier.with_user(self.agent).create(
            {'name': "Agrément", 'type_id': self.supplier.id})
        for user in self.others + [self.hr, self.manager]:
            self.assertTrue(self._seen(dossier, user), user.login)
        dossier.with_user(self.others[1]).write({'name': "Agrément 2"})
        with self.assertRaises(AccessError), self.cr.savepoint():
            dossier.with_user(self.audit).write({'name': "X"})
        # Mais on ne range pas un dossier là où l'on n'écrit pas.
        with self.assertRaises(AccessError), self.cr.savepoint():
            dossier.with_user(self.agent).write({'type_id': self.staff.id})

    def test_04_named_people(self):
        """L'administrateur ouvre à une personne depuis le classement."""
        self.folder.with_user(self.manager).write(
            {'read_user_ids': [(4, self.audit.id)]})
        self.assertTrue(self._seen(self.file, self.audit))
        self.assertFalse(self._seen(self.file, self.agent))
        self.folder.with_user(self.manager).write(
            {'read_user_ids': [(4, self.agent.id)]})
        self.assertTrue(self._seen(self.file, self.agent))
        with self.assertRaises(AccessError), self.cr.savepoint():
            self.file.with_user(self.agent).write({'name': "X"})

    def test_05_documents_follow(self):
        """Même sans niveau de confidentialité, les pièces sont fermées."""
        internal = self.env.ref('aite_courrier_base.confidentiality_internal')
        doc = self.env['aite.ecm.document'].with_user(self.hr).create({
            'name': "Contrat de travail", 'folder_id': self.folder.id,
            'confidentiality_id': internal.id,
            'res_model': 'aite.ecm.dossier', 'res_id': self.file.id})
        for user in self.others:
            self.assertFalse(self._seen(doc, user), user.login)
        self.assertTrue(self._seen(doc, self.hr))

    def test_06_name_of_a_closed_file(self):
        """Un document rangé ailleurs ne cite pas le dossier du personnel."""
        doc = self.env['aite.ecm.document'].with_user(self.hr).create({
            'name': "Note", 'folder_id': self.env.ref(
                'aite_ecm_document.folder_qualite').id,
            'res_model': 'aite.ecm.dossier', 'res_id': self.file.id})
        self.assertNotIn("Essai", doc.with_user(self.agent).res_display)
        self.assertIn("Essai", doc.with_user(self.hr).res_display)

    def test_07_nobody_lets_himself_in(self):
        """L'archiviste gère le plan de classement, pas les branches
        réservées ; un sous-dossier ne s'ouvre pas en le déplaçant."""
        child = self.env['aite.ecm.folder'].create(
            {'name': "Matricule 12", 'parent_id': self.folder.id})
        for folder, vals in (
                (self.folder, {'read_user_ids': [(4, self.archivist.id)]}),
                (self.folder, {'read_group_ids': [(5,)]}),
                (child, {'parent_id': False}),
                (child, {'read_user_ids': [(4, self.archivist.id)]})):
            with self.assertRaises(AccessError), self.cr.savepoint():
                folder.with_user(self.archivist).write(vals)
        self.env.ref('aite_ecm_document.folder_qualite').with_user(
            self.archivist).write({'description': "Suivi"})

    def test_08_step_goes_to_those_who_can_open(self):
        """Un circuit sur un type réservé ne prévient que les personnes
        habilitées, et se lance."""
        circuit = self.env['aite.workflow.circuit'].create({
            'name': "Arrivée", 'res_model': 'aite.ecm.dossier',
            'dossier_type_id': self.staff.id,
            'step_ids': [
                (0, 0, {'name': "Contrôle", 'is_initial': True,
                        'role_ids': [(6, 0, [self.env.ref(BASE + 'agent').id])]}),
                (0, 0, {'name': "Fin", 'is_final': True, 'sequence': 90})]})
        self.assertTrue(circuit.active)
        self.file.with_user(self.hr).action_open()
        self.assertEqual(self.file.wf_status, 'running')
        assigned = self.file.sudo().activity_ids.user_id
        self.assertIn(self.hr, assigned)
        self.assertNotIn(self.agent, assigned)

    def test_09_upgrade_keeps_the_administrator_s_choice(self):
        """Déjà restreint : rien ne change. Ouvert : on ferme."""
        self.folder.write({
            'read_group_ids': [(5,)], 'write_group_ids': [(5,)],
            'read_user_ids': [(6, 0, self.audit.ids)],
            'write_user_ids': [(6, 0, self.audit.ids)]})
        hooks.restrict_personnel_files(self.env)
        self.assertFalse(self.folder.read_group_ids | self.folder.write_group_ids)
        # Lecture restreinte, écriture oubliée : l'écriture s'aligne.
        self.folder.write_user_ids = [(5,)]
        hooks.restrict_personnel_files(self.env)
        self.assertEqual(self.folder.write_user_ids, self.audit)
        # Type rangé dans un dossier ouvert à tous.
        self.staff.folder_id = self.env.ref('aite_ecm_document.folder_qualite')
        self.assertTrue(self._seen(self.file, self.agent))
        hooks.restrict_personnel_files(self.env)
        self.assertEqual(self.staff.folder_id, self.folder)
        self.assertFalse(self._seen(self.file, self.agent))

    def test_10_migration(self):
        """Mise à niveau d'une base ouverte : fermée, abonnés retirés."""
        self.folder.write({'read_group_ids': [(5,)], 'write_group_ids': [(5,)]})
        doc = self.env['aite.ecm.document'].create(
            {'name': "Certificat", 'folder_id': self.folder.id})
        both = (self.agent | self.hr).partner_id
        self.file.message_subscribe(both.ids)
        doc.message_subscribe(both.ids)
        doc.activity_schedule('mail.mail_activity_data_todo',
                              user_id=self.agent.id, summary="Relire")
        self.assertTrue(self._seen(self.file, self.agent))
        path = os.path.join(os.path.dirname(hooks.__file__),
                            'migrations/18.0.2.1.0/post-migrate.py')
        spec = importlib.util.spec_from_file_location('post_migrate', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.env.flush_all()
        module.migrate(self.cr, '18.0.2.0.1')
        self.env.invalidate_all()
        self.assertFalse(self._seen(self.file, self.agent))
        self.assertTrue(self._seen(self.file, self.hr))
        for record in (self.file, doc):
            self.assertNotIn(self.agent.partner_id, record.message_partner_ids)
            self.assertIn(self.hr.partner_id, record.message_partner_ids)
        self.assertFalse(doc.activity_ids)

    def _refused(self, *actions):
        for i, action in enumerate(actions):
            with self.subTest(i=i), self.assertRaises(AccessError), \
                    self.cr.savepoint():
                action()
                self.env.flush_all()

    def test_11_nothing_slipped_into_a_closed_file(self):
        supplier = self.Dossier.with_user(self.agent).create(
            {'name': "Agrément", 'type_id': self.supplier.id})
        other = supplier.copy()
        doc = self.env['aite.ecm.document'].with_user(self.agent).create(
            {'name': "Note"})
        piece = supplier.piece_ids[0]
        self._refused(
            lambda: piece.write({'dossier_id': self.file.id}),
            lambda: doc.write({'res_model': 'aite.ecm.dossier',
                               'res_id': self.file.id}))
        piece.write({'dossier_id': other.id})
        doc.write({'res_model': 'aite.ecm.dossier', 'res_id': other.id})
        # Lisible mais pas modifiable : la création est refusée aussi.
        self.folder.with_user(self.manager).write(
            {'read_user_ids': [(4, self.agent.id)]})
        self._refused(
            lambda: self.env['aite.ecm.document'].with_user(self.agent).create({
                'name': "Note", 'res_model': 'aite.ecm.dossier',
                'res_id': self.file.id}))

    def test_12_former_followers_get_nothing(self):
        """Reclassé ou déplacé : les abonnés qui n'ont plus accès ne reçoivent
        plus les messages."""
        dossier = self.Dossier.with_user(self.agent).create(
            {'name': "Reclassé", 'type_id': self.supplier.id})
        doc = self.env['aite.ecm.document'].with_user(self.agent).create(
            {'name': "Déplacé"})
        gone = self._user("rh_test_ancien", 'agent')
        guest = self.env['res.partner'].create(
            {'name': "Externe", 'email': "externe@aite.test"})
        for record in (dossier, doc):
            record.sudo().message_subscribe(
                ((self.agent | self.hr | gone).partner_id | guest).ids)
        gone.active = False
        dossier.with_user(self.manager).write({'type_id': self.staff.id})
        doc.with_user(self.manager).write({'folder_id': self.folder.id})
        self.env.flush_all()
        for record in (dossier, doc):
            message = record.with_user(self.manager).message_post(
                body="Suite", subtype_xmlid='mail.mt_comment')
            notified = message.sudo().notified_partner_ids
            self.assertIn(self.hr.partner_id, notified)
            self.assertIn(guest, notified)
            self.assertFalse((self.agent | gone).partner_id & notified)

    def test_13_named_person_who_left(self):
        """Seule personne autorisée désactivée : le dossier reste fermé, ses
        nouveaux sous-dossiers aussi."""
        named = self._user("rh_test_parti", 'agent')
        self.folder.write({
            'read_group_ids': [(5,)], 'write_group_ids': [(5,)],
            'read_user_ids': [(6, 0, named.ids)],
            'write_user_ids': [(6, 0, named.ids)]})
        named.active = False
        self.env.flush_all()
        self.env.invalidate_all()
        self.assertFalse(self.folder.user_can(self.archivist))
        self._refused(lambda: self.folder.with_user(self.archivist).write(
            {'read_user_ids': [(4, self.archivist.id)]}))
        child = self.env['aite.ecm.folder'].create(
            {'name': "Matricule 13", 'parent_id': self.folder.id})
        self.assertFalse(child.user_can(self.agent))

    def test_14_no_folder_added_to_a_closed_branch(self):
        Folder = self.env['aite.ecm.folder'].with_user(self.archivist)
        quality = self.env.ref('aite_ecm_document.folder_qualite')
        self._refused(
            lambda: Folder.create({'name': "X", 'parent_id': self.folder.id}),
            lambda: Folder.with_context(
                default_parent_id=self.folder.id).create({'name': "X"}),
            lambda: quality.with_user(self.archivist).write(
                {'parent_id': self.folder.id}))
        Folder.create({'name': "X", 'parent_id': quality.id})

    def test_15_step_nobody_can_open(self):
        self.env['aite.workflow.circuit'].create({
            'name': "Visa", 'res_model': 'aite.ecm.dossier',
            'dossier_type_id': self.staff.id,
            'step_ids': [
                (0, 0, {'name': "Visa", 'is_initial': True, 'role_ids': [
                    (6, 0, [self.env.ref(BASE + 'audit').id])]}),
                (0, 0, {'name': "Fin", 'is_final': True, 'sequence': 90})]})
        self.file.with_user(self.hr).action_open()
        self.assertFalse(self.file.sudo().activity_ids)
        self.assertTrue(self.file.sudo().message_ids.filtered(
            lambda m: "aucune des personnes" in (m.body or '')))

    def test_16_reclassified_documents_follow(self):
        """Rangé à la racine, en sous-dossier ou nulle part, archivé ou non."""
        Folder = self.env['aite.ecm.folder']
        former = Folder.create({'name': "RH ouvert"})
        child = Folder.create({'name': "Mat 12", 'parent_id': former.id})
        self.staff.folder_id = former
        internal = self.env.ref('aite_courrier_base.confidentiality_internal')
        linked = {'confidentiality_id': internal.id,
                  'res_model': 'aite.ecm.dossier', 'res_id': self.file.id}
        final, archived, loose, other = self.env['aite.ecm.document'].create([
            dict(linked, name="Contrat", folder_id=former.id),
            dict(linked, name="Avenant", folder_id=child.id),
            dict(linked, name="Certificat", folder_id=False),
            {'name': "Règlement", 'folder_id': former.id}])
        for doc in (final, archived):
            doc.add_version("contrat.pdf", b'JVBERi0xLjQ=')
            doc.action_mark_final()
        archived.action_mark_archived()
        hooks.restrict_personnel_files(self.env)
        for doc in (final, archived, loose):
            self.assertEqual(doc.folder_id, self.folder)
            self.assertFalse(self._seen(doc, self.agent))
        self.assertEqual(archived.state, 'archived')
        self.assertEqual(other.folder_id, former)

    def test_17_upgrade_names_what_stays_open(self):
        doc = self.env['aite.ecm.document'].create({
            'name': "Ailleurs", 'folder_id': self.env.ref(
                'aite_ecm_document.folder_qualite').id,
            'confidentiality_id': self.env.ref(
                'aite_courrier_base.confidentiality_internal').id,
            'res_model': 'aite.ecm.dossier', 'res_id': self.file.id})
        with self.assertLogs(hooks._logger, 'WARNING') as logs:
            hooks.restrict_personnel_files(self.env)
        self.assertIn(doc.reference, "".join(logs.output))

    def test_18_circuit_history(self):
        """Motifs et commentaires du circuit restent avec le dossier."""
        circuit = self.env['aite.workflow.circuit'].create({
            'name': "Visa", 'res_model': 'aite.ecm.dossier',
            'dossier_type_id': self.staff.id,
            'step_ids': [
                (0, 0, {'name': "Visa", 'is_initial': True}),
                (0, 0, {'name': "Fin", 'is_final': True, 'sequence': 90})]})
        self.file.with_user(self.hr).action_open()
        self.file.sudo().wf_history_ids.comment = "Motif"
        self.env.flush_all()
        History = self.env['aite.workflow.history']
        for user in self.others:
            self.assertFalse(History.with_user(user).search(
                [('circuit_id', '=', circuit.id)]), user.login)
        for user in (self.hr, self.manager):
            self.assertEqual(History.with_user(user).search(
                [('circuit_id', '=', circuit.id)]).comment, "Motif")

    def test_19_piece_of_a_document_one_cannot_open(self):
        """Fournir une pièce exige de pouvoir ouvrir le document."""
        other = self.env['res.company'].create({'name': "Autre société"})
        away, near = self.env['aite.ecm.document'].create([
            {'name': "Ailleurs", 'company_id': other.id}, {'name': "Ici"}])
        dossier = self.env['aite.ecm.dossier'].with_user(self.manager).create({
            'name': "Dossier", 'type_id': self.file.type_id.id,
            'piece_ids': [(0, 0, {'name': "Pièce"})]})
        piece = dossier.piece_ids[:1]
        with self.assertRaises(AccessError):
            piece.document_id = away
        with self.assertRaises(AccessError):
            piece.create({'dossier_id': dossier.id, 'name': "Autre",
                          'document_id': away.id})
        piece.document_id = near
        self.assertEqual(piece.document_id.name, "Ici")

    def test_20_drop_where_one_cannot_read(self):
        """Déposer là où l'on écrit sans lire fournit quand même la pièce."""
        agents = self.env.ref('aite_courrier_base.group_agent')
        managers = self.env.ref('aite_courrier_base.group_manager')
        drop = self.env['aite.ecm.folder'].create({
            'name': "Dépôt", 'read_group_ids': [(6, 0, managers.ids)],
            'write_group_ids': [(6, 0, (agents | managers).ids)]})
        dossier = self.Dossier.with_user(self.agent).create({
            'name': "Fournisseur", 'type_id': self.supplier.id})
        piece = dossier.piece_ids.filtered('document_type_id')[:1]
        doc = self.env['aite.ecm.document'].with_user(self.agent).create({
            'name': "Titre réservé", 'folder_id': drop.id,
            'type_id': piece.document_type_id.id,
            'res_model': dossier._name, 'res_id': dossier.id})
        self.assertEqual(piece.sudo().document_id, doc.sudo())
        bodies = " ".join(str(m.body) for m in dossier.sudo().message_ids)
        self.assertIn(doc.sudo().reference, bodies)
        self.assertNotIn("Titre réservé", bodies)
