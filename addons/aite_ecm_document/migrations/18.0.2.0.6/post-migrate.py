# -*- coding: utf-8 -*-
"""Recalcule les droits hérités des dossiers de classement.

Un sous-dossier créé après la désactivation de la seule personne autorisée sur
sa branche n'en avait pas hérité la restriction.
"""
from odoo import SUPERUSER_ID, api


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    folders = env['aite.ecm.folder'].with_context(active_test=False).search([])
    for name in ('effective_read_group_ids', 'effective_write_group_ids',
                 'effective_read_user_ids', 'effective_write_user_ids'):
        env.add_to_compute(folders._fields[name], folders)
    env.flush_all()
