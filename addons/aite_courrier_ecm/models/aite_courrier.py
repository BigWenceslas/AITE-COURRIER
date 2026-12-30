# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)


class AiteCourrier(models.Model):
    """Le courrier expose ses documents ECM et propage sa confidentialité."""

    _inherit = 'aite.courrier'

    ecm_document_count = fields.Integer(
        string="Documents ECM", compute='_compute_ecm_document_count')

    def _compute_ecm_document_count(self):
        Document = self.env['aite.ecm.document']
        for courrier in self:
            courrier.ecm_document_count = Document.search_count([
                ('res_model', '=', 'aite.courrier'),
                ('res_id', '=', courrier.id)]) if courrier.id else 0

    def action_view_ecm_documents(self):
        self.ensure_one()
        action = self.env['ir.actions.actions']._for_xml_id(
            'aite_ecm_document.action_aite_ecm_document')
        action['name'] = _("Documents ECM — %s") % (self.reference or self.subject)
        action['domain'] = [('res_model', '=', 'aite.courrier'),
                            ('res_id', '=', self.id)]
        action['context'] = {'default_res_model': 'aite.courrier',
                             'default_res_id': self.id}
        return action

    def write(self, vals):
        # Sortie des archives, déjà contrôlée par le courrier : les documents
        # ECM suivent.
        leaving = self.filtered(lambda c: c.state == 'ar') \
            if vals.get('state', 'ar') != 'ar' else self.browse()
        res = super().write(vals)
        leaving.mapped('document_ids').with_context(
            ecm_reopen=SYSTEM_CALL)._ecm_try_sync()
        if {'reference', 'confidentiality_id', 'state', 'subject',
                'responsible_id'} & set(vals):
            self.mapped('document_ids')._ecm_try_sync()
        return res

    def unlink(self):
        """Supprimer le courrier emporterait ses pièces, donc le fichier de
        leurs doubles gelés."""
        self.check_access('unlink')
        pieces = self.sudo().document_ids
        if any(pieces._ecm_held(ecm) for ecm in pieces.ecm_document_id):
            raise UserError(_(
                "Gel juridique actif sur une pièce : ce courrier ne peut pas "
                "être supprimé."))
        return super().unlink()
