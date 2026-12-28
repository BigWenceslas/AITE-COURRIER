# -*- coding: utf-8 -*-
from odoo import api, models


class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    @api.model
    def _aite_version_models(self):
        return super()._aite_version_models() + ['aite.courrier.document.version']
