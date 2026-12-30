# -*- coding: utf-8 -*-
"""Sceaux de documents déjà éliminés : rien ne dit plus qui pouvait les lire,
ni à quelle société ils appartenaient. Ils reviennent aux managers."""
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    cr.execute("UPDATE aite_ecm_seal SET restricted = TRUE "
               "WHERE document_id IS NULL")
    if cr.rowcount:
        _logger.info("[aite_ecm_sae] %d sceau(x) de documents éliminés "
                     "réservés aux managers", cr.rowcount)
