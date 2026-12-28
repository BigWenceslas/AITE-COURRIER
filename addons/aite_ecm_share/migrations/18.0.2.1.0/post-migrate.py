# -*- coding: utf-8 -*-
"""Renouvelle le jeton de tous les liens de partage.

Avant cette version, les liens étaient lisibles par des comptes qui ne
pouvaient pas lire le document. Les anciens liens cessent donc de fonctionner,
y compris les liens expirés, épuisés ou désactivés, qui auraient pu être
rouverts avec le même jeton. Les réglages et l'historique sont conservés :
il suffit de renvoyer la nouvelle adresse aux destinataires.
"""
import logging
import secrets

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    shares = env['aite.ecm.share'].with_context(active_test=False).search([])
    Log = env['aite.courrier.audit.log']
    for share in shares:
        still_valid = share._check_valid()
        share.write({'token': secrets.token_urlsafe(24)})
        if still_valid:
            Log._log(env, "Lien de partage renouvelé", 'warn',
                     'aite.ecm.document', share.document_id.id,
                     share.document_id.reference,
                     "« %s » : nouvelle adresse à renvoyer%s" % (
                         share.name, " à %s" % share.recipient
                         if share.recipient else ""), 'system')
    _logger.info("[aite_ecm_share] %d jeton(s) de partage renouvelé(s)",
                 len(shares))
