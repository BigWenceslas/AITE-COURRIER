# -*- coding: utf-8 -*-
"""Ferme les dossiers du personnel existants.

Le groupe « Ressources humaines » est créé vide : seuls les managers et les
administrateurs les voient tant que personne n'y est inscrit. Abonnements et
activités de ceux qui ne peuvent plus les lire sont retirés.
"""
import logging

from odoo import SUPERUSER_ID, api

from odoo.addons.aite_ecm_dossier.hooks import restrict_personnel_files

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    if not version:
        return
    env = api.Environment(cr, SUPERUSER_ID, {})
    dtype = restrict_personnel_files(env)
    if not dtype:
        return
    # Tout ce qui est rangé dans la branche se ferme : dossiers de tous les
    # types qui y pointent, et documents.
    types = env['aite.ecm.dossier.type'].with_context(active_test=False).search(
        [('folder_id', 'child_of', dtype.folder_id.id)])
    dossiers = env['aite.ecm.dossier'].with_context(active_test=False).search(
        [('type_id', 'in', types.ids)])
    documents = env['aite.ecm.document'].with_context(active_test=False).search(
        [('folder_id', 'child_of', dtype.folder_id.id)])
    unsubscribed = activities = 0
    for records in (dossiers, documents):
        users = env['res.users'].with_context(active_test=False).search([
            ('share', '=', False),
            '|', ('partner_id', 'in', records.message_partner_ids.ids),
            ('id', 'in', records.activity_ids.user_id.ids)])
        for user in users:
            closed = records.filtered(lambda r, u=user: (
                u.partner_id in r.message_partner_ids
                or u in r.activity_ids.user_id) and not r._can_open(u))
            unsubscribed += len(closed.filtered(
                lambda r, u=user: u.partner_id in r.message_partner_ids))
            closed.message_unsubscribe(user.partner_id.ids)
            todo = closed.activity_ids.filtered(
                lambda a, u=user: a.user_id == u)
            activities += len(todo)
            todo.unlink()
    _logger.info(
        "[aite_ecm_dossier] %d dossier(s) et %d document(s) fermés, %d "
        "abonnement(s) et %d activité(s) retirés", len(dossiers),
        len(documents), unsubscribed, activities)
    orphans = dossiers.filtered(
        lambda d: d.responsible_id and not d._can_open(d.responsible_id))
    if orphans:
        _logger.warning(
            "[aite_ecm_dossier] %d dossier(s) du personnel ont un responsable "
            "qui n'y a plus accès : %s. Inscrivez ces personnes au groupe "
            "« Ressources humaines » si elles doivent les traiter.",
            len(orphans),
            ", ".join(sorted(set(orphans.responsible_id.mapped('login')))))
    shared = documents.filtered(lambda d: d.shared_user_ids | d.editor_user_ids)
    if shared:
        _logger.warning(
            "[aite_ecm_dossier] %d document(s) du personnel restent ouverts "
            "aux personnes avec qui ils ont été partagés nommément : %s.",
            len(shared), ", ".join(shared.mapped('reference')))
