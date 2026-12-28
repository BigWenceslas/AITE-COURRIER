# -*- coding: utf-8 -*-
"""Champs tenus par le système.

Un champ calculé stocké, ou déclaré ``readonly``, n'est protégé que dans
l'interface : l'API standard d'Odoo accepte de l'écrire. Or une partie du code
s'appuie en ``sudo`` sur ces champs (dernière version servie, lien entre une
pièce de courrier et son document ECM, verrou). Ce mixin les réserve au code
serveur : un utilisateur ne peut ni les écrire, ni les fournir à la création,
ni les imposer par une valeur par défaut.
"""
from odoo import _, api, models
from odoo.exceptions import AccessError

# Marque, dans le contexte, un appel émis par le code serveur. Un client ne
# transmet que du JSON : il ne peut pas fournir cet objet, donc pas se faire
# passer pour le serveur. À comparer par identité (``is SYSTEM_CALL``).
SYSTEM_CALL = object()


class AiteSystemFieldsMixin(models.AbstractModel):
    _name = 'aite.system.fields.mixin'
    _description = "Champs réservés au système (AITE)"

    @api.model
    def _system_fields(self):
        """Noms des champs réservés ; chaque module complète la liste."""
        return set()

    @api.model
    def _check_system_fields(self, vals):
        if self.env.su or \
                self.env.context.get('aite_system_write') is SYSTEM_CALL:
            return
        reserved = self._system_fields() & set(vals)
        if reserved:
            raise AccessError(_(
                "Champ tenu par le système, non modifiable : %s.",
                ", ".join(sorted(reserved))))

    def _write_system(self, vals):
        """Écrit des champs réservés pour le compte de l'utilisateur, avec
        ses droits : contrairement à ``sudo``, les règles d'accès restent
        appliquées. À n'appeler qu'après les contrôles de l'action."""
        return self.with_context(aite_system_write=SYSTEM_CALL).write(vals)

    @api.model
    def default_get(self, fields_list):
        """Pour un champ réservé, seule compte la valeur par défaut du modèle.

        Celles du contexte (``default_*``) et les valeurs personnelles
        (``ir.default``) viennent de l'utilisateur ; elles suivent aussi les
        créations faites en ``sudo`` pour son compte, d'où l'absence
        d'exception pour ``sudo``.
        """
        defaults = super().default_get(fields_list)
        for name in self._system_fields() & set(defaults):
            field = self._fields[name]
            if field.default:
                defaults[name] = field.default(self)
            else:
                del defaults[name]
        return defaults

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            self._check_system_fields(vals)
        return super().create(vals_list)

    def write(self, vals):
        self._check_system_fields(vals)
        return super().write(vals)
