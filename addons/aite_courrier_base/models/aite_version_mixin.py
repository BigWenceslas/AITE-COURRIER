# -*- coding: utf-8 -*-
"""Immuabilité des versions, commune aux documents ECM et aux pièces de
courrier.

Une version naît par ``add_version`` du document, qui contrôle les droits, le
format et le verrou, puis trace l'opération. Aucun utilisateur n'en crée, n'en
modifie ni n'en supprime directement, quel que soit son rôle. La garde est dans
le modèle et pas seulement dans les droits : ceux-ci s'additionnent, et une
ligne ajoutée chez un client rouvrirait l'accès.
"""
from odoo import _, api, models
from odoo.exceptions import AccessError, UserError


class AiteVersionMixin(models.AbstractModel):
    _name = 'aite.version.mixin'
    _description = "Version immuable (AITE)"

    @api.model
    def _version_frozen_fields(self):
        """Champs figés dès la création, y compris pour le code serveur."""
        return {'document_id', 'version', 'attachment_id', 'file_size',
                'mime_type', 'sha256', 'uploaded_by', 'upload_date'}

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            raise AccessError(_(
                "Une version ne se crée pas directement : déposez le fichier "
                "sur le document."))
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.su:
            raise AccessError(_("Une version ne se modifie pas."))
        frozen = self._version_frozen_fields() & set(vals)
        if frozen:
            raise UserError(_(
                "Une version ne se modifie pas (%s).",
                ", ".join(sorted(frozen))))
        return super().write(vals)

    def _check_version_unlink(self):
        if self and not self.env.su:
            raise AccessError(_("Une version ne se supprime pas."))

    def unlink(self):
        self._check_version_unlink()
        return super().unlink()
