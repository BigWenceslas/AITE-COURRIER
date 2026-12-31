# -*- coding: utf-8 -*-
"""Lignes de bordereaux dont le document est déjà détruit : leur société
n'était pas conservée. Avec une seule société, c'est elle. Sinon rien ne le
dit : lignes et certificats, qui citent les titres, reviennent aux managers."""
import logging

from odoo import SUPERUSER_ID, api

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    lines = env['aite.ecm.disposition.line'].search([
        ('document_id', '=', False), ('company_id', '=', False)])
    if not lines:
        return
    companies = env['res.company'].with_context(active_test=False).search([])
    if len(companies) == 1:
        lines.write({'company_id': companies.id})
        return
    lines.write({'restricted': True})
    _logger.info("[aite_ecm_records] %d ligne(s) de bordereau réservée(s) aux "
                 "managers : société d'origine inconnue", len(lines))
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
