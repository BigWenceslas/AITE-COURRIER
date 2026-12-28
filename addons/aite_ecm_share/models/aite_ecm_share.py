# -*- coding: utf-8 -*-
import io
import logging
import math
import secrets
from datetime import timedelta

from reportlab.pdfbase.pdfmetrics import stringWidth

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError
# La bibliothèque PDF qu'Odoo a choisie : une autre version installée à côté
# sur le serveur ne change rien.
from odoo.tools import pdf as odoo_pdf
from odoo.tools.pdf import PdfReader, PdfWriter

_logger = logging.getLogger(__name__)

class AiteEcmShare(models.Model):
    """Lien de partage externe d'un document ECM."""

    _name = 'aite.ecm.share'
    _inherit = 'aite.system.fields.mixin'
    _description = "Partage externe ECM"
    _order = 'id desc'

    document_id = fields.Many2one(
        comodel_name='aite.ecm.document', string="Document", required=True,
        ondelete='cascade', index=True)
    name = fields.Char(string="Libellé", required=True,
                       default=lambda self: _("Partage"))
    token = fields.Char(
        string="Jeton", required=True, index=True, copy=False, readonly=True,
        default=lambda self: secrets.token_urlsafe(24))
    active = fields.Boolean(string="Actif", default=True)
    expiry_date = fields.Datetime(string="Expire le")
    max_downloads = fields.Integer(
        string="Téléchargements max.", default=0,
        help="0 = illimité.")
    download_count = fields.Integer(string="Accès", readonly=True,
                                    copy=False)
    last_access = fields.Datetime(string="Dernier accès", readonly=True,
                                  copy=False)
    view_only = fields.Boolean(
        string="Consultation seule",
        help="Le PDF s'affiche dans le navigateur sans téléchargement.")
    watermark = fields.Boolean(
        string="Filigrane", default=True,
        help="Incruste une mention (date, jeton) dans le PDF servi. Toujours "
             "actif pour un document Confidentiel ou Secret. Si le filigrane "
             "ne peut pas être posé, le fichier n'est pas remis.")
    watermark_text = fields.Char(
        string="Texte du filigrane",
        default=lambda self: _("Diffusion contrôlée — AITE ECM"))
    recipient = fields.Char(string="Destinataire (info)")
    url = fields.Char(string="Lien", compute='_compute_url')
    is_valid = fields.Boolean(string="Valide", compute='_compute_is_valid')
    can_manage = fields.Boolean(compute='_compute_can_manage')

    @api.model
    def _system_fields(self):
        return super()._system_fields() | {
            'token', 'download_count', 'last_access'}

    @api.depends('token')
    def _compute_url(self):
        base = self.env['ir.config_parameter'].sudo().get_param(
            'web.base.url', '')
        for share in self:
            share.url = "%s/ecm/share/%s" % (base, share.token)

    @api.depends('active', 'expiry_date', 'max_downloads', 'download_count')
    def _compute_is_valid(self):
        now = fields.Datetime.now()
        for share in self:
            share.is_valid = share._check_valid(now)

    def _is_share_manager(self):
        return self.env.su or self.env.user.has_group(
            'aite_courrier_base.group_manager') or self.env.user.has_group(
            'aite_courrier_base.group_admin')

    @api.depends_context('uid')
    @api.depends('document_id.owner_id')
    def _compute_can_manage(self):
        manager = self._is_share_manager()
        for share in self:
            rec = share.sudo()
            share.can_manage = manager or self.env.user in (
                rec.create_uid | rec.document_id.owner_id)

    def _check_valid(self, now=None):
        self.ensure_one()
        now = now or fields.Datetime.now()
        if not self.active or not self.document_id.sudo().active:
            return False
        if self.expiry_date and self.expiry_date < now:
            return False
        if self.max_downloads and self.download_count >= self.max_downloads:
            return False
        return True

    @api.model_create_multi
    def create(self, vals_list):
        shares = super().create(vals_list)
        shares._enforce_watermark()
        for share in shares:
            self.env['aite.courrier.audit.log']._log(
                self.env, _("Création d'un lien de partage"), 'info',
                'aite.ecm.document', share.document_id.id,
                share.document_id.reference,
                _("Lien %s — expire %s") % (
                    share.token[:8], share.expiry_date or _("jamais")), 'ui')
        return shares

    def write(self, vals):
        if not self.env.su:
            if 'document_id' in vals and any(
                    share.sudo().document_id.id != vals['document_id']
                    for share in self):
                raise AccessError(_(
                    "Un lien reste attaché à son document : créez un autre "
                    "lien pour un autre document."))
            if vals.get('active') and not self._is_share_manager() \
                    and not all(self.sudo().mapped('active')):
                raise AccessError(_(
                    "Seul un manager peut réactiver un lien désactivé. Créez "
                    "un nouveau lien."))
        toggled = self.filtered(
            lambda share: share.active != bool(vals['active'])) \
            if 'active' in vals else self.browse()
        res = super().write(vals)
        for share in toggled.sudo():
            self.env['aite.courrier.audit.log']._log(
                self.env, _("Lien de partage réactivé") if share.active
                else _("Lien de partage désactivé"), 'info',
                'aite.ecm.document', share.document_id.id,
                share.document_id.reference, share.name)
        if 'watermark' in vals and not vals['watermark']:
            self._enforce_watermark()
        return res

    def _enforce_watermark(self):
        """La case dit vrai : sur un document confidentiel, elle est cochée."""
        self.filtered(lambda share: not share.watermark
                      and share._watermark_required()).write(
                          {'watermark': True})

    def action_deactivate(self):
        """Fermer un lien est un geste de protection : son créateur et le
        propriétaire du document le gardent même sans accès au document. Un
        manager agit avec ses propres droits, société comprise."""
        for share in self:
            if not share.can_manage:
                raise AccessError(_(
                    "Seuls le créateur du lien, le propriétaire du document et "
                    "un manager peuvent désactiver ce lien."))
            rec = share.sudo()
            mine = self.env.user in (
                rec.create_uid | rec.document_id.owner_id)
            (rec if mine else share).write({'active': False})
        return True

    # ------------------------------------------------------------------ #
    # Service du fichier (appelé par le contrôleur public)
    # ------------------------------------------------------------------ #
    def _register_access(self):
        self.ensure_one()
        self.sudo().write({'download_count': self.download_count + 1,
                           'last_access': fields.Datetime.now()})
        self.env['aite.courrier.audit.log']._log(
            self.env, _("Accès par lien de partage"), 'info',
            'aite.ecm.document', self.document_id.id,
            self.document_id.reference,
            _("Lien %s — accès n°%d") % (self.token[:8],
                                          self.download_count), 'system')

    def _served_version(self):
        """La dernière version du document, et de lui seul : un pointeur
        incohérent en base ne doit jamais faire servir un autre fichier."""
        self.ensure_one()
        document = self.document_id.sudo()
        version = document.latest_version_id
        return version if version.document_id == document \
            else version.browse()

    def _watermark_required(self):
        """Décidé au moment de servir : un document reclassé, ou un lien dont
        la case a été décochée, n'échappe pas au filigrane."""
        self.ensure_one()
        return self.watermark or self.document_id.sudo() \
            .confidentiality_code in ('CONF', 'SEC')

    def _served_content(self):
        """(nom de fichier, octets, mimetype) de la dernière version.

        Un fichier qui doit porter un filigrane le porte, ou n'est pas remis :
        lève ``UserError`` dans ce cas. Seule exception, un fichier qui n'est
        pas un PDF ne peut pas en porter : il est remis tel quel si le document
        n'est pas confidentiel, refusé sinon.
        """
        self.ensure_one()
        version = self._served_version()
        if not version:
            raise UserError(_("Ce document n'a pas encore de fichier."))
        raw = version.attachment_id.sudo().raw or b''
        mimetype = version.mime_type or 'application/octet-stream'
        if self._watermark_required():
            # L'extension peut être fausse : on regarde aussi l'en-tête, en
            # tête de fichier seulement. Une archive qui contient un PDF n'est
            # pas un PDF.
            is_pdf = version.file_extension == 'pdf' \
                or mimetype == 'application/pdf' \
                or raw[:64].lstrip(b'\xef\xbb\xbf\x00 \t\r\n').startswith(
                    b'%PDF-')
            if is_pdf:
                raw = self._watermark_pdf(raw, self.watermark_text or '',
                                          "%s · %s" % (
                    fields.Date.context_today(self).strftime('%d/%m/%Y'),
                    self.token[:8]))
            elif self.document_id.sudo().confidentiality_code in (
                    'CONF', 'SEC'):
                raise UserError(_(
                    "Un document confidentiel ne se partage qu'en PDF : un "
                    "autre format ne peut pas porter de filigrane."))
        return version.file_name, raw, mimetype

    @api.model
    def _watermark_pdf(self, raw, text, stamp):
        """PDF portant ``text`` puis ``stamp`` (date et jeton) en diagonale sur
        chaque page. Ne renvoie jamais l'original : lève ``UserError`` si le
        filigrane ne peut pas être posé."""
        try:
            reader = PdfReader(io.BytesIO(raw), strict=False)
            if reader.is_encrypted and not reader.decrypt(''):
                raise ValueError("PDF protégé par un mot de passe")
            if not len(reader.pages):
                raise ValueError("PDF sans page")
            writer = PdfWriter()
            for page in reader.pages:
                writer.add_page(page)
                self._watermark_page(writer, writer.pages[-1], text, stamp)
            out = io.BytesIO()
            writer.write(out)
            return out.getvalue()
        except Exception as exc:  # noqa: BLE001 — refuser, jamais l'original
            _logger.warning("Filigrane impossible : %s", exc)
            raise UserError(_(
                "Le filigrane n'a pas pu être posé (%s).", exc)) from exc

    @api.model
    def _visible_box(self, page):
        """Zone affichée : (gauche, bas, droite, haut). C'est la partie de la
        CropBox comprise dans la MediaBox ; les deux peuvent être décalées,
        inversées ou incohérentes."""
        def ordered(box):
            xs = sorted((float(box.left), float(box.right)))
            ys = sorted((float(box.bottom), float(box.top)))
            return xs[0], ys[0], xs[1], ys[1]
        media, crop = ordered(page.mediabox), ordered(page.cropbox)
        left, bottom = max(media[0], crop[0]), max(media[1], crop[1])
        right, top = min(media[2], crop[2]), min(media[3], crop[3])
        if right <= left or top <= bottom:
            left, bottom, right, top = media
        if right <= left or top <= bottom:
            raise ValueError("page sans dimension")
        return left, bottom, right, top

    @api.model
    def _watermark_page(self, writer, page, text, stamp):
        """Pose le filigrane par-dessus la page.

        Le contenu d'origine devient un objet à part (Form XObject), dessiné
        d'abord : ce qu'il laisse derrière lui — découpe, échelle, contenu mal
        fermé — ne déplace ni ne masque le filigrane, et il n'est pas
        réinterprété. Les annotations de la page restent dessinées au-dessus.
        """
        generic = odoo_pdf.generic
        Name, Number = generic.NameObject, generic.FloatObject
        Dict, Array = generic.DictionaryObject, generic.ArrayObject

        def stream(data, **keys):
            obj = generic.DecodedStreamObject()
            obj._data = data
            # Compresser d'abord : PyPDF2 ne reprend pas les clés de l'objet.
            obj = obj.flate_encode()
            for key, value in keys.items():
                obj[Name('/' + key)] = value
            return writer._add_object(obj)

        box = self._visible_box(page)
        contents = page.get('/Contents')
        contents = contents.get_object() if contents is not None else None
        parts = contents if isinstance(contents, list) else [contents]
        parts = [part.get_object() for part in parts if part is not None]
        parts = [part.get_data() for part in parts if hasattr(part, 'get_data')]
        # PyPDF2 rend du texte pour un contenu LZW : un caractère par octet.
        original = b'\n'.join(
            data.encode('latin-1') if isinstance(data, str) else data
            for data in parts)
        resources = page.raw_get('/Resources') if '/Resources' in page \
            else Dict()
        form = stream(
            original + b'\n', Type=Name('/XObject'), Subtype=Name('/Form'),
            BBox=Array(Number(value) for value in box), Resources=resources)
        # Certains lecteurs (pdf.js) laissent un contenu mal fermé dépiler les
        # états de la page : on en garde une réserve autour de l'original.
        mark = stream(b'q ' * 64 + b'/AiteOriginal Do' + b' Q' * 64 + b'\n'
                      + self._watermark_stream(box, text, stamp))

        def font(name):
            return Dict({
                Name('/Type'): Name('/Font'), Name('/Subtype'): Name('/Type1'),
                Name('/BaseFont'): Name('/' + name),
                Name('/Encoding'): Name('/WinAnsiEncoding')})

        page[Name('/Contents')] = mark
        page[Name('/Resources')] = Dict({
            Name('/XObject'): Dict({Name('/AiteOriginal'): form}),
            Name('/Font'): Dict({
                Name('/Helvetica'): font('Helvetica'),
                Name('/Helvetica-Bold'): font('Helvetica-Bold')}),
            Name('/ExtGState'): Dict({Name('/AiteAlpha'): Dict({
                Name('/ca'): Number(0.18)})})})

    @api.model
    def _watermark_stream(self, box, text, stamp):
        """Instructions de dessin. La police se réduit pour que chaque ligne
        tienne dans la page : ni un texte long ni un petit format n'en chassent
        la date et le jeton, qui ont leur propre ligne."""
        left, bottom, right, top = box
        room = 0.85 * min(right - left, top - bottom)
        cos, sin = math.cos(math.radians(35)), math.sin(math.radians(35))
        ops = [b'q /AiteAlpha gs 0.45 0.2 0.4 rg',
               b'%.5f %.5f %.5f %.5f %.3f %.3f cm' % (
                   cos, sin, -sin, cos,
                   (left + right) / 2, (bottom + top) / 2)]
        offset = 0
        for line, font, size in ((text, 'Helvetica-Bold', 28),
                                 (stamp, 'Helvetica-Bold', 20),
                                 ("%s · %s" % (text, stamp), 'Helvetica', 9)):
            line = ' '.join(line.split())
            if not line.strip(' ·'):
                continue
            raw = line.encode('cp1252', 'replace')
            width = stringWidth(raw.decode('cp1252'), font, size)
            size = min(size, size * room / max(width, 1))
            width = stringWidth(raw.decode('cp1252'), font, size)
            ops.append(b'BT /%s %.4f Tf %.3f %.3f Td <%s> Tj ET' % (
                font.encode(), size, -width / 2, offset,
                raw.hex().encode()))
            offset -= size * 1.1
        ops.append(b'Q')
        return b'\n'.join(ops) + b'\n'

    def _register_refusal(self, reason):
        """Trace un accès refusé ; ne compte pas comme un téléchargement."""
        self.ensure_one()
        # Le motif peut citer le contenu du fichier : la base refuse les NUL.
        reason = str(reason).replace('\x00', '')[:500]
        self.env['aite.courrier.audit.log']._log(
            self.env, _("Accès par lien refusé"), 'err',
            'aite.ecm.document', self.document_id.id,
            self.document_id.sudo().reference,
            _("Lien %s — %s") % (self.token[:8], reason), 'system')


class AiteEcmDocument(models.Model):
    _inherit = 'aite.ecm.document'

    share_ids = fields.One2many(
        comodel_name='aite.ecm.share', inverse_name='document_id',
        string="Partages")
    share_count = fields.Integer(compute='_compute_share_count')

    @api.depends('share_ids')
    def _compute_share_count(self):
        for doc in self:
            doc.share_count = len(doc.share_ids)

    def action_create_share(self):
        self.ensure_one()
        if not self.latest_version_id:
            raise UserError(_("Ajoutez d'abord un fichier au document."))
        share = self.env['aite.ecm.share'].create({
            'document_id': self.id,
            'name': _("Partage — %s") % self.reference,
            'expiry_date': fields.Datetime.now() + timedelta(days=7),
        })
        return {'type': 'ir.actions.act_window',
                'res_model': 'aite.ecm.share', 'res_id': share.id,
                'view_mode': 'form', 'target': 'new'}

    def action_view_shares(self):
        self.ensure_one()
        return {'type': 'ir.actions.act_window',
                'name': _("Partages — %s") % self.reference,
                'res_model': 'aite.ecm.share', 'view_mode': 'list,form',
                'domain': [('document_id', '=', self.id)],
                'context': {'default_document_id': self.id}}
