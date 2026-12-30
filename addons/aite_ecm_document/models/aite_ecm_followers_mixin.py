# -*- coding: utf-8 -*-
from odoo import models


class AiteEcmFollowersMixin(models.AbstractModel):
    """Un message ne part qu'aux utilisateurs qui peuvent ouvrir
    l'enregistrement. Odoo notifie les abonnés sans revoir leurs droits : après
    un reclassement ou un départ d'équipe, ils liraient encore la suite. Les
    contacts externes (``share``) ne sont pas concernés."""

    _name = 'aite.ecm.followers.mixin'
    _description = "Notifications suivant les droits d'accès"

    def _can_open(self, user):
        """L'utilisateur peut ouvrir l'enregistrement, dans l'une de ses
        sociétés."""
        return self.with_user(user).with_context(
            allowed_company_ids=user.company_ids.ids).has_access('read')

    def _notify_get_recipients(self, message, msg_vals, **kwargs):
        recipients = super()._notify_get_recipients(message, msg_vals, **kwargs)
        if not self:
            return recipients
        self.ensure_one()
        internal = self.env['res.users'].sudo().browse(
            [r['uid'] for r in recipients if r.get('uid')]).filtered(
                lambda user: not user.share)
        closed = {user.id for user in internal if not self._can_open(user)}
        # Compte désactivé : Odoo le présente comme un contact externe.
        gone = self.env['res.users'].sudo().with_context(
            active_test=False).search([
                ('active', '=', False), ('share', '=', False),
                ('partner_id', 'in', [
                    r['id'] for r in recipients if not r.get('uid')])]).partner_id
        return [r for r in recipients
                if r.get('uid') not in closed and r['id'] not in gone.ids]
