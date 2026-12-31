# -*- coding: utf-8 -*-
"""Retire les activités de circuit confiées à des personnes qui ne peuvent
pas ouvrir le document : elles en citent le titre."""
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    activities = env['mail.activity'].search([
        ('res_model', '=', 'aite.ecm.document'),
        ('summary', '=like', '[Circuit]%')])
    documents = env['aite.ecm.document'].with_context(active_test=False)
    closed = activities.filtered(lambda a: a.user_id and not documents.browse(
        a.res_id)._can_open(a.user_id))
    if closed:
        _logger.info("[aite_ecm_workflow] %d activité(s) de circuit retirée(s) "
                     "à des personnes sans accès au document", len(closed))
        closed.unlink()
