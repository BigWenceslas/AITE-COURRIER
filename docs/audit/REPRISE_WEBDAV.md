# Reprise des travaux WebDAV — fiche de passation

*28 décembre 2026. À lire en premier par qui prend la suite, puis [`ETAT_WEBDAV_2026-12-27.md`](ETAT_WEBDAV_2026-12-27.md) : § 5 pour chaque défaut et sa reproduction, § 7 pour l'ordre. Les numéros (E-01, S-07…) renvoient à ce rapport.*

---

## 1. Situation

- **Objectif du projet** : un ECM complet avec un WebDAV fonctionnel. WebDAV est la priorité.
- **Point de départ du code** : `claude/amazing-brown-9qymkv` (`35148c2`), 54 commits devant `main`, 0 derrière, non fusionnée. Toute correction part de là.
- **Ce qui marche** : le parcours de base du lecteur ECM (263 tests, 0 échec).
- **Ce qui ne va pas** : des défauts confirmés font perdre des fichiers ou exposent des documents confidentiels. **Aucune correction n'est commencée.**
- **Ce que personne n'a vérifié** : Word et l'Explorateur sur un vrai poste, avec ce code.

Les documents d'audit et de recette ne sont que sur `claude/ecm-webdav-analysis-vy4196`. **Ne pas fusionner cette branche** dans le code récent : 20 fichiers en conflit et des régressions que Git ne signale pas. Reprendre seulement ses documents (`docs/audit/`, `docs/uat/`) et les deux points du § 4, ligne 0.

## 2. Décisions qui reviennent au responsable du projet

Aucune n'est prise à ce jour.

| Décision | Quand la demander | Recommandation |
|---|---|---|
| Avancer `main` sur la branche récente | dès que possible | Oui, aucun conflit |
| Nom des fichiers dans le lecteur ECM : garder `DOC-… - Titre.ext`, ou publier le nom déposé | avant de traiter E-07 (synchronisation) | Garder le nom actuel tant qu'aucun client n'utilise d'outil de synchronisation |
| Pièce de courrier supprimée depuis le lecteur : corbeille ou interdiction | avant de traiter C-04 | Corbeille, comme côté ECM |
| Word : réglage à poser sur chaque poste, ou autre mode d'authentification | après un essai sur un vrai poste | Essayer d'abord le réglage documenté |

## 3. Remonter le banc d'essai

Le banc de décembre a disparu avec sa session. Ces scripts le remontent en cinq minutes environ ; ils ont été répétés à partir d'un dossier vide le 28 décembre.

```bash
cd /home/user/AITE-COURRIER            # dépôt, sur la branche de travail issue de la branche récente
git fetch origin +refs/heads/claude/ecm-webdav-analysis-vy4196:refs/remotes/origin/claude/ecm-webdav-analysis-vy4196
git worktree add --detach /home/user/wt/recette origin/claude/ecm-webdav-analysis-vy4196
cd /home/user/wt/recette/docs/audit/banc

./installer.sh                         # Odoo 18, PostgreSQL, Python ; finit par « INSTALLATION OK »
./construire.sh travail 8174 demo      # base de démonstration et serveur du code en cours, sur le port 8174
./tests.sh travail 8280                # toute la suite ; attendu avant correction : 0 failed, 0 error(s) of 263 tests
python3 /home/user/AITE-COURRIER/docs/recette/test_webdav.py --url http://localhost:8174 \
    --login demo.admin --password demo1234      # attendu : 67 réussis, 0 échoués, 1 ignorés
./cloner.sh travail dav_essai 8175     # copie jetable, pour tout essai qui écrit ou supprime
```

- `travail` désigne le dépôt tel qu'il est sur le disque. `main`, `latest`, `clarke` et `recette` désignent les autres branches, pour comparer.
- Comptes : `admin` / `admin`, et douze comptes `demo.*` (`demo.admin`, `demo.agent1`, `demo.compta`, `demo.archive`, `demo.audit`…) / `demo1234`.
- Après une modification Python, relancer le serveur (`arreter.sh`, puis `cloner.sh`). Après une modification XML ou de droits, reconstruire la base.

## 4. Par quoi commencer

Emplacements relevés dans `35148c2`. Une piste marquée ✔ a été essayée et fonctionne ; les autres sont des propositions à vérifier.

| Ordre | Défaut | Où | Cause | Piste |
|---|---|---|---|---|
| 0 | Préparer | — | — | Fusionner `claude/happy-clarke-vpcctq` (17 tests réseau du courrier, aucun conflit ✔). Reprendre à la main, depuis `cd2cfc8`, `_request_body()` et `WebdavUnsupportedMedia` dans les deux modules WebDAV. Retirer le champ `webdav_url` en double de `aite_ecm_office/views/aite_ecm_document_views.xml:35`. |
| 1 | **S-07** partages lisibles par tous | `aite_ecm_share/security/` | Aucune règle d'accès sur `aite.ecm.share` | ✔ Une règle reprenant le domaine de `rule_ecm_document_user_read` (`aite_ecm_document/security/aite_ecm_security.xml:10`) préfixé par `document_id.`, plus une règle ouverte aux gestionnaires. Ferme la fuite et répare l'écran U-02. Reste à limiter l'écriture au créateur du lien. |
| 1 | **S-08** partage sans filigrane | `aite_ecm_share/models/aite_ecm_share.py:168-174` | Toute erreur renvoie le PDF d'origine | ✔ `writer.add_page(page)` puis `writer.pages[-1].merge_page(overlay)` : fonctionne avec PyPDF2 2.12.1 et pypdf 5.4, 6.0 et 7.4. Et refuser le téléchargement si le filigrane échoue. |
| 1 | **S-10** versions non immuables | `aite_ecm_document/models/aite_ecm_document_version.py`, `aite_courrier_ged/models/aite_courrier_document_version.py` ; droits dans les deux `ir.model.access.csv` | Un rôle AITE réécrit `attachment_id` d'une version, ou `datas` de sa pièce jointe, et lit ou remplace tout fichier — même finalisé ou sous gel — sans audit | `write()` limité à `comment` ; retirer l'écriture des CSV ; `create()` exige une pièce jointe déjà rattachée ; refuser les champs de liaison écrits côté client. **Détail : note privée hors dépôt (dépôt public).** |
| 2 | **C-01** pièces illisibles | `aite_courrier_webdav/controllers/webdav.py:204` | En-tête construit avec le nom brut | ✔ `('Content-Disposition', http.content_disposition(data['filename']))` |
| 3 | **E-01, E-02** fichiers confondus | `aite_ecm_webdav/models/aite_ecm_webdav.py:152-168` | Repli par référence (l. 158-162), puis par titre sans extension (l. 163-168) | Comparer aussi l'extension ; n'accepter la référence que si le reste du nom correspond. Garder le cas « déposer `x.ext`, relire `x.ext` ». |
| 3 | **E-03** « remplacer » sans effet | même fichier, `move` l. 372-398 ; contrôleur l. 255 | Destination occupée et en-tête `Overwrite` ignorés | Destination occupée : nouvelle version de la cible, source à la corbeille, réponse 204 ; 412 si `Overwrite: F`. Même mécanisme que l'enregistrement par fichier temporaire (B-02). |
| 4 | **E-04, C-06** fichier vide enregistré | contrôleurs : ECM l. 240, courrier l. 242 | Odoo a déjà lu le corps d'un dépôt typé « formulaire » | Reprise de la ligne 0 (415). Le 413 trompeur des fichiers binaires reste à traiter. |
| 5 | **C-03** enregistrement perdu | `aite_courrier_ecm/models/aite_courrier_document.py:122-128` | L'erreur d'accès simultané est avalée ; Odoo ne rejoue pas la requête | Laisser remonter les erreurs PostgreSQL de concurrence. Même cause pour **E-08** : `aite_ecm_webdav/controllers/webdav.py:60`. |
| 5 | **C-02, C-04** verrou factice, suppression définitive | contrôleur courrier l. 266-282 ; modèle l. 264 | Jeton jamais enregistré ; `unlink()` direct | Verrou réel et corbeille : chantiers F2 et F9 de `docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md`. |
| 6 | **S-01** objet et référence visibles | `aite_courrier_ecm/models/aite_courrier_document.py:26-47` | Dossier ECM créé avec l'objet en description, sans restriction | Ne plus y écrire l'objet ; restreindre le dossier d'un courrier confidentiel. Prévoir la reprise des dossiers existants. |
| 6 | **S-02** objet dans les activités | `aite_courrier_core/models/aite_courrier.py:301-325` | La note cite l'objet pour tous les membres du rôle | Ne pas citer l'objet à qui ne peut pas lire le courrier. Reprendre aussi les activités existantes. |
| 6 | **S-03** pièce remplacée en lecture seule | `aite_courrier_ecm/models/aite_courrier_document.py:216` | Version recopiée en `sudo()` sans contrôle | Vérifier d'abord le droit d'écriture sur la pièce. |
| 6 | **E-05** gel juridique contourné | `aite_ecm_records/models/aite_ecm_document.py:325-352` | `write`, corbeille et suppression sont protégés, pas `add_version` | Y ajouter `add_version` avec `_held_now()`, et répondre 423 par WebDAV. |
| 7 | **E-06** images réduites | `aite_ecm_document/models/aite_ecm_document.py:419` ; `aite_courrier_ged/models/aite_courrier_document.py:235` | Odoo recompresse les images à la création de la pièce jointe | ✔ Contexte `image_no_postprocess=True` (essayé côté ECM : fichier identique, empreinte exacte). |
| 7 | **U-01** « Vérifier l'intégrité » refusé | `aite_ecm_sae/views/aite_ecm_seal_views.xml:79` | Action rattachée à un modèle que personne ne peut modifier | ✔ Déclarer `groups_id` sur l'action (archiviste, audit, administrateur). |
| 7 | **E-13** dossiers homonymes | `aite_ecm_webdav/models/aite_ecm_webdav.py:400` | Pas de contrôle d'unicité en base | Verrou ou contrainte d'unicité sur (dossier parent, nom). |

Le reste (C-05, C-07, B-02 à B-08, installation I-01 à I-09) est décrit dans le rapport, § 5.

**Pour chaque correction** : un test qui échoue avant et passe après, une entrée dans `addons/CHANGELOG.md`, la version du manifeste relevée, le format de commit de `CONVENTIONS.md`. Mettre à jour le rapport et l'état des lieux dans le même lot. Si le dossier de recette change, régénérer son PDF : `python3 docs/uat/scripts/generer_pdf.py`.

## 5. Pièges rencontrés

- **Ne jamais écrire « validé sur Word » ou « sur l'Explorateur » d'après `curl`.** C'est l'erreur du dossier de septembre.
- Une erreur 404 sur toutes les pages veut dire que PostgreSQL n'a plus de connexion libre (100 au total). Garder six serveurs au plus.
- `The Connection Pool Is Full` dans le journal vient de la limite posée par le banc, pas du produit.
- Ne pas installer `pypdf` dans l'environnement : il change la bibliothèque PDF utilisée par les modules (S-08).
- Le jeu de démonstration lancé par sa tâche planifiée ne se termine jamais (I-05). `construire.sh … demo` passe par le script du README, qui aboutit.
- `docs/recette/run_tests.sh` affiche 333 pour 263 tests réels.
- Un mot de passe changé reste accepté 300 secondes (A-01) : en tenir compte dans les essais de droits.

## 6. Ce que ce travail ne couvre pas

- Windows, Microsoft Office, macOS, HTTPS et mandataire inverse, OCR, messagerie, Nextcloud, modules Enterprise, signature.
- Les parcours de recette par navigateur (créer, valider, signer) sur le code récent : leurs derniers résultats datent du 16 septembre.
- Les constats de septembre hors WebDAV, sauf ceux du § 5.9 du rapport : les autres n'ont pas été revérifiés sur le code récent.
