# -*- coding: utf-8 -*-
"""Réserve les dossiers du personnel aux ressources humaines et aux managers."""
import logging

from odoo.tools.sql import column_exists

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

_logger = logging.getLogger(__name__)


def restrict_personnel_files(env):
    """Restreint le dossier de classement des dossiers du personnel.

    Un dossier déjà restreint (par lui-même ou par sa branche) garde ses
    droits : ils ont été choisis par l'administrateur. Un type sans dossier de
    classement, ou rangé dans un dossier ouvert à tous, est ramené sur
    « Dossiers du personnel ». Renvoie le type concerné.
    """
    dtype = env.ref('aite_ecm_dossier.dossier_type_salarie',
                    raise_if_not_found=False)
    if not dtype:
        return env['aite.ecm.dossier.type']
    group = env.ref('aite_courrier_base.group_rh')
    standard = env.ref('aite_ecm_document.folder_rh_dossiers',
                       raise_if_not_found=False) or env['aite.ecm.folder']

    def is_open(folder, operation):
        return not (folder['effective_%s_group_ids' % operation]
                    or folder['effective_%s_user_ids' % operation])

    if not dtype.folder_id or (
            dtype.folder_id != standard and is_open(dtype.folder_id, 'read')):
        if not standard:
            standard = env['aite.ecm.folder'].create(
                {'name': "Dossiers du personnel"})
            env['ir.model.data'].create({
                'module': 'aite_ecm_document', 'name': 'folder_rh_dossiers',
                'model': standard._name, 'res_id': standard.id,
                'noupdate': True})
        former = dtype.folder_id
        _logger.warning(
            "[aite_ecm_dossier] « %s » était classé dans « %s », ouvert à "
            "tous : reclassé dans « %s ».", dtype.name,
            former.complete_name or "—", standard.complete_name)
        dtype.folder_id = standard
        _move_documents(env, dtype, former)
    for folder in dtype.folder_id | standard:
        if is_open(folder, 'read'):
            folder.read_group_ids = [(4, group.id)]
        if is_open(folder, 'write'):
            # Écrire n'est pas donné à plus de monde que lire.
            folder.write({
                'write_group_ids': [(6, 0, folder.effective_read_group_ids.ids)],
                'write_user_ids': [(6, 0, folder.effective_read_user_ids.ids)]})
        _logger.info("[aite_ecm_dossier] « %s » : %s", folder.complete_name,
                     (folder.access_summary or '').replace('\n', ' ; '))
        if group in folder.effective_read_group_ids \
                and group not in folder.effective_write_group_ids:
            _logger.warning(
                "[aite_ecm_dossier] « %s » : les ressources humaines lisent "
                "mais n'écrivent pas, l'écriture étant déjà réservée. "
                "Ajoutez-les aux droits d'écriture si besoin.",
                folder.complete_name)
    _warn_open_documents(env, dtype)
    return dtype


def _staff_documents(env, dtype):
    """Documents rattachés aux dossiers de ce type, corbeille comprise, que
    leur classement et leur confidentialité laissent ouverts à tous."""
    dossiers = env['aite.ecm.dossier'].with_context(active_test=False).search(
        [('type_id', '=', dtype.id)])
    documents = env['aite.ecm.document'].with_context(active_test=False).search([
        '|', ('id', 'in', dossiers.piece_ids.document_id.ids),
        '&', ('res_model', '=', 'aite.ecm.dossier'),
        ('res_id', 'in', dossiers.ids)])
    return documents.filtered(lambda d: not (
        d.folder_id.effective_read_group_ids
        or d.folder_id.effective_read_user_ids))


def _move_documents(env, dtype, former):
    """Les documents des dossiers du personnel suivent le reclassement. Un
    document sous gel juridique ne bouge pas : il est signalé ensuite."""
    branch = env['aite.ecm.folder'].with_context(active_test=False).search(
        [('id', 'child_of', former.ids)]) if former else former
    documents = _staff_documents(env, dtype).filtered(
        lambda d: not d.folder_id or d.folder_id in branch)
    # Colonne d'un autre module, peut-être pas encore chargé.
    if documents and column_exists(
            env.cr, 'aite_ecm_document', 'legal_hold_active'):
        env.flush_all()
        env.cr.execute("SELECT id FROM aite_ecm_document WHERE id IN %s "
                       "AND legal_hold_active", [tuple(documents.ids)])
        documents -= documents.browse(row[0] for row in env.cr.fetchall())
    documents.sudo().with_context(ecm_restrict=SYSTEM_CALL).write(
        {'folder_id': dtype.folder_id.id})
    _logger.info("[aite_ecm_dossier] %d document(s) déplacé(s) avec le type",
                 len(documents))


def _warn_open_documents(env, dtype):
    remaining = _staff_documents(env, dtype).filtered(
        lambda d: d.confidentiality_code not in ('CONF', 'SEC'))
    if remaining:
        _logger.warning(
            "[aite_ecm_dossier] %d document(s) de dossiers du personnel "
            "restent rangés dans un dossier ouvert à tous (classement choisi, "
            "ou gel juridique) : %s. Réservez-les à la main.", len(remaining),
            ", ".join(remaining.mapped('reference')))


def post_init_hook(env):
    restrict_personnel_files(env)
