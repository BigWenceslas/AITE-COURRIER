# -*- coding: utf-8 -*-
"""L'historique des étapes suit les droits du courrier (S-09)."""
from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged

BASE = 'aite_courrier_base.group_'
ROLES = ('agent', 'assistant', 'compta', 'signer', 'archive', 'audit')


@tagged('post_install', '-at_install', 'aite_courrier_core')
class TestStepHistoryAccess(TransactionCase):

    @classmethod
    def _user(cls, login, group):
        return cls.env['res.users'].with_context(no_reset_password=True).create({
            'name': login, 'login': login, 'email': "%s@aite.test" % login,
            'groups_id': [(6, 0, [cls.env.ref(BASE + group).id])]})

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.others = {g: cls._user("hist_" + g, g) for g in ROLES}
        cls.author = cls._user("hist_auteur", 'agent')
        cls.manager = cls._user("hist_manager", 'manager')
        cls.admin = cls._user("hist_admin", 'admin')
        cls.secret, cls.common = (cls.env['aite.courrier'].with_user(
            cls.author).create({
                'subject': "Courrier", 'confidentiality_id': cls.env.ref(
                    'aite_courrier_base.confidentiality_' + level).id,
                'type_id': cls.env.ref('aite_courrier_base.type_entr').id})
            for level in ('confidential', 'internal'))
        # Le moteur de circuit écrit l'historique pour le compte de l'agent.
        (cls.secret | cls.common).action_launch_circuit()
        cls.lines = {c: c.sudo().step_history_ids
                     for c in (cls.secret, cls.common)}
        cls.lines[cls.secret].comment = "Motif réservé"
        cls.env.flush_all()
        cls.env.invalidate_all()

    def test_01_history_follows_the_courrier(self):
        History = self.env['aite.courrier.step.history']
        both = [('courrier_id', 'in', (self.secret | self.common).ids)]
        for role, user in self.others.items():
            with self.subTest(role=role):
                mine = History.with_user(user)
                self.assertEqual(mine.search(both), self.lines[self.common])
                self.assertEqual(mine.search_count(
                    both + [('comment', 'ilike', 'réservé')]), 0)
                with self.assertRaises(AccessError):
                    self.lines[self.secret].with_user(user).read(['comment'])
        for user in (self.author, self.manager, self.admin):
            with self.subTest(user=user.login):
                self.assertEqual(
                    History.with_user(user).search(both),
                    self.lines[self.secret] | self.lines[self.common])
        # Devenir responsable du courrier ouvre aussi son historique.
        agent = self.others['agent']
        self.secret.sudo().responsible_id = agent
        self.env.flush_all()
        self.assertTrue(self.lines[self.secret].with_user(agent).comment)

    def test_02_only_the_engine_writes_it(self):
        line = self.lines[self.common].with_user(self.author)
        self.assertEqual(line.user_id, self.author)
        for action in (
                lambda: line.write({'comment': "Réécrit"}),
                lambda: line.create({
                    'courrier_id': self.common.id, 'step_id': line.step_id.id,
                    'entered_date': fields.Datetime.now()}),
                lambda: self.common.with_user(self.author).write({
                    'step_history_ids': [(1, line.id, {'comment': "X"})]})):
            with self.assertRaises(AccessError), self.cr.savepoint():
                action()
                self.env.flush_all()
        step = self.common.current_step_id.circuit_id.step_ids.filtered(
            lambda s: not s.is_initial)[:1]
        self.common.with_user(self.author)._enter_step(step, comment="Vu")
        history = self.common.with_user(self.author).step_history_ids
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0].comment, "Vu")
        self.assertTrue(history[0].left_date)
        self.assertEqual(history[1].create_uid, self.author)
