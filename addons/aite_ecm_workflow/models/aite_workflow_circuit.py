# -*- coding: utf-8 -*-
from collections import defaultdict

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, ValidationError
from odoo.osv import expression


class AiteWorkflowCircuit(models.Model):
    """Le circuit déclare l'objet qu'il gouverne (``res_model``).

    Pour un courrier, le type reste la clé (un seul circuit actif par
    type) ; pour les autres objets, chaque application ajoute sa propre
    valeur de ``res_model`` (``selection_add``) et sa propre clé
    d'unicité (ex. type de dossier métier).
    """

    _inherit = 'aite.workflow.circuit'

    res_model = fields.Selection(
        selection=[('aite.courrier', "Courrier"),
                   ('aite.ecm.document', "Document ECM")],
        string="Objet gouverné", default='aite.courrier', required=True,
        index=True)
    # Le type de courrier n'est requis que pour les circuits de courrier.
    type_id = fields.Many2one(required=False)
    document_type_id = fields.Many2one(
        comodel_name='aite.ecm.document.type', string="Type de document ECM",
        ondelete='restrict', index=True)

    @api.constrains('active', 'type_id', 'document_type_id', 'res_model')
    def _check_unique_active_per_type(self):
        for circuit in self:
            if circuit.res_model == 'aite.courrier' and not circuit.type_id:
                raise ValidationError(_(
                    "Un circuit de courrier doit préciser son type de "
                    "courrier."))
            if circuit.res_model == 'aite.ecm.document' \
                    and not circuit.document_type_id:
                raise ValidationError(_(
                    "Un circuit de document ECM doit préciser son type de "
                    "document."))
            if not circuit.active:
                continue
            if circuit.type_id and self.search_count([
                    ('type_id', '=', circuit.type_id.id),
                    ('active', '=', True), ('id', '!=', circuit.id)]):
                raise ValidationError(_(
                    "Un seul circuit actif est autorisé par type de "
                    "courrier : le type « %s » possède déjà un circuit "
                    "actif.", circuit.type_id.display_name))
            if circuit.document_type_id and self.search_count([
                    ('document_type_id', '=', circuit.document_type_id.id),
                    ('active', '=', True), ('id', '!=', circuit.id)]):
                raise ValidationError(_(
                    "Un seul circuit actif par type de document : « %s » en "
                    "possède déjà un.", circuit.document_type_id.name))


class AiteWorkflowHistory(models.Model):
    """Historique d'étapes générique (tout objet gouverné par un circuit)."""

    _name = 'aite.workflow.history'
    _description = "Historique de circuit"
    _order = 'id desc'

    res_model = fields.Char(string="Modèle", required=True, index=True)
    res_id = fields.Many2oneReference(
        string="ID enregistrement", model_field='res_model', required=True,
        index=True)
    res_ref = fields.Char(string="Référence")
    circuit_id = fields.Many2one(
        comodel_name='aite.workflow.circuit', string="Circuit",
        ondelete='set null')
    step_id = fields.Many2one(
        comodel_name='aite.workflow.step', string="Étape", required=True,
        ondelete='restrict')
    entered_date = fields.Datetime(string="Entrée", required=True,
                                   default=fields.Datetime.now)
    left_date = fields.Datetime(string="Sortie")
    user_id = fields.Many2one(
        comodel_name='res.users', string="Par",
        default=lambda self: self.env.user)
    transition_id = fields.Many2one(
        comodel_name='aite.workflow.transition', string="Transition",
        ondelete='set null')
    comment = fields.Text(string="Commentaire")
    duration_hours = fields.Float(
        string="Durée (h)", compute='_compute_duration', store=True)

    @api.depends('entered_date', 'left_date')
    def _compute_duration(self):
        for line in self:
            if line.entered_date and line.left_date:
                delta = line.left_date - line.entered_date
                line.duration_hours = delta.total_seconds() / 3600.0
            else:
                line.duration_hours = 0.0

    # ------------------------------------------------------------------ #
    # Droits : une ligne suit l'enregistrement dont elle raconte le circuit
    # ------------------------------------------------------------------ #
    # ``res_model`` / ``res_id`` désignent des modèles différents : une règle
    # d'accès ne sait pas l'exprimer. Même principe que ``mail.activity``.
    @api.model
    def _readable_domain(self):
        domains = []
        for (name,) in self.sudo()._read_group([], ['res_model']):
            if name not in self.env:
                continue
            Model = self.env[name].with_context(active_test=False)
            if Model.has_access('read'):
                domains.append([('res_model', '=', name),
                                ('res_id', 'in', Model._search([]))])
        return expression.OR(domains) if domains else expression.FALSE_DOMAIN

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None):
        if not self.env.su:
            domain = expression.AND([domain, self._readable_domain()])
        return super()._search(domain, offset, limit, order)

    def _check_access(self, operation):
        result = super()._check_access(operation)
        if not self or self.env.su:
            return result
        checked = self - result[0] if result else self
        ids_by_model = defaultdict(set)
        for line in checked.sudo():
            ids_by_model[line.res_model].add(line.res_id)
        readable = {
            name: set(self.env[name].browse(ids).exists()
                      ._filtered_access('read').ids)
            for name, ids in ids_by_model.items() if name in self.env}
        closed = checked.sudo().filtered(
            lambda l: l.res_id not in readable.get(l.res_model, ()))
        if not closed:
            return result
        forbidden = self.browse(
            (result[0].ids if result else []) + closed.ids)
        return forbidden, lambda: AccessError(_(
            "L'historique d'un circuit ne se lit que si l'on peut ouvrir le "
            "document ou le dossier concerné."))
