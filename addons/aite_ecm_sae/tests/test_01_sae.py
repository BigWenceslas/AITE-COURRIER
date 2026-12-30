# -*- coding: utf-8 -*-
import base64
import hashlib
import importlib.util
import io
import json
import zipfile
import xml.etree.ElementTree as ET
from unittest.mock import patch

from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged
from odoo.tools import file_path

PDF1 = base64.b64encode(b"%PDF-1.4\n%preuve v1\n%%EOF\n")
PDF2 = base64.b64encode(b"%PDF-1.4\n%preuve v2\n%%EOF\n")
SEDA_NS = "fr:gouv:culture:archivesdefrance:seda:v2.1"


@tagged('post_install', '-at_install', 'aite_ecm_sae')
class TestSae(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Seal = cls.env['aite.ecm.seal']
        cls.doc = cls.env['aite.ecm.document'].create({
            'name': "Contrat probant",
            'type_id': cls.env.ref('aite_ecm_document.type_contrat').id,
            'folder_id': cls.env.ref('aite_ecm_document.folder_juridique').id,
            'confidentiality_id': cls.env.ref(
                'aite_courrier_base.confidentiality_internal').id})
        cls.doc.add_version("contrat.pdf", PDF1)

    def test_01_sealing(self):
        seals = self.doc.seal_ids.sorted('id')
        self.assertEqual(len(seals), 1)
        self.assertEqual(seals[0].event, 'version')
        self.assertEqual(seals[0].content_sha256,
                         self.doc.latest_version_id.sha256)
        self.doc.add_version("contrat_v2.pdf", PDF2)
        self.doc.action_mark_final()
        seals = self.doc.seal_ids.sorted('id')
        self.assertEqual([s.event for s in seals], ['version', 'version', 'final'])
        for previous, current in zip(seals, seals[1:]):
            self.assertEqual(current.previous_hash, previous.seal_hash)
        self.assertTrue(self.doc.last_seal_hash)

    def test_02_immutable(self):
        seal = self.doc.seal_ids[0]
        with self.assertRaises(UserError):
            seal.write({'detail': "modifié"})
        with self.assertRaises(UserError):
            seal.unlink()

    def test_03_verify_ok(self):
        self.assertFalse(self.Seal.verify_chain())
        self.assertFalse(self.Seal.verify_documents(self.doc))
        self.doc.action_verify_integrity()
        self.assertEqual(self.doc.integrity_state, 'ok')
        self.assertTrue(self.doc.integrity_date)
        self.assertIn('check', self.doc.seal_ids.mapped('event'))

    def test_03b_file_and_fingerprint_changed_together(self):
        """Le sceau fait foi, pas l'empreinte portée par la version."""
        version = self.doc.latest_version_id
        version.attachment_id.sudo().write({'datas': PDF2})
        self.env.cr.execute(
            "UPDATE aite_ecm_document_version SET sha256 = %s WHERE id = %s",
            (hashlib.sha256(base64.b64decode(PDF2)).hexdigest(), version.id))
        version.invalidate_recordset()
        self.assertTrue(self.Seal.verify_documents(self.doc))

    def test_04_tampering(self):
        # contenu modifié hors ECM
        self.doc.latest_version_id.attachment_id.sudo().write({'datas': PDF2})
        problems = self.Seal.verify_documents(self.doc)
        self.assertTrue(problems)
        self.assertIn("modifié", problems[0]['problem'])
        # charge utile d'un sceau modifiée
        seal = self.doc.seal_ids[0]
        payload = json.loads(seal.payload)
        payload['detail'] = "falsifié"
        self.env.cr.execute("UPDATE aite_ecm_seal SET payload = %s WHERE id = %s",
                            (json.dumps(payload, sort_keys=True,
                                        ensure_ascii=False), seal.id))
        seal.invalidate_recordset()
        chain = self.Seal.verify_chain()
        self.assertTrue(any("altéré" in p['problem'] for p in chain))

    def test_05_timestamp(self):
        seal = self.doc.seal_ids[0]
        self.assertEqual(seal.timestamp_source, 'internal')
        expected = self.Seal._timestamp_token(seal.seal_hash, seal.timestamp)
        self.assertEqual(seal.timestamp_token, expected)
        self.env.cr.execute(
            "UPDATE aite_ecm_seal SET timestamp_token = %s WHERE id = %s",
            ('0' * 64, seal.id))
        seal.invalidate_recordset()
        self.assertTrue(any("horodatage" in p['problem']
                            for p in self.Seal.verify_chain()))

    def test_06_seda_export(self):
        wizard = self.env['aite.ecm.seda.export'].create({
            'name': "Transfert test", 'scope': 'selection',
            'document_ids': [(6, 0, self.doc.ids)],
            'transferring_agency': "AITE Consulting",
            'archival_agency': "Archives"})
        wizard.action_export()
        self.assertTrue(wizard.file_data)
        raw = base64.b64decode(wizard.file_data)
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            names = archive.namelist()
            self.assertIn('manifest.xml', names)
            self.assertIn('journal_de_preuve.json', names)
            self.assertIn('LISEZMOI.txt', names)
            manifest = ET.fromstring(archive.read('manifest.xml'))
            digests = manifest.findall('.//{%s}MessageDigest' % SEDA_NS)
            self.assertEqual(len(digests), 1)
            content = [n for n in names if n.startswith('content/')]
            self.assertEqual(len(content), 1)
            self.assertEqual(hashlib.sha256(archive.read(content[0])).hexdigest(),
                             digests[0].text)
            seals = json.loads(archive.read('journal_de_preuve.json'))
            self.assertTrue(seals and seals[0]['seal_hash'])
        self.assertIn('export', self.doc.seal_ids.mapped('event'))

    def test_07_verify_under_legal_hold(self):
        """Un gel juridique interdit de modifier le document, pas de
        **constater** son intégrité : la vérification doit rester possible,
        sinon l'audit demandé par le gel est impossible."""
        if 'aite.ecm.legal.hold' not in self.env:
            self.skipTest("aite_ecm_records non installé")
        self.doc.action_mark_final()
        hold = self.env['aite.ecm.legal.hold'].create({
            'name': "Litige probatoire",
            'reason': "Pièce réclamée par le tribunal.",
            'document_ids': [(6, 0, self.doc.ids)]})
        hold.action_activate()
        self.doc.invalidate_recordset()
        self.assertTrue(self.doc.legal_hold_active)
        self.doc.action_verify_integrity()
        self.assertEqual(self.doc.integrity_state, 'ok')
        self.assertTrue(self.doc.integrity_date)
        self.assertIn('check', self.doc.seal_ids.mapped('event'))
        # Le contenu, lui, reste bien verrouillé.
        with self.assertRaises(UserError):
            self.doc.write({'name': "Renommé pendant le gel"})

    def test_90_pdfa_needs_write_access(self):
        """La copie PDF/A est une version : pas pour un compte en lecture."""
        def user(role):
            login = 'sae_%s' % role
            return self.env['res.users'].with_context(
                no_reset_password=True).create({
                    'name': login, 'login': login,
                    'email': '%s@aite.test' % login,
                    'groups_id': [(6, 0, [self.env.ref(
                        'aite_courrier_base.group_%s' % role).id])]})
        self.doc.write({'folder_id': False})
        self.env.flush_all()
        self.env.invalidate_all()
        with patch.object(type(self.doc), '_pdfa_convert',
                          lambda *a, **k: base64.b64decode(PDF2)):
            with self.assertRaises(AccessError), self.cr.savepoint():
                self.doc.with_user(user('audit')).action_create_pdfa()
            self.doc.with_user(user('archive')).action_create_pdfa()
        self.assertEqual(self.doc.version_count, 2)

    def test_20_export_keeps_to_what_one_can_read(self):
        """Le paquet contient les fichiers : il suit les droits."""
        users = {g: self.env['res.users'].with_context(
            no_reset_password=True).create({
                'name': g, 'login': "seda_" + g, 'email': "seda_%s@aite.test" % g,
                'groups_id': [(6, 0, [self.env.ref(
                    'aite_courrier_base.group_' + g).id])]})
            for g in ('archive', 'manager')}
        parent = self.env['aite.ecm.folder'].create({'name': "Versement"})
        closed = self.env['aite.ecm.folder'].create({
            'name': "Réservé", 'parent_id': parent.id, 'read_group_ids': [
                (6, 0, [self.env.ref('aite_courrier_base.group_manager').id])]})
        for name, folder in (("Commun", parent), ("Fermé", closed)):
            self.env['aite.ecm.document'].create({
                'name': name, 'folder_id': folder.id}).add_version(
                    "%s.pdf" % name, PDF1)
        self.env.flush_all()
        for group, names, skipped in (('archive', {"Commun"}, 1),
                                      ('manager', {"Commun", "Fermé"}, 0)):
            wizard = self.env['aite.ecm.seda.export'].with_user(
                users[group]).create({'name': "T", 'scope': 'folder',
                                      'folder_id': parent.id})
            self.assertEqual(set(wizard._documents().mapped('name')), names)
            self.assertEqual(wizard.skipped_count, skipped)
            wizard.action_export()
            with zipfile.ZipFile(io.BytesIO(
                    base64.b64decode(wizard.file_data))) as archive:
                content = [n for n in archive.namelist()
                           if n.startswith('content/')]
                self.assertEqual(len(content), len(names))
        wizard = self.env['aite.ecm.seda.export'].with_user(
            users['archive']).create({'name': "T", 'scope': 'folder',
                                      'folder_id': closed.id})
        with self.assertRaises(UserError):
            wizard.action_export()


@tagged('post_install', '-at_install', 'aite_ecm_sae')
class TestSealAccess(TransactionCase):
    """Le journal de preuve suit les droits des documents (S-09)."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        base = 'aite_courrier_base.'
        cls.users = {g: cls.env['res.users'].with_context(
            no_reset_password=True).create({
                'name': g, 'login': "seal_" + g, 'email': "seal_%s@aite.test" % g,
                'groups_id': [(6, 0, [cls.env.ref(base + 'group_' + g).id])]})
            for g in ('agent', 'assistant', 'compta', 'signer', 'archive',
                      'audit', 'manager', 'admin')}
        cls.closed = cls.env['aite.ecm.folder'].create({
            'name': "Réservé", 'read_group_ids': [
                (6, 0, [cls.env.ref(base + 'group_manager').id])]})
        internal = cls.env.ref(base + 'confidentiality_internal')
        cls.secret, cls.folded, cls.common = cls.env['aite.ecm.document'].create([
            {'name': "Confidentiel", 'confidentiality_id': cls.env.ref(
                base + 'confidentiality_confidential').id},
            {'name': "Réservé", 'folder_id': cls.closed.id,
             'confidentiality_id': internal.id},
            {'name': "Commun", 'confidentiality_id': internal.id}])
        cls.docs = cls.secret | cls.folded | cls.common
        for doc in cls.docs:
            doc.add_version("%s.pdf" % doc.name, PDF1)
        cls.Seal = cls.env['aite.ecm.seal']
        cls.references = cls.docs.mapped('reference')
        cls.env.flush_all()

    def _seen(self, group):
        self.env.flush_all()
        self.env.invalidate_all()
        return set(self.Seal.with_user(self.users[group]).search([
            ('document_reference', 'in', self.references)]).mapped(
                'document_reference'))

    def test_01_journal_follows_the_documents(self):
        common = {self.common.reference}
        seal = self.secret.seal_ids[:1]
        for group in self.users:
            with self.subTest(group=group):
                if group in ('manager', 'admin'):
                    self.assertEqual(self._seen(group), set(self.references))
                    continue
                self.assertEqual(self._seen(group), common)
                with self.assertRaises(AccessError):
                    seal.with_user(self.users[group]).read(['detail'])
        # La chaîne reste entière et vérifiable par un agent.
        doc = self.common.with_user(self.users['agent'])
        doc.action_verify_integrity()
        self.assertEqual(doc.integrity_state, 'ok')
        self.assertFalse(self.Seal.verify_chain())

    def test_02_after_destruction(self):
        """La preuve survit au document, avec les droits qu'il avait."""
        common = {self.common.reference}
        self.docs.unlink()
        self.assertEqual(self._seen('manager'), set(self.references))
        for group in ('agent', 'archive', 'audit'):
            self.assertEqual(self._seen(group), common)
        self.assertFalse(self.Seal.verify_chain())
        with self.assertRaises(UserError):
            self.Seal.search([], limit=1).write({'restricted': False})

    def test_05_anomalies_without_names(self):
        """Contrôle demandé par un agent : l'anomalie, pas la référence."""
        for doc in (self.secret, self.common):
            self.cr.execute(
                "UPDATE aite_ecm_seal SET payload = '{}' WHERE document_id = %s",
                (doc.id,))
            doc.latest_version_id.attachment_id.sudo().raw = b"autre contenu"
        self.env.invalidate_all()
        ours = {self.secret.reference, self.common.reference}
        for group, expected in (('agent', {self.common.reference}),
                                ('manager', ours)):
            Seal = self.Seal.with_user(self.users[group])
            for problems in (Seal.verify_chain(), Seal.verify_documents()):
                self.assertGreaterEqual(len(problems), 2)
                self.assertEqual(
                    {p['reference'] for p in problems} & ours, expected)

    def test_03_companies(self):
        other = self.env['res.company'].create({'name': "Autre société"})
        self.common.company_id = other
        self.assertEqual(self._seen('agent'), set())
        self.assertNotIn(self.common.reference, self._seen('manager'))
        self.common.unlink()
        self.assertEqual(self._seen('agent'), set())

    def test_04_upgrade(self):
        """Documents détruits avant la mise à niveau : on ne sait plus qui les
        lisait, leurs sceaux reviennent aux managers."""
        self.docs.unlink()
        self.env.flush_all()
        self.cr.execute("UPDATE aite_ecm_seal SET restricted = NULL")
        path = file_path(
            'aite_ecm_sae/migrations/18.0.2.1.5/post-migrate.py')
        spec = importlib.util.spec_from_file_location('post_migrate', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        alive = self.env['aite.ecm.document'].create({'name': "Vivant"})
        alive.add_version("vivant.pdf", PDF1)
        self.env.flush_all()
        module.migrate(self.cr, '18.0.2.1.4')
        self.env.invalidate_all()
        self.assertEqual(self._seen('agent'), set())
        self.assertEqual(self._seen('manager'), set(self.references))
        self.assertFalse(alive.seal_ids.filtered('restricted'))

    def test_06_export_belongs_to_its_author(self):
        """Le paquet d'un manager contient des documents réservés."""
        export = self.env['aite.ecm.seda.export'].with_user(
            self.users['manager']).create({
                'document_ids': [(6, 0, self.docs.ids)]})
        export.action_export()
        self.assertTrue(export.file_data)
        self.env.flush_all()
        self.env.invalidate_all()
        for group in ('archive', 'admin'):
            theirs = export.with_user(self.users[group])
            self.assertFalse(theirs.search([('id', '=', export.id)]))
            with self.assertRaises(AccessError):
                theirs.read(['file_data'])
