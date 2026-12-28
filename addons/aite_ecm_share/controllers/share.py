# -*- coding: utf-8 -*-
from odoo import http
from odoo.exceptions import UserError
from odoo.http import request


class EcmShareController(http.Controller):
    """Accès public par jeton : page d'accueil du lien puis fichier."""

    def _share(self, token):
        share = request.env['aite.ecm.share'].sudo().search(
            [('token', '=', token)], limit=1)
        return share if share and share._check_valid() else None

    @http.route(['/ecm/share/<string:token>'], type='http', auth='public',
                website=False, sitemap=False)
    def share_landing(self, token, **kw):
        share = self._share(token)
        if not share:
            return request.render('aite_ecm_share.share_invalid', {},
                                  status=404)
        return request.render('aite_ecm_share.share_landing', {
            'share': share,
            'document': share.document_id,
            'version': share._served_version(),
        })

    @http.route(['/ecm/share/<string:token>/file'], type='http',
                auth='public', website=False, sitemap=False)
    def share_file(self, token, **kw):
        share = self._share(token)
        if not share:
            return request.render('aite_ecm_share.share_invalid', {},
                                  status=404)
        try:
            filename, raw, mimetype = share._served_content()
        except UserError as exc:
            # Le motif va au journal, pas au destinataire.
            share._register_refusal(exc.args[0] if exc.args else '')
            return request.render('aite_ecm_share.share_invalid', {
                'reason': "Ce document ne peut pas être remis par ce lien. "
                          "Contactez la personne qui vous l'a envoyé."},
                status=403)
        if share.view_only and mimetype != 'application/pdf':
            return request.render('aite_ecm_share.share_invalid', {
                'reason': "Ce document n'est consultable qu'en PDF."},
                status=403)
        # Seul un fichier réellement remis est compté : ni un refus, ni une
        # requête HEAD (aperçu de lien, antivirus de messagerie).
        if request.httprequest.method != 'HEAD':
            share._register_access()
        headers = [
            ('Content-Type', mimetype),
            ('Content-Length', str(len(raw))),
            ('Content-Disposition', 'inline' if share.view_only
             else http.content_disposition(filename)),
            ('X-Content-Type-Options', 'nosniff'),
            ('Cache-Control', 'no-store'),
        ]
        return request.make_response(raw, headers=headers)
