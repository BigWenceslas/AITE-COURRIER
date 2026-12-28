# Reprise des travaux WebDAV — fiche de passation

*28 décembre 2026. À lire en premier par qui prend la suite, puis [`ETAT_WEBDAV_2026-12-27.md`](ETAT_WEBDAV_2026-12-27.md) : § 5 décrit chaque défaut, § 7 donne les raisons de l'ordre. Les numéros (E‑01, S‑07…) renvoient à ce rapport. Cette fiche ne situe que les ~20 défauts à traiter en premier ; le rapport en recense environ 55. **En cas d'écart d'ordre entre cette fiche et le § 7 du rapport, l'ordre du § 4 ci‑dessous fait foi.** Les pistes ont été passées au crible par un contrôle indépendant le 28/12 ; celles qui restaient fausses ont été corrigées ici.*

## 1. Situation

- **Objectif** : un ECM complet avec un WebDAV fonctionnel. WebDAV est la priorité. Deux lecteurs : **ECM** (`/webdav/aite_ecm`) et **courriers** (`/webdav/aite_courrier`).
- **Point de départ du code** : `claude/amazing-brown-9qymkv` (`35148c2`) — « la branche récente », « le code récent », `latest` dans les scripts. 54 commits devant `main`, 0 derrière, non fusionnée. Toute correction part de là.
- **Ce qui marche** : le parcours de base du lecteur ECM, essayé avec davfs2, rclone, cadaver et curl (scénario autonome `test_webdav.py` : 67 réussis, 0 échec, 1 ignoré). La suite automatisée complète passe (263 tests, 0 échec) — c'est le total des 25 modules, pas une preuve du seul lecteur.
- **Ce qui ne va pas** : des défauts confirmés font perdre ou mélanger des fichiers, et exposent des documents confidentiels. **Aucune correction n'est commencée.**
- **Word** : le seul essai consigné sur un vrai poste Windows (24 septembre) est un **refus d'ouverture** — Microsoft 365 bloque par défaut l'authentification Basic, seule proposée par le serveur (B‑01). Le remède, la stratégie de poste `basichostallowlist` (`docs/DEPLOIEMENT_WEBDAV_WINDOWS.md`), **n'a jamais été essayé**. L'Explorateur a été essayé en septembre, ses défauts corrigés un à un, mais le parcours complet n'a jamais été redéroulé avec ce code. Aucun conteneur ne peut le faire : ni Windows, ni Office, ni Mac.

Les dossiers `docs/audit/` et `docs/uat/` ne sont que sur `claude/ecm-webdav-analysis-vy4196` (`docs/recette/`, lui, est sur la branche récente). **Ne pas fusionner la branche de passation** dans le code récent : 20 fichiers en conflit et des régressions muettes. Reprendre seulement ces deux dossiers (voir § 3) et les points du § 4 ligne 0.

## 2. Décisions qui reviennent au responsable du projet

Aucune n'est prise à ce jour. Sans réponse, appliquer la recommandation et le signaler.

| Décision | Quand | Recommandation |
|---|---|---|
| Avancer `main` sur la branche récente | dès que possible | Oui, aucun conflit |
| **Qui peut lire un « Dossier du personnel »** (S‑11) : restreindre aux RH/gestionnaires, ou laisser ouvert | avant le lot 1 | Restreindre — ils contiennent matricule, date d'embauche, poste |
| Nom des fichiers dans le lecteur ECM : garder `DOC‑… - Titre.ext`, ou publier le nom déposé | avant E‑07 | Garder tant qu'aucun client n'utilise d'outil de synchronisation |
| Pièce de courrier supprimée depuis le lecteur : corbeille ou interdiction | avant C‑04 | Corbeille, comme côté ECM |
| Word : réglage `basichostallowlist` par poste, ou autre mode d'authentification | après un essai sur un vrai poste Windows (à demander au responsable, scénario `docs/recette/SCENARIO_WEBDAV.md` — aucun conteneur ne peut le faire) | Essayer d'abord le réglage |

## 3. Remonter le banc d'essai

Les scripts (dans `docs/audit/banc/`) ont été répétés le 28/12 à partir d'un dossier vide, mais dans le même conteneur (paquets et cache Python déjà présents) : une première installation sur machine vraiment neuve n'a pas été rejouée.

> **`installer.sh` est à lancer en root dans un conteneur Claude Code jetable** (Ubuntu 24.04, PostgreSQL 16, Python 3.12 et `uv` déjà présents), **jamais sur une machine réelle** : il démarre PostgreSQL (sans l'installer) et crée un rôle superutilisateur au mot de passe trivial. Il finit par « INSTALLATION OK » seulement si Odoo, PostgreSQL, les copies de branches et les clients WebDAV sont là ; sinon « INSTALLATION EN ÉCHEC » avec la cause.

```bash
cd /home/user/AITE-COURRIER                     # ou le répertoire de ton checkout
git fetch origin \
  +refs/heads/claude/amazing-brown-9qymkv:refs/remotes/origin/claude/amazing-brown-9qymkv \
  +refs/heads/claude/ecm-webdav-analysis-vy4196:refs/remotes/origin/claude/ecm-webdav-analysis-vy4196 \
  +refs/heads/claude/happy-clarke-vpcctq:refs/remotes/origin/claude/happy-clarke-vpcctq
git checkout -b travail-webdav origin/claude/amazing-brown-9qymkv        # le code récent = ce qu'on corrige
git checkout origin/claude/ecm-webdav-analysis-vy4196 -- docs/audit docs/uat   # reprendre les documents (absents du code récent)

cd docs/audit/banc
./installer.sh                                  # finit par INSTALLATION OK (voir avertissement)
./construire.sh travail 8174 demo               # base de démonstration + serveur ; 12 comptes demo.*
./tests.sh travail 8280                          # suite complète ; attendu 263 tests, 0 échec (280 une fois les 17 tests de la ligne 0 fusionnés)
python3 /home/user/AITE-COURRIER/docs/recette/test_webdav.py --url http://localhost:8174 \
    --login demo.admin --password demo1234       # attendu : 67 réussis, 0 échoués, 1 ignorés
./cloner.sh travail dav_essai 8175               # copie jetable, pour tout essai qui écrit ou supprime
```

- **Comptes** : utiliser `demo.admin` / `demo1234` (tous les rôles) ou un autre `demo.*` (`demo.agent1` = simple agent, `demo.compta`, `demo.archive`, `demo.audit`…). **`admin` / `admin` n'a aucun rôle AITE** (défaut I‑01) : 403 en WebDAV et menus Courrier/ECM absents tant qu'on ne lui en donne pas un. Sans l'option `demo`, c'est le seul compte.
- **Après une modification Python** : `./relancer.sh travail 8174` (arrêt + redémarrage, base conservée). **Ne jamais utiliser `cloner.sh travail dav_travail …`** : la copie effacerait la base source (un garde‑fou le refuse désormais). Après une modification XML ou de droits : reconstruire (`construire.sh`).
- `travail` = le checkout courant ; `main`, `latest`, `clarke`, `recette` = les autres branches, pour comparer.

## 4. Par quoi commencer

Emplacements relevés dans `35148c2`, **chemins relatifs à `addons/`**. ✔ = piste essayée et concluante ; les autres sont à vérifier. Le mode opératoire détaillé des failles de confidentialité est dans une note privée remise au responsable, **hors dépôt (public)**.

| Ordre | Défaut | Où (`addons/…`) | Cause | Piste |
|---|---|---|---|---|
| 0 | Préparer | — | — | Reprendre les documents : `git checkout origin/claude/ecm-webdav-analysis-vy4196 -- docs/audit docs/uat` ✔. Fusionner `claude/happy-clarke-vpcctq` (17 tests réseau du courrier, 0 conflit ✔ ; `test_15_delete` et `test_12` seront à adapter avec C‑04 et C‑02). Reprendre à la main, depuis `cd2cfc8`, **trois** éléments absents de la branche récente : `_request_body()` et `WebdavUnsupportedMedia` (avec imports et appel dans `_handle_put`) dans les deux modules WebDAV ; et le `unlink()` d'`aite_courrier_ecm/models/aite_courrier_document.py` qui conserve le fichier d'une pièce supprimée dans la corbeille ECM (1er pas de C‑04 ✔). Écrire un test du 415 (`cd2cfc8` n'en a pas). Retirer le champ `webdav_url` en double de `aite_ecm_office/views/aite_ecm_document_views.xml:35‑36` (c'est bien `aite_ecm_office` qui dépend d'`aite_ecm_webdav`, pas l'inverse). |
| 1 | **S‑07** partages lisibles par tout rôle AITE | `aite_ecm_share/security/` ; `aite_ecm_share/models/aite_ecm_share.py` | Aucune `ir.rule` sur `aite.ecm.share` | La règle d'accès **ne suffit pas** : un agent crée un lien sur un document à lui, puis change `document_id` vers un document refusé. Transposer les **deux** règles des versions (`rule_ecm_version_user` et `rule_ecm_version_manager`, `aite_ecm_document/security/aite_ecm_security.xml:72` et `:96`), ajouter une **règle globale de société** (`['|',('document_id.company_id','=',False),('document_id.company_id','in',company_ids)]`), **et** refuser dans `write()`, hors `sudo()`, tout changement de `document_id` et de `token` ✔. Répare aussi U‑02. Reste à limiter l'écriture au créateur du lien. |
| 1 | **S‑08** partage sans filigrane | `aite_ecm_share/models/aite_ecm_share.py` (`_watermark_pdf`, deux `return raw` l. 143 et 175) | Toute erreur de filigrane renvoie le PDF d'origine | D'abord ce qui ferme le défaut : **refuser de servir le fichier quand le filigrane échoue** (aux deux `return raw`), et imposer le filigrane des documents CONF/SEC dans `write()` (aujourd'hui seulement à la création). Ensuite, utile avec `pypdf` 7 seulement : `writer.add_page(page)` puis `writer.pages[-1].merge_page(overlay)` ✔ (PyPDF2 2.12.1, pypdf 5.4/6.0/7.4). |
| 1 | **S‑10** versions non immuables | `aite_ecm_document/models/aite_ecm_document_version.py`, `aite_courrier_ged/models/aite_courrier_document_version.py` ; les deux `ir.model.access.csv` | Droit d'écriture/création sur les versions ; `write` ne protège que `comment`, rien ne protège la pièce jointe | Retirer l'écriture **et la création** sur les versions dans les deux CSV ; créer la version en `sudo()` dans les deux `add_version`, **après** leurs contrôles ; `write()` limité à `comment` hors `sudo()` ; hériter `ir.attachment` pour refuser, hors `sudo()`, de modifier (`datas`) un fichier déjà rattaché à une version ; passer `action_reprocess_ocr` (`aite_courrier_ocr`) en `sudo()` sinon plus aucun PDF/image ne se dépose dans un courrier ; refuser hors `sudo()`, à l'écriture **et à la création**, `latest_version_id`, `courrier_piece_id`, `ecm_document_id`. ✔ (sauf la garde à la création). Vérifier avec `test_webdav.py` (67/0/1) : les tests de modules ne voient pas la casse de l'OCR. |
| 1 | **S‑11** dossiers du personnel ouverts | `aite_ecm_dossier/security/` | Aucune `ir.rule` sauf multi‑société (depuis le départ) | Tout compte AITE lit les 40 dossiers métier, dont 20 « Dossier du personnel », et un agent peut les modifier. Ajouter une règle de lecture (et d'écriture) selon la décision du § 2. Le rapport de septembre le classait « partiel » à tort. |
| 1 | **S‑01** objet d'un courrier confidentiel visible | `aite_courrier_ecm/models/aite_courrier_document.py:46` ; `aite_ecm_dossier` / `aite.ecm.folder` | Objet recopié en description du dossier ECM, et `aite.ecm.folder` n'a **aucune** `ir.rule` | Ne plus écrire l'objet (l. 46). Ajouter une règle de lecture sur `aite.ecm.folder` (domaine sur `effective_read_group_ids`/`effective_read_user_ids`) : sans elle, restreindre le dossier ne masque que les documents, pas son nom ni sa description. Restreindre à la création **et à chaque changement de confidentialité** du courrier. Reprendre les dossiers existants. |
| 1 | **S‑02** objet dans les activités | `aite_courrier_core/models/aite_courrier.py:301‑325` **et** `:502‑511` (escalade de délai) | Note d'activité construite avec `courrier.subject` pour tous les membres du rôle | Ne pas citer l'objet à qui ne peut pas lire le courrier (`_check_courrier_access(user)`), aux **deux** endroits. Reprendre les activités existantes. |
| 1 | **S‑03** pièce remplacée en lecture seule | `aite_courrier_ecm/models/aite_courrier_document.py:216‑234` | Version recopiée en `sudo()` sans contrôle du droit réel | Avant `super()` et sans `sudo()`, appeler `check_access('write')` sur la pièce liée — **pas** `_check_document_access('write')`, qui répond oui à tous les rôles. Laisser passer `self.env.su`. Le Manager est concerné aussi. |
| 1 | **S‑09** historiques de circuit ouverts | `aite_ecm_workflow/security/`, et `aite.courrier.step.history`, `aite.ecm.seal` | Aucune `ir.rule` | Règles d'accès suivant l'enregistrement. Deux historiques (documents **et** courriers) plus le journal de preuve livrent référence, étapes et commentaires de dossiers refusés. |
| 1 | **E‑05** gel juridique contournable | `aite_ecm_records/models/aite_ecm_document.py:300‑352` ; version `…_version.py:68` | La garde de `write` se lève côté client (clé `records_bypass`, ou écriture de `legal_hold_active`/`legal_hold_ids`, ou `force_unlink`) ; rien ne contrôle les versions | Réserver les dérogations par contexte (`records_bypass`, `force_unlink`, `disposition`) aux appels en `sudo()`, refuser hors `sudo()` l'écriture de `legal_hold_ids`/`legal_hold_active`, et contrôler le gel dans `create`/`write`/`unlink` de la version (héritage dans `aite_ecm_records`) avec dérogation `sudo()` pour la copie PDF/A ✔. Côté WebDAV, traiter le gel dans `put_file` (répond 409, pas 423). |
| 2 | **C‑01** pièces illisibles | `aite_courrier_webdav/controllers/webdav.py:204` | En‑tête `Content-Disposition` construit avec le nom brut | ✔ `('Content-Disposition', http.content_disposition(data['filename']))`. Rend lisibles les cinq noms essayés. |
| 3 | **E‑01, E‑02** fichiers confondus | `aite_ecm_webdav/models/aite_ecm_webdav.py:152‑168` | Repli par référence puis par titre sans extension | Comparer aussi l'extension ; n'accepter la référence que si le nom publié correspond exactement, **ou** si le document est réservé par l'utilisateur qui enregistre et de même extension ✔ (le repli par référence est voulu : si le titre change dans l'appli pendant l'édition, il évite un second document). Garder « déposer `x.ext`, relire `x.ext` ». Ajouter un test : titre changé pendant l'édition. |
| 3 | **E‑03** « remplacer » sans effet | `aite_ecm_webdav/models/aite_ecm_webdav.py:372‑398` ; `aite_ecm_webdav/controllers/webdav.py:255` | Destination occupée et `Overwrite` ignorés | Destination occupée **par un autre document que la source** : nouvelle version de la cible, source à la corbeille, 204 ; 412 si `Overwrite: F`. Contrôler d'abord verrou/réservation/gel de la cible. Ne pas traiter un simple renommage dans le même dossier comme un écrasement (le nom commence par `DOC‑n - `). Ajouter un test de renommage dans le même dossier. |
| 4 | **E‑04, C‑06** fichier vide enregistré | `aite_ecm_webdav/controllers/webdav.py:240` ; `aite_courrier_webdav/controllers/webdav.py:242` | Odoo a déjà lu le corps d'un dépôt typé formulaire | Report du 415 (ligne 0). Le 413 trompeur d'un binaire en urlencoded reste à traiter. |
| 5 | **C‑03** enregistrement perdu | `aite_courrier_ecm/models/aite_courrier_document.py:122‑128` **et** `aite_courrier_webdav/controllers/webdav.py:69` | Erreur de concurrence avalée aux deux endroits ; Odoo ne rejoue pas | Laisser remonter les erreurs PostgreSQL de concurrence **aux deux endroits** (un seul ne suffit pas ✔). Même motif `except Exception: pass` dans `unlink` l. 169‑170. Même cause pour **E‑08** (`aite_ecm_webdav/controllers/webdav.py:60`). |
| 5 | **C‑02, C‑04** verrou factice, suppression définitive | `aite_courrier_webdav/controllers/webdav.py:266‑282` ; `aite_courrier_webdav/models/aite_courrier_webdav.py:264` | Jeton jamais enregistré ; `unlink()` direct | Verrou réel et corbeille : chantiers F2 et F9 de `docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md`. Ce document conseille de faire d'abord **F5** (socle commun aux deux contrôleurs) pour ne corriger qu'une fois — à décider avant C‑02. |
| 6 | **E‑06** images réduites | `aite_ecm_document/models/aite_ecm_document.py:419` ; `aite_courrier_ged/models/aite_courrier_document.py:235` | Odoo recompresse les images à la création de la pièce jointe | ✔ Contexte `image_no_postprocess=True` (essayé des deux côtés : fichier identique à l'octet, empreinte exacte). |
| 6 | **E‑13** dossiers homonymes | `aite_ecm_webdav/models/aite_ecm_webdav.py:400` ; aussi `_ecm_folder`, l'explorateur, `put_file` | Pas de contrôle d'unicité ; course entre requêtes | Corriger **E‑08 d'abord**, puis écrire sur la ligne du dossier parent avant de chercher et de créer ✔ ; **ou** index unique partiel `(COALESCE(parent_id,0),(name->>'en_US')) WHERE active`, erreur traduite en 405 (un dossier supprimé reste recréable, la racine est couverte). Un simple `SELECT … FOR UPDATE` ne suffit pas (REPEATABLE READ). Traiter aussi les documents homonymes de `put_file`. |
| 7 | **U‑01** « Vérifier l'intégrité » refusé | `aite_ecm_sae/views/aite_ecm_seal_views.xml:79` ; menu `aite_ecm_sae/views/aite_ecm_sae_menus.xml:8‑10` ; `aite_ecm_sae/models/aite_ecm_seal.py:118` | Action rattachée à un modèle que personne ne peut modifier | Déclarer `groups_id` sur l'action avec **les groupes du menu : archiviste, manager, administrateur** ✔ (pas « audit » : l'auditeur ne voit pas le menu, le manager le voit et reste bloqué). À traiter avec un défaut voisin : deux enregistrements simultanés rompent la chaîne de preuve, et l'écran rétabli affiche alors de **fausses** anomalies « chaînage rompu » (14 dans la démo) — sérialiser `seal()`. |
| — | **E‑07** synchronisation destructrice | `aite_ecm_webdav/models/aite_ecm_webdav.py` (nommage) | Le serveur republie sous un autre nom ; `rclone sync` met tout à la corbeille au 2ᵉ passage | En attente de la décision du § 2 sur le nom des fichiers. D'ici là, **déconseiller `rclone sync`**. |

**Le reste** (dans le rapport, § 5, non repris ici) : B‑01 à B‑08, C‑05 (majeur : écriture sur un courrier rejeté/en signature), C‑07 à C‑10, E‑09 à E‑11, S‑04 à S‑06, A‑01 à A‑03, I‑01 à I‑09 ; plus les constats de septembre **n° 14 (API REST, majeur, ouvert)** et n° 5 (= S‑11). C‑11 et E‑12 ne concernent que `main` et la branche d'analyse.

**Pour chaque correction** : un test Odoo qui échoue avant et passe après, une entrée dans `addons/CHANGELOG.md`, la version du manifeste relevée, le format de commit de `CONVENTIONS.md`. Mettre à jour le rapport, l'annexe et l'état des lieux dans le même lot. Si le dossier de recette change, régénérer son PDF (`python3 docs/uat/scripts/generer_pdf.py`).

## 5. Pièges rencontrés

- **Ne jamais écrire « validé sur Word » ou « sur l'Explorateur » d'après `curl`.** C'est l'erreur du dossier de septembre.
- Des **404 sur les adresses WebDAV** et des pages web renvoyées vers `/web/database/selector` veulent dire que PostgreSQL n'a plus de connexion libre (100 au total). Garder **six serveurs au plus** (`--db_maxconn=16`).
- Ne pas installer `pypdf` dans l'environnement : une version récente change la bibliothèque PDF et supprime le filigrane des partages (S‑08).
- Le jeu de démonstration lancé par sa tâche planifiée ne se termine jamais (I‑05). `construire.sh … demo` passe par le script du README, qui aboutit.
- `docs/recette/run_tests.sh` affiche 333 pour 263 tests réels (2 entrées techniques par classe).
- Un mot de passe changé reste accepté 300 s (A‑01) : en tenir compte dans les essais de droits.
- Beaucoup de pistes « évidentes » sont incomplètes (voir le § 4 corrigé) : un correctif doit être essayé avec `test_webdav.py` et sur plusieurs rôles, pas seulement avec les tests du module.

## 6. Ce que ce travail ne couvre pas

- Windows, Microsoft Office, macOS, HTTPS et mandataire inverse, OCR, messagerie, Nextcloud, modules Enterprise, signature.
- Les parcours de recette par navigateur (créer, valider, signer) sur le code récent : derniers résultats le 16 septembre.
- Les constats de septembre hors WebDAV, sauf ceux du § 5.9 du rapport.
- Les corrections proposées n'ont pas toutes été rejouées avec la **suite complète** des 263 tests, ni toutes ensemble ; seuls les modules concernés ont été vérifiés.
