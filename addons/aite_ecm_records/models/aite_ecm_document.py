# -*- coding: utf-8 -*-
"""Le document ECM vu par le records management : règle applicable, échéance,
cycle de vie archivistique, gel juridique et protection contre la destruction.
"""
import logging

from dateutil.relativedelta import relativedelta

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError

from odoo.addons.aite_courrier_base.models.aite_system_fields_mixin import (
    SYSTEM_CALL)

_logger = logging.getLogger(__name__)

RETENTION_STATES = [
    ('none', "Sans politique"),
    ('current', "Utilité courante"),
    ('intermediate', "Archive intermédiaire"),
    ('expired', "Échue — sort final à appliquer"),
    ('permanent', "Conservation définitive"),
    ('disposed', "Éliminée"),
]


# Réservation et champ de dépôt : manipulation du document, pas contenu.
HANDLING_FIELDS = {'checkout_user_id', 'checkout_date', 'checkout_expiry',
                   'upload_file', 'upload_filename', 'upload_comment'}


class AiteEcmDocument(models.Model):
    _inherit = 'aite.ecm.document'

    retention_rule_id = fields.Many2one(
        comodel_name='aite.ecm.retention.rule', string="Règle de conservation",
        readonly=True, copy=False, index=True,
        help="Déterminée automatiquement d'après le type, le dossier et la "
             "confidentialité ; forcée si « Règle imposée » est renseignée.")
    retention_rule_forced_id = fields.Many2one(
        comodel_name='aite.ecm.retention.rule', string="Règle imposée",
        help="Choisir une règle ici l'emporte sur la détermination "
             "automatique.")
    retention_start = fields.Date(string="Départ de la conservation",
                                  readonly=True, copy=False)
    retention_deadline = fields.Date(string="Échéance de conservation",
                                     readonly=True, copy=False, index=True)
    retention_state = fields.Selection(
        selection=RETENTION_STATES, string="Cycle de vie archivistique",
        default='none', readonly=True, copy=False, index=True)
    final_fate = fields.Selection(
        selection=[('destroy', "Élimination"),
                   ('keep', "Conservation définitive"),
                   ('review', "Revue avant décision")],
        string="Sort final", readonly=True, copy=False)
    retention_note = fields.Char(string="Précision", readonly=True,
                                 copy=False)
    legal_hold_ids = fields.Many2many(
        comodel_name='aite.ecm.legal.hold',
        relation='aite_ecm_legal_hold_document_rel',
        column1='document_id', column2='hold_id', string="Gels juridiques",
        copy=False)
    legal_hold_active = fields.Boolean(
        string="Sous gel juridique", compute='_compute_legal_hold',
        store=True, index=True)
    legal_hold_names = fields.Char(compute='_compute_legal_hold_names')
    disposition_line_ids = fields.One2many(
        comodel_name='aite.ecm.disposition.line', inverse_name='document_id',
        string="Bordereaux")
    box_id = fields.Many2one(comodel_name='aite.ecm.box',
                             string="Boîte d'archives physique")
    paper_original = fields.Boolean(
        string="Original papier conservé",
        help="Cochez si l'exemplaire papier fait foi et doit être conservé.")
    personal_data = fields.Boolean(
        string="Contient des données personnelles",
        help="Signale les documents soumis à une purge à échéance et au "
             "registre des traitements.")

    # ================================================================== #
    # Gel juridique
    # ================================================================== #
    def _legal_holds(self):
        """Gels actifs qui couvrent chaque document (directement ou par un
        dossier parent) : ``{id du document: gels}``."""
        Hold = self.env['aite.ecm.legal.hold'].sudo()
        by_folder = {}
        # Archiver un dossier de classement ne lève pas le gel.
        for hold in Hold.search([('state', '=', 'active')]).with_context(
                active_test=False):
            for folder in hold.folder_ids:
                by_folder.setdefault(folder.id, Hold.browse())
                by_folder[folder.id] |= hold
        result = {}
        for doc in self:
            holds = doc.legal_hold_ids.filtered(lambda h: h.state == 'active')
            folder = doc.folder_id
            while folder:
                holds |= by_folder.get(folder.id, Hold.browse())
                folder = folder.parent_id
            result[doc.id] = holds
        return result

    # Deux méthodes distinctes : Odoo refuse qu'un même calcul alimente à la
    # fois un champ stocké et un champ non stocké.
    @api.depends('legal_hold_ids.state', 'folder_id')
    def _compute_legal_hold(self):
        holds = self.sudo()._legal_holds()
        for doc in self:
            doc.legal_hold_active = bool(holds.get(doc.id))

    @api.depends('legal_hold_ids.state', 'folder_id')
    def _compute_legal_hold_names(self):
        holds = self.sudo()._legal_holds()
        for doc in self:
            doc.legal_hold_names = ", ".join(
                holds.get(doc.id, self.env['aite.ecm.legal.hold']).mapped('name'))

    # ================================================================== #
    # Détermination de la règle et de l'échéance
    # ================================================================== #
    def _retention_find_rule(self):
        self.ensure_one()
        if self.retention_rule_forced_id:
            return self.retention_rule_forced_id
        rules = self.env['aite.ecm.retention.rule'].sudo().search(
            [], order='sequence, id')
        for rule in rules:
            if rule.matches(self):
                return rule
        return self.env['aite.ecm.retention.rule']

    def _retention_start_date(self, rule):
        """Date de départ selon le déclencheur de la règle."""
        self.ensure_one()
        if rule.trigger == 'create':
            return fields.Date.to_date(self.create_date)
        if rule.trigger == 'final':
            if self.state not in ('final', 'archived'):
                return False
            return fields.Date.to_date(self.final_date or self.write_date)
        if rule.trigger == 'archive':
            if self.state != 'archived':
                return False
            return fields.Date.to_date(self.archived_date or self.write_date)
        if rule.trigger == 'close':
            if self.res_model and self.res_id:
                record = self.env[self.res_model].sudo().browse(self.res_id)
                for field_name in ('date_done', 'date_close', 'date_archived'):
                    if field_name in record._fields and record[field_name]:
                        return fields.Date.to_date(record[field_name])
            if self.state != 'archived':
                return False
            return fields.Date.to_date(self.archived_date or self.write_date)
        if rule.trigger == 'meta':
            value = (self.properties or {})
            if isinstance(value, list):     # format liste de définitions
                value = {p.get('name'): p.get('value') for p in value
                         if isinstance(p, dict)}
            raw = value.get(rule.trigger_property) if isinstance(value, dict) \
                else False
            return fields.Date.to_date(raw) if raw else False
        return False

    def _retention_compute(self):
        """Applique la politique à ces documents (silencieux, idempotent)."""
        today = fields.Date.context_today(self)
        for doc in self:
            rule = doc._retention_find_rule()
            if not rule:
                doc.sudo().write({
                    'retention_rule_id': False, 'retention_start': False,
                    'retention_deadline': False, 'final_fate': False,
                    'retention_state': 'none',
                    'retention_note': _("Aucune règle applicable")})
                continue
            start = doc._retention_start_date(rule)
            vals = {'retention_rule_id': rule.id, 'final_fate': rule.final_fate,
                    'retention_start': start}
            if not start:
                vals.update({'retention_deadline': False,
                             'retention_state': 'current',
                             'retention_note': _(
                                 "En attente du déclencheur : %s")
                             % dict(rule._fields['trigger'].selection).get(
                                 rule.trigger)})
                doc.sudo().write(vals)
                continue
            deadline = start + rule._delta()
            vals['retention_deadline'] = deadline
            if doc.legal_hold_active:
                state = 'intermediate'
                note = _("Gel juridique : %s") % doc.legal_hold_names
            elif rule.final_fate == 'keep' and deadline <= today:
                state, note = 'permanent', _("Conservation définitive")
            elif deadline <= today:
                state = 'expired'
                note = _("Échue le %s — sort final : %s") % (
                    deadline, dict(rule._fields['final_fate'].selection).get(
                        rule.final_fate))
            elif doc.state == 'archived':
                state, note = 'intermediate', _("Archive intermédiaire")
            else:
                state, note = 'current', _("Utilité courante")
            vals.update({'retention_state': state, 'retention_note': note})
            doc.sudo().write(vals)
        return True

    def _legal_hold_recompute(self):
        """Force le recalcul du gel juridique.

        ``legal_hold_active`` est stocké et ne dépend que de
        ``legal_hold_ids`` et de ``folder_id`` : un gel posé sur un *dossier*
        ne déclenche donc aucun recalcul automatique sur les documents qu'il
        contient. Sans cet appel explicite, la protection resterait inactive.
        """
        self.env.add_to_compute(self._fields['legal_hold_active'], self)
        self.flush_recordset(['legal_hold_active'])
        self.invalidate_recordset(['legal_hold_names'])
        return True

    def _retention_recompute_ids(self):
        self._legal_hold_recompute()
        return self._retention_compute()

    @api.model
    def _retention_recompute(self, limit=None):
        docs = self.sudo().search([], limit=limit)
        docs._retention_compute()
        return len(docs)

    def _retention_reviewer(self):
        """Qui décide du sort final : le responsable désigné, sinon le
        propriétaire, sinon un manager — s'il peut ouvrir le document."""
        self.ensure_one()
        for user in self.retention_rule_id.review_user_id | self.owner_id:
            if user.active and self._can_open(user):
                return user
        managers = self.env['res.users'].search([
            ('groups_id', 'in', self.env.ref(
                'aite_courrier_base.group_manager').ids),
            ('share', '=', False)], order='id')
        return next((user for user in managers if self._can_open(user)), None)

    @api.model
    def _cron_retention(self):
        """Recalcule la politique et signale les échéances (quotidien)."""
        count = self._retention_recompute()
        expired = self.sudo().search([('retention_state', '=', 'expired'),
                                      ('legal_hold_active', '=', False)])
        to_review = expired.filtered(lambda d: d.final_fate == 'review')
        for doc in to_review:
            asked = doc.activity_ids.filtered(
                lambda a: a.summary and a.summary.startswith("[Conservation]"))
            # La personne n'a plus accès au document : la revue change de main.
            gone = asked.filtered(lambda a, d=doc: not (
                a.user_id.active and d._can_open(a.user_id)))
            gone.unlink()
            if asked - gone:
                continue
            user = doc._retention_reviewer()
            if not user:
                _logger.warning("[records] %s : personne pour la revue de fin "
                                "de conservation", doc.reference)
                continue
            doc.sudo().activity_schedule(
                'mail.mail_activity_data_todo', user_id=user.id,
                summary=_("[Conservation] Revue de %s") % doc.reference,
                note=_("La durée de conservation est échue (%s). Décidez du "
                       "sort final : conserver, éliminer ou prolonger.")
                % doc.retention_deadline)
        _logger.info("[records] %d documents évalués, %d échus, %d en revue",
                     count, len(expired), len(to_review))
        return True

    # ================================================================== #
    # Décisions manuelles
    # ================================================================== #
    def _records_manager(self):
        return self.env.user._is_superuser() or self.env.user.has_group(
            'aite_courrier_base.group_archive') or self.env.user.has_group(
            'aite_courrier_base.group_manager') or self.env.user.has_group(
            'aite_courrier_base.group_admin')

    def action_retention_keep(self):
        """Décider la conservation définitive."""
        if not self._records_manager():
            raise UserError(_("Réservé aux archivistes et managers."))
        self.check_access('read')
        for doc in self:
            doc.sudo().write({'retention_state': 'permanent',
                              'final_fate': 'keep',
                              'retention_note': _("Conservation définitive "
                                                  "décidée par %s")
                              % self.env.user.name})
            doc._audit(doc, _("Conservation définitive"), 'ok', '')
        return True

    def action_retention_extend(self):
        """Prolonger d'un an (décision motivée par l'activité en cours)."""
        if not self._records_manager():
            raise UserError(_("Réservé aux archivistes et managers."))
        self.check_access('read')
        for doc in self:
            if not doc.retention_deadline:
                continue
            new_deadline = doc.retention_deadline + relativedelta(years=1)
            doc.sudo().write({'retention_deadline': new_deadline,
                              'retention_state': 'intermediate',
                              'retention_note': _("Prolongée jusqu'au %s par %s")
                              % (new_deadline, self.env.user.name)})
            doc._audit(doc, _("Conservation prolongée"), 'warn',
                       str(new_deadline))
        return True

    def action_view_legal_holds(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window',
                'name': _("Gels juridiques — %s") % self.reference,
                'res_model': 'aite.ecm.legal.hold', 'view_mode': 'list,form',
                'domain': [('id', 'in', self.legal_hold_ids.ids)]}

    # ================================================================== #
    # Protections
    # ================================================================== #
    @api.model
    def _records_free_fields(self):
        """Champs qu'un gel juridique laisse écrire.

        Le gel interdit de **modifier le document** ; il n'interdit pas de le
        gérer : recalculer sa politique de conservation, le ranger en boîte,
        échanger dans le chatter, ou constater son intégrité. Les modules qui
        ajoutent des champs de cette nature (scellement, miroirs) complètent
        cette liste plutôt que d'utiliser ``records_bypass``.
        """
        # Un module chargé avant celui-ci peut aussi compléter la liste.
        inherited = getattr(super(), '_records_free_fields', None)
        return (inherited() if inherited else set()) | {
            'legal_hold_ids', 'retention_rule_id', 'retention_start',
            'retention_deadline', 'retention_state', 'final_fate',
            'retention_note', 'legal_hold_active', 'box_id',
            'paper_original', 'personal_data', 'message_ids',
            'activity_ids', 'message_follower_ids'}

    def _held_now(self):
        """Documents réellement sous gel, marqueur stocké revérifié.

        ``legal_hold_active`` est stocké : il peut rester à vrai après une
        restauration, un import ou la suppression directe d'un gel. Un
        document bloqué par un marqueur périmé — sans aucun gel en face —
        serait figé pour toujours : on revérifie avant de refuser.
        """
        flagged = self.filtered('legal_hold_active')
        if not flagged:
            return flagged
        holds = flagged.sudo()._legal_holds()
        stale = flagged.filtered(lambda d: not holds.get(d.id))
        if stale:
            stale._legal_hold_recompute()
            _logger.info("[records] marqueur de gel périmé corrigé sur %s",
                         ", ".join(stale.mapped('reference')))
        return flagged - stale

    def _has_content(self):
        """Un fichier non vide a déjà été déposé. L'Explorateur Windows crée
        un fichier vide, puis y dépose le contenu : ce premier dépôt n'est pas
        une modification."""
        self.ensure_one()
        return any(version.attachment_id.file_size
                   for version in self.sudo().version_ids)

    def _frozen_by_hold(self):
        frozen = super()._frozen_by_hold()
        if self._records_flag('records_bypass'):      # copie de préservation
            return frozen
        return frozen | self._held_now().filtered(lambda d: d._has_content())

    @api.model
    def _system_fields(self):
        # Un document entre dans un gel, ou en sort, depuis la fiche du gel.
        return super()._system_fields() | {
            'legal_hold_ids', 'legal_hold_active', 'retention_rule_id', 'retention_start',
            'retention_deadline', 'retention_state', 'final_fate',
            'retention_note'}

    def _records_flag(self, name):
        """Drapeau technique du contexte, honoré pour le seul code serveur :
        un utilisateur peut mettre ce qu'il veut dans le contexte, que
        ``sudo`` conserve ; il ne peut pas fournir ``SYSTEM_CALL``."""
        return self.env.su and self.env.context.get(name) is SYSTEM_CALL

    @api.model
    def _may_force_rule(self):
        return self.env.su or self._records_manager()

    def write(self, vals):
        # Cette règle décide du sort final : la réserver dans l'écran ne
        # suffit pas.
        if 'retention_rule_forced_id' in vals \
                and not self._may_force_rule() and any(
                    doc.retention_rule_forced_id.id !=
                    (vals['retention_rule_forced_id'] or False)
                    for doc in self):
            raise AccessError(_(
                "Imposer une règle de conservation est réservé aux "
                "archivistes et managers."))
        if not self._records_flag('records_bypass'):
            protected = set(vals) - self._records_free_fields()
            if vals.get('active') and protected == {
                    'active', 'trashed_date', 'trashed_uid'} \
                    and not (vals['trashed_date'] or vals['trashed_uid']):
                # Sortir de la corbeille ne modifie pas le document.
                protected = set()
            if protected:
                held = self._held_now()
                if held and protected <= HANDLING_FIELDS:
                    # Libérer une réservation ou vider le champ de dépôt ne
                    # touche pas au document ; réserver est refusé, sauf pour
                    # un premier dépôt.
                    held = held.filtered(lambda d: d._has_content()) \
                        if any(vals[name] for name in protected) \
                        else held.browse()
                if held:
                    raise UserError(_(
                        "Gel juridique actif (%s) : le document « %s » ne peut "
                        "pas être modifié.",
                        held[0].legal_hold_names, held[0].name))
        return super().write(vals)

    def _check_hold_on_versions(self):
        frozen = self._frozen_by_hold()
        if frozen:
            raise UserError(_(
                "Gel juridique actif : les versions du document « %s » ne "
                "changent pas.", frozen[0].name))

    def action_trash(self):
        held = self._held_now()
        if held:
            raise UserError(_(
                "Gel juridique actif (%s) : impossible de mettre « %s » à la "
                "corbeille.", held[0].legal_hold_names, held[0].name))
        return super().action_trash()

    def unlink(self):
        held = self._held_now()
        if held:
            raise UserError(_(
                "Gel juridique actif : suppression impossible (%s).",
                ", ".join(held.mapped('reference'))))
        if not self._records_flag('disposition'):
            kept = self.filtered(
                lambda d: d.retention_state in ('current', 'intermediate',
                                                'permanent'))
            if kept and not self._records_flag('force_unlink'):
                raise UserError(_(
                    "Ces documents sont sous politique de conservation : "
                    "passez par un bordereau d'élimination (%s).",
                    ", ".join(kept[:5].mapped('reference'))))
        # Un bordereau garde la trace du document : elle reste réservée, et
        # dans sa société.
        lines = self.env['aite.ecm.disposition.line'].sudo().search(
            [('document_id', 'in', self.ids)])
        for doc, cited in lines.grouped('document_id').items():
            cited.write({'restricted': doc._is_restricted(),
                         'company_id': doc.company_id.id})
        return super().unlink()

    @api.model
    def _cron_purge_trash(self):
        """La purge automatique de la corbeille épargne les documents gelés
        ou encore sous conservation."""
        protected = self.with_context(active_test=False).sudo().search([
            ('active', '=', False), '|',
            ('legal_hold_active', '=', True),
            ('retention_state', 'in', ('current', 'intermediate', 'permanent'))])
        if protected:
            return super(AiteEcmDocument, self.with_context(
                purge_skip_ids=protected.ids))._cron_purge_trash()
        return super()._cron_purge_trash()

    # ================================================================== #
    # Recalcul au fil de l'eau
    # ================================================================== #
    @api.model_create_multi
    def create(self, vals_list):
        docs = super().create(vals_list)
        # Contrôlé après coup : la valeur peut venir du contexte.
        if not self._may_force_rule() and docs.retention_rule_forced_id:
            raise AccessError(_(
                "Imposer une règle de conservation est réservé aux "
                "archivistes et managers."))
        docs._retention_compute()
        return docs

    def _explorer_record(self):
        rec = super()._explorer_record()
        rec.update({
            'retention_state': self.retention_state,
            'retention_deadline': fields.Date.to_string(self.retention_deadline)
            if self.retention_deadline else False,
            'legal_hold': self.legal_hold_active,
        })
        return rec


class AiteEcmDocumentVersion(models.Model):
    """Dernier rempart : le gel vaut aussi pour les versions créées ou
    retirées sans passer par le document (miroir d'une pièce de courrier)."""

    _inherit = 'aite.ecm.document.version'

    @api.model_create_multi
    def create(self, vals_list):
        documents = self.env['aite.ecm.document'].browse(
            {vals['document_id'] for vals in vals_list
             if vals.get('document_id')})
        documents._check_hold_on_versions()
        return super().create(vals_list)

    def unlink(self):
        self.document_id._check_hold_on_versions()
        return super().unlink()


class AiteEcmFolder(models.Model):
    """Un gel posé sur un dossier de classement couvre toute sa branche : on
    n'en fait pas sortir de documents en déplaçant ou en supprimant un
    dossier."""

    _inherit = 'aite.ecm.folder'

    def _branch_documents(self):
        return self.env['aite.ecm.document'].sudo().with_context(
            active_test=False).search([('folder_id', 'child_of', self.ids)])

    def write(self, vals):
        if 'parent_id' not in vals:
            return super().write(vals)
        documents = self._branch_documents()
        before = documents._legal_holds()
        res = super().write(vals)
        after = documents._legal_holds()
        for doc in documents:
            lost = before[doc.id] - after[doc.id]
            if lost:
                raise UserError(_(
                    "Gel juridique actif (%s) : ce dossier contient des "
                    "documents gelés, il ne peut pas quitter sa branche.",
                    ", ".join(lost.mapped('name'))))
        documents.filtered(
            lambda d: before[d.id] != after[d.id])._retention_recompute_ids()
        return res

    def unlink(self):
        holds = self.env['aite.ecm.legal.hold'].sudo().with_context(
            active_test=False).search([
                ('state', '=', 'active'), ('folder_ids', 'child_of', self.ids)])
        if holds or self._branch_documents()._held_now():
            raise UserError(_(
                "Gel juridique actif : ce dossier ne peut pas être supprimé."))
        return super().unlink()


class AiteEcmDocumentLink(models.Model):
    """Les relations qui partent d'un document gelé ne changent pas."""

    _inherit = 'aite.ecm.document.link'

    def _check_link_hold(self):
        held = self.document_id._held_now()
        if held:
            raise UserError(_(
                "Gel juridique actif : les relations du document « %s » ne "
                "changent pas.", held[0].name))

    @api.model_create_multi
    def create(self, vals_list):
        links = super().create(vals_list)
        links._check_link_hold()
        return links

    def write(self, vals):
        self._check_link_hold()
        res = super().write(vals)
        self._check_link_hold()
        return res

    def unlink(self):
        self._check_link_hold()
        return super().unlink()
