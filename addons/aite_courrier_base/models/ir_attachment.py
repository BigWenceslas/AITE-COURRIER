# -*- coding: utf-8 -*-
"""Le fichier d'une version est aussi immuable que la version.

Odoo laisse modifier une pièce jointe à qui peut modifier l'enregistrement
auquel elle est rattachée. Pour le fichier d'une version, cela permettait de
remplacer un contenu sans nouvelle version ni trace.
"""
from odoo import _, api, models
from odoo.exceptions import AccessError


class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    @api.model
    def _aite_version_models(self):
        """Modèles de version dont ``attachment_id`` porte le fichier."""
        return []

    def _aite_check_version_file(self):
        """Refuse à un utilisateur de toucher au fichier d'une version. Le
        code serveur (indexation, lien du portail, purge) passe en ``sudo``."""
        if self.env.su or not self.ids:
            return
        for model in self._aite_version_models():
            if self.env[model].sudo().search_count(
                    [('attachment_id', 'in', self.ids)], limit=1):
                raise AccessError(_(
                    "Ce fichier appartient à une version de document : il ne "
                    "se modifie pas et ne se supprime pas. Déposez une "
                    "nouvelle version."))

    def write(self, vals):
        self._aite_check_version_file()
        return super().write(vals)

    def unlink(self):
        self._aite_check_version_file()
        return super().unlink()

    def _migrate(self):
        # Changement de stockage lancé par un administrateur (contrôlé par
        # ``force_storage``) : le contenu est recopié à l'identique.
        return super(IrAttachment, self.sudo())._migrate()
