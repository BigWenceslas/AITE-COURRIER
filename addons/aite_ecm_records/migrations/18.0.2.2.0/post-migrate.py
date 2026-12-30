# -*- coding: utf-8 -*-
"""Remet d'aplomb les gels déjà posés.

Les documents en corbeille d'un dossier gelé et ceux d'un dossier de classement
archivé n'étaient pas marqués : la purge pouvait les détruire. Signale aussi
les gels levés sans passer par l'action de levée, à contrôler à la main.
"""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    Hold = env['aite.ecm.legal.hold']
    documents = env['aite.ecm.document']
    for hold in Hold.search([('state', '=', 'active')]):
        documents |= hold._covered_documents()
    missing = documents.filtered(lambda d: not d.legal_hold_active)
    missing._retention_recompute_ids()
    _logger.info("[aite_ecm_records] gels actifs : %d document(s) couvert(s), "
                 "dont %d jusqu'ici non protégé(s)", len(documents),
                 len(missing))
    odd = Hold.search([('state', '=', 'lifted'), '|',
                       ('date_end', '=', False), ('lift_reason', '=', False)])
    if odd:
        _logger.warning(
            "[aite_ecm_records] %d gel(s) levé(s) sans date ou sans motif, à "
            "contrôler : %s", len(odd), ", ".join(odd.mapped('name')))
