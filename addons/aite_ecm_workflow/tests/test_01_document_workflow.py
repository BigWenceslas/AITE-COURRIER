# -*- coding: utf-8 -*-
import base64
import importlib.util

from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged
from odoo.tools import file_path

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

PDF = base64.b64encode(b"%PDF-1.4\n%AITE wf\n%%EOF\n")


@tagged('post_install', '-at_install', 'aite_ecm_workflow')
class TestDocumentWorkflow(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        Users = cls.env['res.users'].with_context(no_reset_password=True)
        cls.agent = Users.create({'name': "Agent WF", 'login': "wf_agent",
                                  'email': "wf_agent@aite.test",
                                  'groups_id': [(6, 0, [cls.env.ref(
                                      'aite_courrier_base.group_agent').id])]})
        cls.manager = Users.create({'name': "Manager WF", 'login': "wf_manager",
                                    'email': "wf_manager@aite.test",
                                    'groups_id': [(6, 0, [cls.env.ref(
                                        'aite_courrier_base.group_manager').id])]})
        cls.proc_type = cls.env.ref('aite_ecm_document.type_procedure')

    def _doc(self):
        doc = self.env['aite.ecm.document'].with_user(self.agent).create({
            'name': "Procédure d'achat", 'type_id': self.proc_type.id,
            'confidentiality_id': self.env.ref(
                'aite_courrier_base.confidentiality_internal').id})
        return doc

    def test_01_launch(self):
        doc = self._doc()
        self.assertTrue(doc.wf_has_circuit)
        with self.assertRaises(UserError):
            doc.action_wf_launch()
        doc.add_version("procedure.pdf", PDF)
        doc.action_wf_launch()
        self.assertEqual(doc.wf_status, 'running')
        self.assertEqual(doc.wf_step_id,
                         self.env.ref('aite_ecm_workflow.step_ecm_proc_redaction'))
        self.assertEqual(len(doc.wf_history_ids), 1)

    def test_02_transitions_and_finalize(self):
        doc = self._doc()
        doc.add_version("procedure.pdf", PDF)
        doc.action_wf_launch()
        forward = self.env.ref('aite_ecm_workflow.trans_ecm_proc_transmettre')
        doc.wf_do_transition(forward)
        back = self.env.ref('aite_ecm_workflow.trans_ecm_proc_retour')
        with self.assertRaises(UserError):
            doc.with_user(self.manager).wf_do_transition(back)
        approve = self.env.ref('aite_ecm_workflow.trans_ecm_proc_approuver')
        doc.with_user(self.manager).wf_do_transition(approve, "Conforme")
        self.assertEqual(doc.wf_status, 'done')
        self.assertEqual(doc.state, 'final')
        self.assertTrue(doc.is_locked)

    def test_03_habilitation(self):
        doc = self._doc()
        doc.add_version("procedure.pdf", PDF)
        doc.action_wf_launch()
        doc.wf_do_transition(self.env.ref('aite_ecm_workflow.trans_ecm_proc_transmettre'))
        with self.assertRaises(AccessError):
            doc.wf_do_transition(self.env.ref('aite_ecm_workflow.trans_ecm_proc_approuver'))
        with self.assertRaises(UserError):
            doc.add_version("procedure_v2.pdf", PDF)

    def test_04_reject(self):
        doc = self._doc()
        doc.add_version("procedure.pdf", PDF)
        doc.action_wf_launch()
        doc.wf_do_transition(self.env.ref('aite_ecm_workflow.trans_ecm_proc_transmettre'))
        doc.with_user(self.manager).action_wf_reject("Hors périmètre")
        self.assertEqual(doc.wf_status, 'rejected')
        self.assertEqual(doc.state, 'draft')

    def test_20_history_follows_the_document(self):
        """Étapes et commentaires ne se lisent qu'avec le document (S-09)."""
        other = self.env['res.users'].with_context(
            no_reset_password=True).create({
                'name': "Autre WF", 'login': "wf_autre",
                'email': "wf_autre@aite.test", 'groups_id': [(6, 0, [
                    self.env.ref('aite_courrier_base.group_agent').id])]})
        secret, common = self._doc(), self._doc()
        for doc in (secret, common):
            doc.add_version("procedure.pdf", PDF)
            doc.action_wf_launch()
            doc.wf_do_transition(self.env.ref(
                'aite_ecm_workflow.trans_ecm_proc_transmettre'), "Motif")
        secret.with_user(self.manager).confidentiality_id = self.env.ref(
            'aite_courrier_base.confidentiality_confidential')
        self.env.flush_all()
        self.env.invalidate_all()
        History = self.env['aite.workflow.history']
        domain = [('res_model', '=', 'aite.ecm.document'),
                  ('res_id', 'in', (secret | common).ids)]
        lines = History.search(domain)
        closed = lines.filtered(lambda l: l.res_id == secret.id)
        self.assertTrue(closed and closed < lines)
        mine = History.with_user(other)
        self.assertEqual(mine.search(domain), lines - closed)
        self.assertEqual(mine.search_count(domain), len(lines - closed))
        self.assertEqual(
            [count for _id, count in mine._read_group(
                domain, ['res_id'], ['__count'])], [len(lines - closed)])
        with self.assertRaises(AccessError):
            closed.with_user(other).read(['comment'])
        with self.assertRaises(AccessError):
            lines.with_user(other).read(['comment'])
        (lines - closed).with_user(other).read(['comment'])
        self.assertEqual(common.with_user(other).wf_history_ids, lines - closed)
        for user in (self.agent, self.manager):
            self.assertEqual(History.with_user(user).search(domain), lines)
            self.assertEqual(secret.with_user(user).wf_history_ids, closed)
        # Corbeille : lisible comme le document. Détruit : plus personne.
        common.action_trash()
        self.assertEqual(mine.search(domain), lines - closed)
        common.with_user(self.manager).sudo().with_context(
            disposition=SYSTEM_CALL).unlink()
        self.env.flush_all()
        self.assertFalse(mine.search(domain))
        with self.assertRaises(AccessError):
            (lines - closed).with_user(other).read(['comment'])

    def test_21_action_wizard_belongs_to_its_author(self):
        doc = self._doc()
        wizard = self.env['aite.workflow.action.wizard'].with_user(
            self.manager).create({'res_model': doc._name, 'res_id': doc.id,
                                  'comment': "Motif"})
        self.env.flush_all()
        self.env.invalidate_all()
        theirs = wizard.with_user(self.agent)
        self.assertFalse(theirs.search([('id', '=', wizard.id)]))
        with self.assertRaises(AccessError):
            theirs.read(['comment'])
        self.assertEqual(wizard.comment, "Motif")

    def test_22_steps_go_to_people_who_can_open(self):
        """Une étape confiée à un rôle ne cite pas le document ailleurs."""
        other = self.env['res.company'].create({'name': "Autre société"})
        away = self.env['res.users'].with_context(
            no_reset_password=True).create({
                'name': "Ailleurs WF", 'login': "wf_ailleurs",
                'email': "wf_ailleurs@aite.test", 'company_id': other.id,
                'company_ids': [(6, 0, other.ids)], 'groups_id': [(6, 0, [
                    self.env.ref('aite_courrier_base.group_agent').id])]})
        doc = self._doc()
        doc.add_version("procedure.pdf", PDF)
        doc.action_wf_launch()
        people = doc.sudo().activity_ids.user_id
        self.assertIn(self.agent, people)
        self.assertNotIn(away, people)
        self.assertNotIn(away.partner_id, doc.sudo().message_partner_ids)
        nobody = "aucune des personnes"
        self.assertFalse(doc.sudo().message_ids.filtered(
            lambda m: nobody in (m.body or '')))
        step = doc.wf_step_id.sudo()
        step.user_ids = away
        doc.sudo()._wf_notify_step(step)
        self.assertEqual(len(doc.sudo().message_ids.filtered(
            lambda m: nobody in (m.body or ''))), 1)
        # Mise à niveau : les activités posées avant sont retirées.
        old = doc.sudo().activity_schedule(
            'mail.mail_activity_data_todo', user_id=self.manager.id,
            summary="[Circuit] Rédaction")
        kept = doc.sudo().activity_ids
        old.sudo().user_id = away
        self.env.flush_all()
        spec = importlib.util.spec_from_file_location('post_migrate', file_path(
            'aite_ecm_workflow/migrations/18.0.2.0.4/post-migrate.py'))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.migrate(self.cr, '18.0.2.0.3')
        self.env.invalidate_all()
        self.assertEqual(doc.sudo().activity_ids, kept - old)
