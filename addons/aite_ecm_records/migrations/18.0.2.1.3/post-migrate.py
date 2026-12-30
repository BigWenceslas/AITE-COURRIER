# -*- coding: utf-8 -*-
"""Marque les lignes de bordereaux déjà exécutés dont le document venait d'un
dossier réservé, ou des dossiers du personnel que ``aite_ecm_dossier`` réserve
juste après ; rend leur certificat confidentiel."""
import logging

from odoo import SUPERUSER_ID, api

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    Folder = env['aite.ecm.folder'].with_context(active_test=False)
    folders = Folder.search(['|', ('effective_read_group_ids', '!=', False),
                             ('effective_read_user_ids', '!=', False)])
    staff = env.ref('aite_ecm_document.folder_rh_dossiers',
                    raise_if_not_found=False)
    if staff:
        folders |= Folder.search([('id', 'child_of', staff.id)])
    lines = env['aite.ecm.disposition.line'].search([
        ('document_id', '=', False),
        ('folder', 'in', folders.mapped('complete_name'))])
    lines.write({'restricted': True})
    # Le certificat cite les titres.
    level = env.ref('aite_courrier_base.confidentiality_confidential',
                    raise_if_not_found=False)
    certificates = lines.disposition_id.certificate_document_id.filtered(
        lambda d: d.confidentiality_code not in ('CONF', 'SEC'))
    if level and certificates:
        held = certificates._held_now()
        (certificates - held).with_context(ecm_restrict=SYSTEM_CALL).write(
            {'confidentiality_id': level.id})
        if held:
            _logger.warning(
                "[aite_ecm_records] certificat(s) sous gel juridique à rendre "
                "confidentiels : %s", ", ".join(held.mapped('reference')))
