# -*- coding: utf-8 -*-
"""Un fichier qui doit porter un filigrane le porte, ou n'est pas remis."""
import base64
import io
import signal
import zipfile
from contextlib import contextmanager
from unittest.mock import patch

from PyPDF2 import PdfReader, PdfWriter
from PyPDF2.generic import DecodedStreamObject, NameObject, RectangleObject
from reportlab.pdfgen import canvas

from odoo.tests import HttpCase, tagged

from .test_01_share import DOCX, _pdf

MODULE = 'odoo.addons.aite_ecm_share.models.aite_ecm_share'
A4 = (0, 0, 595, 842)


def _rebuild(source, change=None, password=None):
    """Recompose un PDF en appliquant ``change`` à chaque page."""
    writer = PdfWriter()
    for page in PdfReader(io.BytesIO(base64.b64decode(source))).pages:
        if change:
            change(page)
        writer.add_page(page)
    if password:
        writer.encrypt(**password)
    out = io.BytesIO()
    writer.write(out)
    return base64.b64encode(out.getvalue())


def _box(media, crop=None):
    def change(page):
        page.mediabox = RectangleObject(media)
        page.cropbox = RectangleObject(crop or media)
    return _rebuild(_pdf("Fond"), change)


def _raw_page(content, **keys):
    """PDF d'une page dont le contenu brut est imposé."""
    def change(page):
        stream = DecodedStreamObject()
        stream._data = content
        for key, value in keys.items():
            stream[NameObject('/' + key)] = NameObject(value)
        page[NameObject('/Contents')] = stream
    return _rebuild(_pdf("Fond"), change)


@contextmanager
def _time_limit(seconds):
    def stop(*_args):
        raise AssertionError("traitement sans fin")
    previous = signal.signal(signal.SIGALRM, stop)
    # Répété : une bibliothèque peut avaler la première interruption.
    signal.setitimer(signal.ITIMER_REAL, seconds, 1)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


@tagged('post_install', '-at_install', 'aite_ecm_share')
class TestEcmShareWatermark(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.manager = cls.env['res.users'].with_context(
            no_reset_password=True).create({
                'name': "Manager filigrane", 'login': "filigrane_manager",
                'email': "filigrane_manager@aite.test",
                'groups_id': [(6, 0, [cls.env.ref(
                    'aite_courrier_base.group_manager').id])]})
        cls.internal = cls.env.ref('aite_courrier_base.confidentiality_internal')
        cls.conf = cls.env.ref('aite_courrier_base.confidentiality_confidential')

    def _link(self, content, name="fichier.pdf", conf=False, **vals):
        doc = self.env['aite.ecm.document'].with_user(self.manager).create({
            'name': "Document", 'confidentiality_id':
                (self.conf if conf else self.internal).id})
        doc.add_version(name, content)
        return self.env['aite.ecm.share'].with_user(self.manager).create(
            dict({'document_id': doc.id, 'name': "Lien"}, **vals))

    def _call(self, share, method='GET'):
        self.env.flush_all()
        response = self.opener.request(
            method, '%s/ecm/share/%s/file' % (self.base_url(), share.token),
            timeout=30)
        share.invalidate_recordset()
        return response

    def _assert_refused(self, share, original):
        response = self._call(share)
        self.assertEqual(response.status_code, 403)
        self.assertNotIn(base64.b64decode(original), response.content)
        self.assertEqual(share.download_count, 0)
        self.assertFalse(share.last_access)
        last = self.env['aite.courrier.audit.log'].sudo().search([
            ('model_name', '=', 'aite.ecm.document'),
            ('res_id', '=', share.document_id.id)], order='id desc', limit=1)
        self.assertEqual(last.action_type, 'err')

    def _assert_marked(self, share, stamp=True):
        response = self._call(share)
        self.assertEqual(response.status_code, 200)
        texts = [page.extract_text()
                 for page in PdfReader(io.BytesIO(response.content)).pages]
        for text in texts:
            self.assertIn(share.token[:8], text)
        self.assertEqual(share.download_count, 1)
        return texts

    # ------------------------------- refus ----------------------------- #
    def test_01_protected_pdf(self):
        locked = _rebuild(_pdf(), password={
            'user_password': 'secret', 'owner_password': 'autre'})
        self._assert_refused(self._link(locked, conf=True), locked)

    def test_02_damaged_pdf(self):
        for content in (b"%PDF-1.4\nabime", b"pas un pdf", b""):
            content = base64.b64encode(content)
            share = self._link(content, "FICHIER.PDF")
            self.assertEqual(self._call(share).status_code, 403)
            self.assertEqual(share.download_count, 0)

    def test_03_library_failure(self):
        content = _pdf()
        share = self._link(content, conf=True)
        with patch(MODULE + '.PdfWriter', side_effect=ImportError("panne")):
            self._assert_refused(share, content)

    def test_04_confidential_office_file(self):
        self._assert_refused(self._link(DOCX, "note.docx", conf=True), DOCX)

    def test_05_document_without_file(self):
        doc = self.env['aite.ecm.document'].with_user(self.manager).create({
            'name': "Vide", 'confidentiality_id': self.internal.id})
        share = self.env['aite.ecm.share'].with_user(self.manager).create(
            {'document_id': doc.id, 'name': "Lien"})
        self.assertEqual(self._call(share).status_code, 403)

    def test_05b_archive_is_not_a_pdf(self):
        """Un PDF rangé tel quel dans une archive n'en fait pas un PDF."""
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_STORED) as archive:
            archive.writestr("contrat.pdf", base64.b64decode(_pdf()))
            archive.writestr("annexe.txt", "annexe")
        content = base64.b64encode(buf.getvalue())
        response = self._call(self._link(content, "dossier.zip"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, buf.getvalue())
        self._assert_refused(
            self._link(content, "dossier.zip", conf=True), content)

    def test_05c_refusal_is_logged_whatever_the_reason(self):
        content = _raw_page(b'q Q', Filter='/Fo\x00o')
        self._assert_refused(self._link(content, conf=True), content)

    # ----------------------- obligation, au moment de servir ------------ #
    def test_06_unticked_box_on_confidential(self):
        share = self._link(_pdf(), conf=True)
        share.write({'watermark': False})
        self.assertTrue(share.watermark)
        self.env.cr.execute(
            "UPDATE aite_ecm_share SET watermark = false WHERE id = %s",
            (share.id,))
        share.invalidate_recordset()
        self._assert_marked(share)

    def test_07_document_reclassified(self):
        share = self._link(_pdf(), watermark=False)
        share.document_id.write({'confidentiality_id': self.conf.id})
        self._assert_marked(share)

    def test_08_pdf_under_another_extension(self):
        self._assert_marked(self._link(_pdf(), "note.docx", conf=True))

    # ------------------------------ comptage --------------------------- #
    def test_09_only_delivered_files_count(self):
        share = self._link(DOCX, "note.docx", view_only=True, watermark=False)
        self.assertEqual(self._call(share).status_code, 403)
        self.assertEqual(share.download_count, 0)
        share = self._link(_pdf(), max_downloads=1)
        self.assertEqual(self._call(share, 'HEAD').status_code, 200)
        self.assertEqual(share.download_count, 0)
        self.assertEqual(self._call(share).status_code, 200)
        self.assertEqual(self._call(share).status_code, 404)

    # ------------------------------ géométrie -------------------------- #
    def _drawn_at(self, share):
        """Centre du filigrane, en coordonnées de la page."""
        found = []
        response = self._call(share)
        page = PdfReader(io.BytesIO(response.content)).pages[0]

        def visit(text, cm, tm, _font, _size):
            if share.token[:8] in (text or ''):
                x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
                y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
                found.append((x, y))
        page.extract_text(visitor_text=visit)
        self.assertTrue(found, "filigrane absent")
        return found

    def test_10_watermark_lands_in_the_visible_area(self):
        cases = {
            'A4': (A4, None, A4),
            'zone réduite': (A4, (300, 500, 595, 842), (300, 500, 595, 842)),
            'origine décalée': ((1000, 1000, 1595, 1842), None,
                                (1000, 1000, 1595, 1842)),
            'zone débordante': (A4, (-500, -500, 3000, 3000), A4),
            'boîte inversée': ((595, 842, 0, 0), None, A4),
            'petite page': ((0, 0, 150, 80), None, (0, 0, 150, 80)),
        }
        for label, (media, crop, visible) in cases.items():
            for text in ("Diffusion contrôlée — AITE ECM", "Très long " * 40):
                with self.subTest(cas=label, long=len(text) > 100):
                    share = self._link(_box(media, crop), watermark_text=text)
                    for x, y in self._drawn_at(share):
                        self.assertTrue(
                            visible[0] <= x <= visible[2]
                            and visible[1] <= y <= visible[3],
                            "filigrane hors page : %s, %s" % (x, y))

    def test_11_page_content_cannot_disturb_the_watermark(self):
        # Contenu mal fermé, qui réduit ensuite la zone de dessin.
        share = self._link(_raw_page(b'q Q Q 0 0 5 5 re W n'), conf=True)
        self._assert_marked(share)
        served = PdfReader(io.BytesIO(share._served_content()[1])).pages[0]
        self.assertNotIn(b're W n', served['/Contents'].get_data())
        self.assertIn(b'q q q', served['/Contents'].get_data())
        # Commentaire final sans saut de ligne : la bibliothèque bouclait.
        share = self._link(_raw_page(b'q Q\n% fin'), conf=True)
        with _time_limit(10):
            raw = share._served_content()[1]
            text = PdfReader(io.BytesIO(raw)).pages[0].extract_text()
        self.assertIn(share.token[:8], text)

    # ----------------------------- non-régression ---------------------- #
    def test_20_rotated_and_multiple_pages(self):
        buf = io.BytesIO()
        pdf = canvas.Canvas(buf)
        for label in ("Premiere", "Seconde"):
            pdf.drawString(60, 700, label)
            pdf.showPage()
        pdf.save()

        def turn(page):
            page.rotate(90)
        content = _rebuild(base64.b64encode(buf.getvalue()), turn)
        texts = self._assert_marked(self._link(content))
        self.assertEqual(len(texts), 2)
        self.assertIn("Premiere", texts[0])
        self.assertIn("Seconde", texts[1])

    def test_20b_lzw_content(self):
        """Compression ancienne, encore courante dans les numérisations."""
        bits = ''.join(format(code, '09b') for code in (256, *b'q Q', 257))
        bits += '0' * (-len(bits) % 8)
        packed = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits), 8))
        self._assert_marked(
            self._link(_raw_page(packed, Filter='/LZWDecode')))

    def test_21_owner_password_only(self):
        content = _rebuild(_pdf(), password={
            'user_password': '', 'owner_password': 'autre'})
        self._assert_marked(self._link(content))

    def test_22_without_watermark_the_file_is_untouched(self):
        locked = _rebuild(_pdf(), password={
            'user_password': 'secret', 'owner_password': 'autre'})
        for content, name, vals in (
                (_pdf(), "a.pdf", {'watermark': False}),
                (locked, "b.pdf", {'watermark': False}),
                (DOCX, "c.docx", {})):
            share = self._link(content, name, **vals)
            response = self._call(share)
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.content, base64.b64decode(content))
            self.assertEqual(share.download_count, 1)
