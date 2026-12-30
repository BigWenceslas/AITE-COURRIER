# -*- coding: utf-8 -*-
"""Miroir ECM des pièces de courrier.

Chaque ``aite.courrier.document`` possède un ``aite.ecm.document`` jumeau,
rattaché au courrier (``res_model='aite.courrier'``). Les **pièces jointes ne
sont pas dupliquées** : chaque version ECM pointe vers l'``ir.attachment`` de
la version courrier correspondante.
"""
import hashlib
import logging

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.tools.misc import clean_context

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

_logger = logging.getLogger(__name__)


class AiteCourrierDocument(models.Model):
    _inherit = 'aite.courrier.document'

    ecm_document_id = fields.Many2one(
        comodel_name='aite.ecm.document', string="Document ECM",
        readonly=True, copy=False, index=True, ondelete='set null')

    @api.model
    def _system_fields(self):
        return super()._system_fields() | {'ecm_document_id'}

    # ------------------------------------------------------------------ #
    # Classement : Courrier / <année> / <référence>
    # ------------------------------------------------------------------ #
    def _ecm_folder(self):
        """Dossier ECM du courrier (créé au besoin)."""
        self.ensure_one()
        Folder = self.env['aite.ecm.folder'].sudo()
        root = self.env.ref('aite_courrier_ecm.folder_courrier',
                            raise_if_not_found=False)
        if not root:
            return Folder
        courrier = self.courrier_id
        date = courrier.date_received or fields.Date.context_today(self)
        year = str(getattr(date, 'year', fields.Date.today().year))
        year_folder = Folder.search([('name', '=', year),
                                     ('parent_id', '=', root.id)], limit=1)
        if not year_folder:
            year_folder = Folder.create({'name': year, 'parent_id': root.id})
        ref = courrier.reference or _("Brouillon %s") % courrier.id
        folder = Folder.search([('name', '=', ref),
                                ('parent_id', '=', year_folder.id)], limit=1)
        if not folder:
            folder = Folder.create({'name': ref, 'parent_id': year_folder.id,
                                    'description': courrier.subject or ''})
        return folder

    def _ecm_values(self):
        self.ensure_one()
        courrier = self.courrier_id
        dtype = self.env.ref('aite_courrier_ecm.type_courrier',
                             raise_if_not_found=False)
        vals = {
            'name': self.name,
            'type_id': dtype.id if dtype else False,
            'folder_id': self._ecm_folder().id or False,
            'confidentiality_id': courrier.confidentiality_id.id or False,
            'owner_id': (courrier.responsible_id or self.create_uid).id,
            'res_model': 'aite.courrier',
            'res_id': courrier.id,
            'description': courrier.subject or '',
        }
        if dtype:
            vals['properties'] = {
                'cour_reference': courrier.reference or '',
                'cour_type': courrier.type_id.name or '',
                'cour_expediteur': courrier.sender or '',
                'cour_date': fields.Date.to_string(courrier.date_received)
                if courrier.date_received else False,
            }
        return vals

    # ------------------------------------------------------------------ #
    # Synchronisation
    # ------------------------------------------------------------------ #
    @api.model
    def _ecm_held(self, ecm):
        """Double sous gel juridique : ses informations ne bougent plus
        (``aite_ecm_records`` peut ne pas être installé)."""
        return bool(hasattr(ecm, '_held_now') and ecm._held_now())

    def _ecm_raise_level(self, ecm):
        """Un courrier devenu confidentiel ferme aussi son double gelé : le
        gel protège la preuve, il ne la laisse pas ouverte. Jamais l'inverse."""
        self.ensure_one()
        level = self.courrier_id.confidentiality_id
        rank = {'CONF': 1, 'SEC': 2}
        if rank.get(level.code, 0) > rank.get(ecm.confidentiality_code, 0):
            ecm.with_context(records_bypass=SYSTEM_CALL,
                             ecm_from_courrier=True,
                             documents_skip_sync=True).write(
                                 {'confidentiality_id': level.id})

    def _ecm_sync(self):
        """Crée ou met à jour le jumeau ECM, versions comprises."""
        # Sans les ``default_*`` du contexte : ils viennent de l'utilisateur
        # et s'appliqueraient ici avec les droits du système.
        clean = self.with_context(clean_context(self.env.context))
        Document = clean.env['aite.ecm.document'].sudo()
        Version = clean.env['aite.ecm.document.version'].sudo()
        for piece in self:
            if not piece.courrier_id:
                continue
            ecm = piece.ecm_document_id
            vals = piece._ecm_values()
            Mirror = Version
            if not ecm:
                ecm = Document.with_context(ecm_from_courrier=True).create(vals)
                piece.sudo().write({'ecm_document_id': ecm.id})
                # Premier versement : tout l'historique de la pièce, même si
                # le dossier d'arrivée est sous gel juridique.
                Mirror = Version.with_context(records_bypass=SYSTEM_CALL)
            elif not self._ecm_held(ecm):
                # Réouverture d'abord : un document archivé a ses champs figés.
                if self.env.context.get('ecm_reopen') is SYSTEM_CALL:
                    piece._ecm_align_state(reopen=True)
                ecm.with_context(ecm_from_courrier=True,
                                 documents_skip_sync=True).write(vals)
            else:
                piece.sudo()._ecm_raise_level(ecm.sudo())
                if ecm.sudo()._frozen_by_hold():
                    # Versions manquantes : rattrapées à la levée.
                    continue
            # versions manquantes : même pièce jointe, pas de copie du fichier
            known = set(ecm.version_ids.mapped('attachment_id').ids)
            for version in piece.version_ids.sorted('id'):
                if version.attachment_id.id in known:
                    continue
                # Une copie de préservation a pu prendre ce numéro côté ECM :
                # deux fichiers différents ne portent jamais le même.
                label = version.version
                if label in ecm.version_ids.mapped('version'):
                    label = ecm._next_version_label()
                mirror = Mirror.create({
                    'document_id': ecm.id,
                    'version': label,
                    'attachment_id': version.attachment_id.id,
                    'file_size': version.file_size,
                    'mime_type': version.mime_type,
                    # Empreinte prise au moment du versement : sans elle, le
                    # sceau de cette version ne prouverait rien.
                    'sha256': hashlib.sha256(
                        version.attachment_id.sudo().raw or b'').hexdigest(),
                    'uploaded_by': version.uploaded_by.id,
                    'upload_date': version.upload_date,
                    'comment': _("Pièce de courrier %s")
                    % (piece.courrier_id.reference or ''),
                })
                # La version est créée directement (fichier partagé, pas de
                # copie) : on signale quand même son arrivée, sans quoi le
                # scellement et les miroirs externes ignoreraient les pièces
                # venues du courrier.
                ecm._version_registered(mirror)
            piece._ecm_align_state()
        return True

    def _ecm_align_state(self, reopen=False):
        """Une pièce verrouillée l'est aussi côté ECM. L'inverse demande une
        réouverture explicite : un document finalisé ou archivé dans l'ECM ne
        redescend pas parce que la pièce change."""
        self.ensure_one()
        ecm = self.ecm_document_id.sudo()
        rank = ('draft', 'final', 'archived')
        target = 'archived' if self.courrier_id.state == 'ar' else (
            'final' if self.state in ('final', 'archived') else 'draft')
        lowered = rank.index(target) < rank.index(ecm.state)
        if ecm.state != target and ecm.version_ids and lowered == reopen \
                and not self._ecm_held(ecm):
            ecm.with_context(ecm_from_courrier=True).write(
                ecm._state_vals(target))

    def _ecm_try_sync(self):
        for piece in self:
            try:
                with self.env.cr.savepoint():
                    piece._ecm_sync()
            except Exception as exc:  # noqa: BLE001 — le courrier prime
                _logger.warning("[courrier→ecm] %s : %s", piece.display_name, exc)

    # ------------------------------------------------------------------ #
    # Crochets
    # ------------------------------------------------------------------ #
    @api.model_create_multi
    def create(self, vals_list):
        pieces = super().create(vals_list)
        pieces._ecm_try_sync()
        return pieces

    def write(self, vals):
        reopened = self.filtered(
            lambda p: p.state in ('final', 'archived')) \
            if vals.get('state') == 'draft' else self.browse()
        res = super().write(vals)
        reopened.with_context(ecm_reopen=SYSTEM_CALL)._ecm_try_sync()
        if not self.env.context.get('ecm_from_courrier') and (
                {'name', 'state', 'folder_id', 'confidentiality_id'} & set(vals)):
            self._ecm_try_sync()
        return res

    def add_version(self, filename, datas):
        for piece in self:
            if piece.sudo().ecm_document_id._frozen_by_hold():
                raise UserError(_(
                    "Gel juridique actif : la pièce « %s » ne reçoit plus de "
                    "version.", piece.name))
            if not self.env.su and piece.sudo().ecm_document_id.is_locked:
                raise AccessError(_(
                    "Le document « %s » est finalisé ou archivé dans l'ECM : "
                    "il ne reçoit plus de version.", piece.name))
        version = super().add_version(filename, datas)
        self._ecm_try_sync()
        return version

    def _check_unlink_locked(self):
        """Supprimer la pièce supprime le fichier de son document ECM : le
        verrou et le gel juridique de ce dernier comptent aussi."""
        super()._check_unlink_locked()
        mirrors = self.sudo().ecm_document_id
        for ecm in mirrors:
            if self._ecm_held(ecm):
                raise UserError(_(
                    "Gel juridique actif : la pièce « %s » ne peut pas être "
                    "supprimée.", ecm.name))
        locked = mirrors.filtered('is_locked')
        if locked and not self._can_override_lock():
            raise AccessError(_(
                "Le document « %s » est finalisé ou archivé dans l'ECM : seul "
                "un administrateur peut supprimer la pièce.", locked[0].name))

    def unlink(self):
        self._check_unlink_locked()
        mirrors = self.mapped('ecm_document_id')
        # Les versions ECM pointent sur l'``ir.attachment`` de la version
        # courrier (fichier non dupliqué) avec ``ondelete='restrict'``. La
        # suppression de la pièce détruit ces pièces jointes : on retire donc
        # d'abord les versions miroir, sinon la base rejette la suppression.
        shared = self.mapped('version_ids.attachment_id')
        if mirrors and shared:
            self.env['aite.ecm.document.version'].sudo().search([
                ('document_id', 'in', mirrors.ids),
                ('attachment_id', 'in', shared.ids),
            ]).with_context(force_unlink=SYSTEM_CALL,
                            ecm_from_courrier=True).unlink()
        res = super().unlink()
        for ecm in mirrors:
            if ecm.exists() and ecm.active:
                try:
                    ecm.sudo().with_context(ecm_from_courrier=True).action_trash()
                except Exception:  # noqa: BLE001
                    pass
        return res

    # ------------------------------------------------------------------ #
    # Reprise
    # ------------------------------------------------------------------ #
    @api.model
    def _ecm_mirror_all(self, limit=None):
        pieces = self.sudo().search([('ecm_document_id', '=', False)],
                                    limit=limit)
        pieces._ecm_try_sync()
        return len(pieces)

    @api.model
    def _cron_ecm_mirror(self):
        """Filet de sécurité : reflète les pièces qui auraient échappé au
        miroir (imports, corrections en base)."""
        return self._ecm_mirror_all(limit=200)


class AiteEcmDocument(models.Model):
    """Le document ECM issu d'un courrier renvoie vers celui-ci et n'est pas
    modifiable indépendamment (le courrier reste la source)."""

    _inherit = 'aite.ecm.document'

    courrier_piece_id = fields.Many2one(
        comodel_name='aite.courrier.document', string="Pièce de courrier",
        compute='_compute_courrier_piece', store=True)
    # Stockés et indexés : sans eux, chercher « COUR-2026-0123 » dans l'ECM
    # ne trouvait rien — la référence du courrier ne vit que dans les
    # métadonnées du document, qui ne sont pas interrogeables simplement.
    courrier_reference = fields.Char(
        string="Référence du courrier", index=True, store=True,
        related='courrier_piece_id.courrier_id.reference')
    courrier_sender = fields.Char(
        string="Expéditeur du courrier", store=True,
        related='courrier_piece_id.courrier_id.sender')

    @api.model
    def _system_fields(self):
        return super()._system_fields() | {
            'courrier_piece_id', 'courrier_reference', 'courrier_sender'}

    @api.depends('res_model', 'res_id')
    def _compute_courrier_piece(self):
        Piece = self.env['aite.courrier.document'].sudo()
        for doc in self:
            doc.courrier_piece_id = Piece.search(
                [('ecm_document_id', '=', doc.id)], limit=1) if doc.id else False

    def add_version(self, filename, datas, comment=False):
        """Une version ajoutée côté ECM est répercutée sur la pièce de
        courrier (source unique), sauf si la pièce est verrouillée.

        Le document ECM peut être encore en brouillon alors que la pièce ne
        l'est plus (courrier archivé) : on refuse. Seule une copie de
        préservation, versée par le système sur un document lui-même figé, est
        admise ; elle reste alors côté ECM."""
        # Relevé avant le dépôt, pour chaque document.
        preservation = self.filtered('is_locked') if self.env.su \
            else self.browse()
        mirrored = self.browse() \
            if self.env.su and self.env.context.get('ecm_from_courrier') \
            else self.filtered('courrier_piece_id')
        for doc in mirrored:
            if doc.courrier_piece_id.sudo().is_locked \
                    and doc not in preservation:
                raise AccessError(_(
                    "La pièce de courrier « %s » est verrouillée : elle ne "
                    "reçoit plus de version.", doc.name))
        version = super().add_version(filename, datas, comment)
        for doc in mirrored:
            piece = doc.courrier_piece_id.sudo()
            if piece.is_locked or doc in preservation:
                continue
            if version.attachment_id.id not in \
                    piece.version_ids.mapped('attachment_id').ids:
                label = version.version
                if label in piece.version_ids.mapped('version'):
                    label = piece._next_version_label()
                self.env['aite.courrier.document.version'].sudo().create({
                    'document_id': piece.id,
                    'version': label,
                    'attachment_id': version.attachment_id.id,
                    'file_size': version.file_size,
                    'mime_type': version.mime_type,
                    'uploaded_by': version.uploaded_by.id,
                    'upload_date': version.upload_date,
                })
        return version

    def action_open_courrier(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window', 'res_model': 'aite.courrier',
                'res_id': self.res_id, 'view_mode': 'form'}


class AiteEcmDocument(models.Model):
    _inherit = 'aite.ecm.document'

    def _hold_released(self):
        """Le double rattrape ce qui a changé côté courrier pendant le gel."""
        res = super()._hold_released()
        if self:
            self.env['aite.courrier.document'].sudo().search(
                [('ecm_document_id', 'in', self.ids)])._ecm_try_sync()
        return res
