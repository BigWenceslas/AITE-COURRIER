# État du projet au 27 décembre 2026 — WebDAV en priorité

*Établi par exécution : trois serveurs Odoo 18 Community montés pour l'occasion, clients WebDAV réels, puis reproduction un par un des défauts suspectés. Ce document remplace, pour tout ce qui touche à WebDAV, l'état des lieux du 8 septembre et le dossier de recette du 9 septembre (voir le rectificatif au § 10).*

*Complété le 28 décembre 2026 : § 1, 3, 4.3, 4.4, 5.4 (S-07 à S-11), 5.8, 5.9 et 7 (S-07 et S-08 passent en tête). Pour poursuivre les travaux, partir de la [fiche de passation](REPRISE_WEBDAV.md), qui donne l'emplacement et une piste pour les ~20 défauts à traiter en premier (le présent rapport en recense environ 55).*

---

## 1. En bref

1. **Le WebDAV le plus abouti n'est pas dans `main`.** Il est sur la branche `claude/amazing-brown-9qymkv` (54 commits d'avance sur `main`, aucun de retard, aucune demande de fusion ouverte). Dans la suite, « branche récente ».
2. **Sur la branche récente, le serveur tient le parcours de base.** Avec les clients que j'ai pu brancher (davfs2, rclone, cadaver, curl) et avec les séquences de requêtes de l'Explorateur Windows et de Word rejouées à la main, le lecteur ECM permet de parcourir, ouvrir, enregistrer (nouvelle version), créer, renommer, déplacer, mettre à la corbeille, gérer les dossiers et verrouiller réellement un document. L'authentification par clé d'API fonctionne et chaque requête répond en 0,02 s.
3. **WebDAV n'est pas pour autant « ok ».** Trois raisons :
   - **Word (Microsoft 365) n'a jamais été vu ouvrir puis enregistrer un document.** Le dernier constat fait sur un vrai poste Windows et consigné dans le dépôt (24 septembre) est un refus d'ouverture : Office bloque par défaut l'authentification que propose le serveur. Le remède, un réglage à poser sur chaque poste, est documenté mais noté « non vérifié » par le projet. Rien ici ne permet de le vérifier : le banc n'a ni Windows, ni Office, ni Mac.
   - **Des défauts confirmés font perdre ou mélanger des fichiers** dans des gestes courants : copier un fichier dans son propre dossier, déposer `Rapport.pdf` à côté de `Rapport.docx`, « déplacer et remplacer », synchroniser un dossier (§ 5.1).
   - **Le lecteur des courriers est nettement en retrait** : environ quatre pièces de démonstration sur dix ne peuvent pas être ouvertes, le verrou est factice, un enregistrement peut être perdu sans erreur, la suppression est définitive (§ 5.3).
4. **La confidentialité n'est pas tenue**, sur les trois lignes testées (§ 5.4).
   - Le plus grave est hors WebDAV : **un simple agent peut télécharger des documents confidentiels qui lui sont refusés**, dès qu'ils ont un lien de partage externe, parce que ces liens sont lisibles par tout compte doté d'un rôle AITE (S-07). Dans le jeu de démonstration, huit documents sont dans ce cas, dont des certificats médicaux et des contrats de travail.
   - La référence et l'objet d'un courrier confidentiel sont visibles de comptes qui n'y ont pas droit. Par WebDAV même, aucun contenu refusé n'a pu être lu.
5. **`main` et ma branche de septembre sont derrière.** Sur `main`, un fichier déposé n'est pas retrouvé sous son nom. Ma branche de septembre, que j'avais déclarée validée « de bout en bout », ne l'était que par des requêtes `curl` : elle ne passerait pas sur un vrai poste Windows (§ 10).

---

## 2. Où est le code

Quatre lignes de code coexistent, aucune ne contient tout. Les quatre autres branches du dépôt (`abolo`, `etape1`, `etape2`, `etape3`) sont entièrement contenues dans `main`.

| Ligne | Branche | Dernier commit | Position | Ce qu'elle a que les autres n'ont pas |
|---|---|---|---|---|
| Référence | `main` | `fa3e511`, 16/09/2026 | — | rien |
| **Branche récente** | `claude/amazing-brown-9qymkv` | `35148c2`, 19/10/2026 | 54 commits devant `main`, 0 derrière ; **non fusionnée, pas de demande de fusion** | tout le travail WebDAV du 16 au 24 septembre (dossiers ouvrables et gérables depuis l'Explorateur, création de fichier, clés d'API, cache d'authentification, taille exacte sur `HEAD`), la journalisation des refus de circuit, la signature sur Community (`aite_courrier_sign_oca`), le guide d'installation, 24 vidéos |
| Tests du courrier | `claude/happy-clarke-vpcctq` | `a8d8f28`, 16/09/2026 | 2 commits devant `main`, jamais fusionnés | 17 tests réseau du lecteur des courriers |
| Branche de recette (la mienne) | `claude/ecm-webdav-analysis-vy4196` | `0b812b3`, 10/09/2026 (avant l'ajout du présent rapport et de la fiche) | 5 commits devant `main`, 20 derrière | le refus (415) d'un dépôt dont le contenu a été perdu en route ; le dossier de recette et l'état des lieux de septembre |

Les deux seules demandes de fusion du dépôt (n° 1 et n° 2) ont été fusionnées le 16 septembre. Le dernier commit qui change le comportement de WebDAV est `648a3f3` (24 septembre). Le dernier commit qui touche autre chose que des vidéos est `870aa0a` (7 octobre).

**Rapprochement** (simulé avec `git merge-tree`, rien n'a été fusionné) :

- `main` ← branche récente : avance rapide, aucun conflit.
- branche récente ← tests du courrier : aucun conflit. Les 17 tests, portés tels quels sur le code de la branche récente, passent (30 tests exécutés avec les 13 existants, 0 échec, deux exécutions).
- branche récente ← ma branche : **20 fichiers en conflit, 42 blocs**, plus des régressions qui ne seraient signalées par aucun marqueur. Sur mes 17 correctifs de septembre, comparés à la lecture du code, 14 existent déjà sur la branche récente sous la même forme ou une autre, un y est à moitié (le statut « Validé » est conservé volontairement) et deux manquent, à reporter à la main plutôt qu'en fusionnant : le refus 415 (défaut E-04 ci-dessous) et le champ « Adresse WebDAV » affiché deux fois sur la fiche document.

---

## 3. Comment cet état a été établi

- **Banc.** Odoo 18.0 Community (commit `8f3ff816` du 26/12/2026), PostgreSQL 16, Python 3.12. Trois serveurs, un par ligne (`main`, branche récente, ma branche), 25 modules `aite_*` chacun, jeu de démonstration du projet (12 comptes, 9 dossiers racine, environ 140 documents, 109 courriers ; jeu incomplet, sans partages, dossiers métier ni gels, sa génération s'étant bloquée : I-05). Les essais destructifs ont été faits sur des copies privées. Les essais du 28 décembre (S-07 à S-11, U-02, § 5.8, § 5.9) ont été faits sur un jeu complet reconstruit (`construire.sh … demo`) : 150 courriers, 153 documents ECM, 40 dossiers métier, 30 partages, 196 pièces.
- **Trois passes.** Six lectures du code sans exécution (liste de défauts *suspectés*) ; six campagnes d'essais réels ; puis reproduction contradictoire des défauts suspectés, avec « non confirmé » comme verdict par défaut. J'ai rejoué moi-même les constats principaux sur une copie privée de la branche récente (parcours de base, E-01, E-02, E-04, B-02, C-01, C-02).
- **Clients.** curl 8.5, rclone 1.60.1, cadaver 0.24, davfs2 1.7.0 (lecteur monté), LibreOffice 24.2 à travers davfs2, litmus 0.13 (suite de conformité), Python (`urllib`, `requests`, `webdav4`).
- **Émulations.** Les séquences de requêtes de l'Explorateur Windows, de Word et du Finder ont été rejouées avec leurs en-têtes (2 631 requêtes). Ce sont des émulations : elles disent ce que répond le serveur, pas comment réagit le vrai client.
- **Résultat de la passe contradictoire.** 53 vérifications de défauts suspectés à la lecture : 49 reproduits tels quels, 4 en partie, aucun réfuté.
- **Relecture.** Le contrôle indépendant prévu pour les campagnes du 27 n'a pas abouti ce jour-là (les agents ont été arrêtés par une limite d'utilisation). J'ai recoupé moi-même les tableaux du § 5 avec les relevés d'essais (gravité, lignes touchées, cause), rejoué les points douteux et corrigé plusieurs passages. Une relecture de la fiche de passation et des ajouts du 28 décembre a en revanche été faite ce jour-là par des agents séparés, avec essais sur un banc privé ; elle a corrigé plusieurs pistes (S-07, E-05, S-10, U-01, le constat n° 5) et n'a pas porté sur toutes les campagnes du 27.

**Ce qui n'a pas pu être vérifié ici** : tout poste Windows réel (Explorateur, `net use`), Microsoft Office, macOS, HTTPS et mandataire inverse, `wkhtmltopdf` (états PDF, assistant de réponse), OCR, SMTP/IMAP, Nextcloud, les trois modules qui exigent Odoo Enterprise, et la signature (`sign_oca` est absent du dépôt). La branche des tests du courrier n'a pas eu de serveur : son code WebDAV est identique à celui de `main`.

*Incident de banc* : PostgreSQL a atteint sa limite de 100 connexions à 06:53 et 07:07 UTC, parce que trop de copies privées tournaient en même temps. Odoo répond alors par un 404 générique. Les séries touchées ont été écartées et rejouées.

---

## 4. Ce qui fonctionne sur la branche récente

### 4.1 Lecteur ECM (`/webdav/aite_ecm`)

| Geste | Résultat | Vérifié avec |
|---|---|---|
| Connecter, parcourir l'arborescence | Conforme. 232 dossiers et 140 fichiers listés en 6,2 s | davfs2, rclone, cadaver, séquence Explorateur |
| Ouvrir un fichier | Contenu identique à l'octet près ; taille exacte sur `HEAD` | tous |
| Déposer un fichier neuf, le relire sous le nom déposé | 201, puis 200 | tous |
| Enregistrer sur un fichier existant | 204, nouvelle version, pas de doublon | davfs2, rclone, curl |
| Créer un fichier comme le fait l'Explorateur (verrou sur un nom encore libre) | Conforme | davfs2 par défaut, séquence Explorateur |
| Word en écriture directe (`LOCK`, `GET`, `PUT`, `UNLOCK`) et « Enregistrer sous » | Même document, une version de plus, réservation posée puis levée | séquence Word (émulée) |
| Renommer, déplacer un fichier | Conforme | tous |
| Supprimer | Mise à la corbeille, versions conservées | tous |
| Créer, renommer, déplacer, supprimer un dossier | Conforme ; un dossier non vide ne se supprime pas (409, voulu) | davfs2, cadaver, séquence Explorateur |
| Verrou | Réel : pendant le verrou de A, B reçoit 423 sur `LOCK` et `PUT` | curl, avec deux comptes |
| Fichier volumineux | 25 Mo et 99 Mo relus à l'identique ; refus au-delà de 100 Mo | davfs2 (25 Mo), requête directe (99, 101 et 130 Mo) |
| Dépôt en morceaux du Finder (`chunked`) | Enregistré en entier (3 Mo relus à l'identique) | séquence Finder (émulée) |

Restrictions voulues et documentées : `COPY` refusé (403), formats limités à une liste, fichiers techniques refusés (`.DS_Store`, `Thumbs.db`, `~$…`), création de dossier réservée aux gestionnaires, et le fichier déposé `nom.ext` est republié sous `RÉFÉRENCE - nom.ext`.

**Conformité litmus.** Telle quelle, la suite donne 45 réussites, 25 échecs et 34 tests sautés sur 104, mais ce chiffre est dominé par un faux négatif : litmus dépose des fichiers sans extension, que le produit refuse volontairement. Derrière un mandataire qui ajoute `.txt` : `basic` 14 sur 16, `copymove` 7 sur 13, `props` 20 sur 30, `locks` 19 réussites et 13 échecs, `http` 4 sur 4 (mesuré sans ce mandataire). Sur les 31 échecs restants, 17 sont des restrictions voulues ou des artefacts d'essai, 13 des écarts à la norme sans effet connu, 1 un défaut (E-03).

### 4.2 Lecteur des courriers (`/webdav/aite_courrier`)

- Lire, déposer (version 1 puis 2), renommer et supprimer une pièce fonctionnent avec les trois clients, pour les pièces dont le nom ne contient que des caractères d'Europe de l'Ouest.
- **Cloisonnement correct** : pour sept profils, la liste des courriers vue par WebDAV est exactement celle de l'application (97 courriers, aucune fuite, aucun manque). Un courrier confidentiel répond 404 à un non-destinataire, sur tous les verbes.
- Droits d'écriture corrects par profil (403). Courrier archivé et pièce finalisée réellement figés (423).
- 49 Mo accepté et relu à l'identique, 51 Mo refusé.

### 4.3 Authentification

- Mot de passe ou **clé d'API Odoo** ; un compte à double authentification entre par sa clé.
- Cache des vérifications réussies : 0,02 s par requête contre 0,4 s sur `main`. Listage complet par rclone : 5 s contre 44 s.
- Aucun contournement trouvé. Aucun mot de passe ni clé en clair dans les journaux. Le blocage standard d'Odoo après une série d'échecs joue (60 s).
- **Aucun document que l'application refuse à un compte n'a pu être lu ni listé par WebDAV** (neuf documents essayés avec un compte qui n'y a pas droit : 404 partout). Les liens de partage externe, eux, laissent passer (S-07).

### 4.4 Tests automatisés rejoués

| Ligne | Tests exécutés | Échecs | Chiffre affiché par le script du dépôt |
|---|---|---|---|
| `main` | 237 | 0 | 303 |
| Tests du courrier | 254 | 0 | 322 |
| **Branche récente** | **263** | **0** (deux exécutions) | 333 |
| Ma branche | 152 | 2 avec la méthode du dépôt, 0 dans les conditions de septembre | 198 |

Le script `docs/recette/run_tests.sh` compte deux entrées techniques par classe de test en plus des tests : les totaux déclarés dans la documentation (302, 322, 342, 349) sont donc gonflés, et 302 est périmé. Les deux échecs de ma branche viennent d'une dépendance de test non déclarée (`pypdf`) et d'un test qui n'est pas isolé du jeu de démonstration. Ne pas installer `pypdf` sur un serveur pour autant : une version récente supprime le filigrane des partages (S-08).

Le scénario autonome du projet, `docs/recette/test_webdav.py`, donne sur la branche récente 67 contrôles réussis, 0 échec, 1 ignoré (sur `main` : 65, 2, 1).

---

## 5. Défauts confirmés

Chaque défaut a été reproduit par exécution, en général deux fois sur la branche récente et une ou deux fois sur les autres lignes citées. « Trois lignes » signifie `main`, branche récente et ma branche. *Exceptions (ajouts du 28 décembre) :* S-07, S-08, S-09, S-10, S-11 et U-02 ont été essayés sur la branche récente seulement ; pour les autres lignes, la conclusion vient de la comparaison des fichiers de droits et du code (identiques). Le constat n° 14 est en partie lu dans le code. Gravité : **B** bloquant, **M** majeur, **m** mineur ; quand les campagnes divergeaient d'un cran, elle relève de mon arbitrage (E-03, E-10, B-03, C-01, C-08). Dans les commandes, `$ECM` vaut `http://HÔTE/webdav/aite_ecm`, `$COUR` vaut `http://HÔTE/webdav/aite_courrier`, `-u` porte un compte et son mot de passe.

### 5.1 Lecteur ECM — fichiers perdus, mélangés ou altérés

| N° | Gr. | Lignes | Ce que voit l'utilisateur | Reproduction |
|---|---|---|---|---|
| **E-01** | M | branche récente, ma branche (pas `main`) | Il dépose `Rapport.pdf` puis `Rapport.docx` dans le même dossier : il ne reste qu'un fichier, les deux noms ouvrent le Word. Le PDF n'est plus que la version 1 dans l'historique. Même effet quand LibreOffice exporte un PDF à côté du document. | `curl -u … -T Rapport.pdf $ECM/D/Rapport.pdf` (201) puis `curl -u … -T Rapport.docx $ECM/D/Rapport.docx` (204 au lieu de 201) |
| **E-02** | M | trois lignes | Il copie un fichier dans son propre dossier (Windows en français nomme la copie `… - Copie.docx` ; geste rejoué par requêtes, pas sur un poste) : aucune copie n'est créée, le contenu devient une version de l'original. S'il supprime « la copie », **l'original part à la corbeille**. Cause : tout nom qui commence par `DOC-n - ` désigne le document n. | `curl -u … -T x.docx "$ECM/D/DOC-2026-01654 - Rapport - Copie.docx"` (204), puis `DELETE` de ce nom (204) |
| **E-03** | M | trois lignes | « Déplacer et remplacer » répond par un succès sans rien remplacer : la cible garde son ancien contenu et un document fantôme `DOC-n - DOC-m - titre` apparaît. L'en-tête `Overwrite` est ignoré. | `MOVE` avec `Destination:` sur un nom existant et `Overwrite: T` → 201 |
| **E-04** | M | branche récente, `main` (ma branche répond 415 pour un texte, mais garde le 413 pour un binaire) | Un script d'intégration écrit avec `curl --data-binary` ou `urllib` dépose un fichier texte : succès annoncé, **fichier vide enregistré**. Pour un fichier binaire, erreur 413 « trop volumineux » sans rapport avec la cause. Les lecteurs réseau et rclone ne sont pas touchés. | `curl -u … -X PUT --data-binary @note.txt $ECM/D/note.txt` → 201, 0 octet relu |
| **E-05** | M | trois lignes | Un document sous **gel juridique** reçoit quand même une nouvelle version par WebDAV (204), alors que l'application refuse et que le README annonce 423. Renommage, déplacement et suppression sont bien refusés. Le trou est dans le modèle, et plus large que l'écriture d'une version : la garde de `write()` se lève côté client (clé de contexte `records_bypass`, ou écriture de `legal_hold_active`/`legal_hold_ids`, ou `force_unlink`), et rien ne contrôle le gel à la création, à l'écriture ni à la suppression d'une version. | Poser un gel (`aite.ecm.legal.hold`, `action_activate`), puis `PUT` sur le document ; ou écrire `legal_hold_active=False` par l'API |
| **E-06** | M | trois lignes | Une image JPEG ou PNG de plus de 1920 px est **réduite et recompressée** au dépôt : l'original est perdu, la taille annoncée est fausse, et le contrôle d'intégrité de l'archivage la classe « contenu modifié hors ECM ». Les TIFF ne sont pas touchés. Même effet côté courrier. | Déposer un PNG de 3000 × 2000, comparer l'empreinte du fichier relu |
| **E-07** | M | branche récente (variantes sur les deux autres) | Un outil de synchronisation ne reconnaît pas ses fichiers, puisque le serveur les republie sous un autre nom. `rclone sync` rejoué sans rien changer : la deuxième passe renvoie tout, puis **met tous les documents à la corbeille**, en annonçant un succès. `rclone copy` rejoué empile des versions identiques. | `rclone sync dossier :webdav:D`, deux fois de suite sans rien changer |
| **E-08** | m | branche récente seulement (régression) | Deux enregistrements au même instant sur le même document : l'un réussit, l'autre reçoit une erreur 500. Rien n'est perdu. `main` et ma branche absorbent le conflit. | 2 `PUT` simultanés sur le même document |
| **E-09** | m | trois lignes | Un client qui dépose en deux temps (fichier vide, puis contenu), comme le font l'Explorateur et le Finder d'après la littérature, laisse une version 1 de 0 octet et un avertissement « contenu identique » qui cite les références d'autres documents vides. Sur `main`, le second envoi crée un second document. davfs2 et rclone ne sont pas concernés. | Séquence de dépôt de l'Explorateur |
| **E-10** | m | trois lignes | Enregistrer par « supprimer puis réécrire » envoie l'original et son historique à la corbeille et crée un document neuf. Un `PUT` à l'adresse d'un document mis à la corbeille crée un doublon titré `DOC-… - titre`. | `DELETE` puis `PUT` du même nom publié |
| **E-11** | m | trois lignes | Noms abîmés : `30%acompte` (pourcentage suivi de deux caractères hexadécimaux) est altéré ; au renommage, un point-virgule non encodé (cas de rclone) coupe le nom ; changer l'extension en renommant est accepté sans effet. Un dossier dont le nom contient « : » ou « ? », ou finit par un point, est créé mais reste introuvable sous ce nom : rclone n'y dépose rien et ajoute un dossier à chaque essai. | `PUT` de `30%25acompte.pdf` ; `MKCOL` de `Projet : phase 3` |
| **E-12** | m | `main`, ma branche (corrigé sur la branche récente) | Chaque dépôt refusé laisse un document actif sans version dans la GED. | `PUT` de `Thumbs.db` → 409, puis chercher les documents sans version |
| **E-13** | M pour rclone | branche récente (systématique sur `main` et ma branche, § 5.7) | Deux créations simultanées du même dossier réussissent toutes les deux et donnent deux dossiers de même nom. rclone, qui travaille en parallèle par défaut, en a produit dans 4 copies sur 5. De même, huit dépôts simultanés d'un même nom neuf créent huit documents homonymes (branche récente et `main`). | `rclone copy` d'une arborescence vers un dossier neuf |

### 5.2 Lecteur ECM — compatibilité avec les postes de travail

| N° | Gr. | Lignes | Constat | Niveau de preuve |
|---|---|---|---|---|
| **B-01** | B pour Word | toutes (hors code serveur) | Microsoft 365 bloque par défaut l'invite d'authentification « Basic », la seule que propose le serveur, en HTTP comme en HTTPS. Word convertit un chemin de lecteur réseau en adresse web et se heurte au même blocage. Remède côté poste : la stratégie *Allow specified hosts to show Basic Authentication prompts to Office apps*. | Constat du projet sur poste Windows (CHANGELOG 18.0.2.1.12) ; blocage par défaut et stratégie confirmés par la documentation Microsoft ; **efficacité du remède non vérifiée, ni par le projet ni ici** |
| **B-02** | M | trois lignes | L'enregistrement par fichier temporaire puis renommage est refusé (`PUT ~WRD0001.tmp` → 403, puis `MOVE` → 404) alors que le README le dit pris en charge. Avec un lecteur davfs2, `sed -i` et `rsync` échouent aussi, pour une autre raison : verrouiller un nom libre ne crée rien, et le renommage qui suit ne trouve pas le fichier (branche récente). Avec des noms que le filtre laisse passer, l'original part à la corbeille et un document sans historique le remplace. | Reproduit. La voie que prend le vrai Word (temporaire ou écriture directe) n'est pas décidable ici |
| **B-03** | M | trois lignes | Les noms accentués envoyés en forme décomposée, comme le fait macOS d'après la littérature, ne sont pas reconnus : les quatre dossiers de démonstration accentués répondent 404. | Émulé ; à confirmer sur un Mac |
| **B-04** | m | trois lignes | Verrou : le jeton ne compte pas (verrou porté par le compte), la durée annoncée au client n'est pas celle appliquée (réservation de 48 h), un collègue qui tente de supprimer reçoit « accès refusé » au lieu de « verrouillé », un gestionnaire peut renommer et supprimer un document verrouillé par un autre. | Reproduit |
| **B-05** | m | trois lignes | `UNLOCK` répond 500 si un gel juridique a été posé pendant la réservation, qui reste alors posée. | Reproduit |
| **B-06** | m | trois lignes | Dès qu'une seconde langue est active, l'arborescence diffère selon la langue du compte (les noms de dossiers sont traduisibles). | Reproduit |
| **B-07** | m | trois lignes | Dossier parent absent : 404 au lieu de 409. rclone échoue alors par intermittence sur une arborescence à plusieurs niveaux (vu sur la branche récente) ; ses reprises automatiques le rattrapent en général. | Reproduit |
| **B-08** | m | trois lignes | Lectures, renommages, reclassements et opérations sur les dossiers ne laissent aucune trace au journal d'audit, contrairement au README. | Reproduit |

Écarts à la norme sans effet constaté : `Range`, `If-Match` et `If-None-Match` ignorés, `Depth: infinity` traité comme 1, `PROPPATCH` acquitté sans rien conserver (les dates posées par Windows ne sont pas gardées), aucune différence de casse tolérée.

Autres constats mineurs, reproduits sur la branche récente : un document finalisé peut encore être renommé ou reclassé, comme dans l'application mais contrairement au README ; après un renommage, l'ancienne adresse désigne toujours le document, et la supprimer met le document renommé à la corbeille ; un vrai dossier nommé « Sans classement » n'affiche jamais son contenu ; un document restauré de la corbeille n'apparaît plus si son dossier a été supprimé entre-temps ; supprimer un dossier révèle s'il contient des documents cachés (409 au lieu de 403) ; un envoi de 99 Mo occupe environ 400 Mo de mémoire sur le serveur.

### 5.3 Lecteur des courriers

| N° | Gr. | Lignes | Ce que voit l'utilisateur | Reproduction |
|---|---|---|---|---|
| **C-01** | B | trois lignes | Une pièce dont le nom contient un tiret long, une apostrophe typographique, « œ » ou « € » **apparaît dans la liste mais ne s'ouvre ni ne se copie** : la connexion est coupée. Cela concerne environ quatre pièces de démonstration sur dix (55 sur 130 lues), et le nom que l'assistant de réponse donne à ses pièces (« Réponse — … »). Cause : l'en-tête `Content-Disposition` est construit avec le nom brut (`controllers/webdav.py:204`). Une correction d'une ligne, essayée sur une copie privée, rend lisibles les quatre noms testés. | `curl -u … "$COUR/COUR-2026-0003/Mise%20en%20demeure%20%E2%80%94%20facture%20N-2025-6874.pdf"` → réponse vide |
| **C-02** | M | trois lignes | Le verrou est factice (la documentation du module le dit « consultatif ») : deux agents verrouillent la même pièce, chacun croit la tenir, le dernier enregistrement remplace l'autre sans avertissement. Le serveur annonce pourtant la classe WebDAV 2. | `LOCK` par A (200), `LOCK` par B (200), `PUT` par B (204) |
| **C-03** | M | trois lignes | Deux enregistrements qui se chevauchent sur la même pièce reçoivent tous deux un succès, **un seul est enregistré**, sans trace. Sur la branche récente, il suffit qu'un collègue enregistre pendant un envoi lent (perdu deux fois sur deux). | Deux `PUT` simultanés sur la même pièce → 204 et 204, une seule version créée |
| **C-04** | M | trois lignes (sur ma branche, le double ECM garde les versions) | Supprimer une pièce depuis le lecteur la détruit avec tout son historique : pas de corbeille, aucune ligne d'audit sur la pièce, rien à restaurer. Un logiciel qui enregistre en supprimant puis en réécrivant (vu avec davfs2 et `sed -i`) efface donc l'historique sans le dire. Renommer ne laisse pas de trace non plus. La documentation promet que « chaque opération réseau est journalisée ». | `DELETE` d'une pièce (204), puis chercher la ligne d'audit |
| **C-05** | M | trois lignes | Sur un courrier **rejeté** ou à l'étape **Signature**, un agent peut encore remplacer, ajouter, renommer ou supprimer une pièce. Le courrier archivé et la pièce finalisée sont, eux, bien figés. | `PUT` puis `DELETE` sur une pièce d'un courrier rejeté |
| **C-06** | M | branche récente, `main` | Même défaut que E-04 : un dépôt typé formulaire enregistre une pièce vide avec un succès. | `curl -X PUT --data-binary` |
| **C-07** | m | trois lignes | Les fichiers de travail (`~$nom.docx` de Word, `._nom.pdf` de macOS) deviennent de vraies pièces du courrier. | `PUT` de `~$x.docx` → 201 |
| **C-08** | m | trois lignes | Renommer vers un nom déjà pris donne deux pièces de même nom, dont une masquée ; un nom contenant « / » rend la pièce inatteignable. | `MOVE` sur un nom existant → 201 |
| **C-09** | m | trois lignes | Chaque dépôt refusé laisse un document ECM vide à la corbeille et deux lignes d'audit. | `PUT` d'un format refusé |
| **C-10** | m | trois lignes | Ni `ETag`, ni lecture partielle, ni détection de conflit. | — |
| **C-11** | m | `main` seulement | `HEAD` annonce une taille de 0 octet. | `curl -I` |

### 5.4 Confidentialité et droits

| N° | Gr. | Lignes | Constat |
|---|---|---|---|
| **S-07** | **B** | trois lignes ; hors WebDAV (essayé sur la branche récente, mêmes droits sur les deux autres) | **Les liens de partage externe n'ont aucune règle d'accès.** Tout compte doté d'un rôle AITE (jusqu'au simple agent) peut les lire tous par l'API standard d'Odoo, puis télécharger sans mot de passe des documents qui lui sont refusés. Avec le compte `demo.agent1` : 30 liens lus, 12 vers des documents confidentiels refusés, 8 téléchargés (certificats médicaux, contrats de travail, pièce d'identité), filigrane compris. Il peut aussi rouvrir un lien expiré et en retirer le filigrane. En revanche, créer un lien sur un document refusé est bien bloqué. Déjà signalé en septembre (état des lieux, § 9, n° 4). |
| **S-01** | M | trois lignes | Le lecteur ECM liste, sous `Courrier/<année>/`, un dossier au nom de la **référence d'un courrier confidentiel**, et l'application (ECM › Plan de classement, onglet Description) en donne **l'objet** à tous les rôles. Les pièces ne sont ni listées ni lisibles. |
| **S-02** | M | trois lignes ; hors WebDAV | À chaque étape du circuit, tous les membres du rôle de l'étape reçoivent une activité dont la note cite **l'objet du courrier**, y compris ceux à qui la fiche est refusée. Cinq courriers de démonstration sont déjà dans ce cas sur la branche récente. |
| **S-03** | M | trois lignes | Les rôles Assistant, Comptabilité, Signataire et Archiviste, en lecture seule sur les pièces de courrier, **remplacent le fichier d'une pièce** en écrivant sur son double ECM (204), sans ligne au journal du courrier et hors liste des formats admis (un `.zip` passe). Le rôle Audit est bien refusé ; une pièce finalisée est protégée. |
| **S-04** | m | trois lignes | La détection de doublons révèle, à qui dépose le même contenu, la référence d'un document qu'il n'a pas le droit de voir. |
| **S-05** | m | trois lignes | Quand un administrateur système connecte le lecteur avec son mot de passe, l'adresse publique du site (`web.base.url`) est réécrite avec l'adresse qu'il a utilisée. |
| **S-06** | m | trois lignes | Un compte portail est accepté par WebDAV (la documentation annonce un refus) et voit la liste des références de ses propres courriers, sans pouvoir lire de pièce. |
| **S-08** | m ; M avec `pypdf` 7 | trois lignes (même code) ; hors WebDAV | Quand le filigrane d'un partage ne peut pas être posé, **le document part sans filigrane**, avec une simple ligne au journal, même s'il est confidentiel. C'est le cas d'un PDF protégé par un mot de passe à l'ouverture ou abîmé, et de tous les PDF si `pypdf` 7 est installé sur le serveur (mesuré avec 7.4.2). Avec les bibliothèques qu'installe Odoo 18, un PDF ordinaire est bien filigrané. |
| **S-09** | M | trois lignes ; hors WebDAV | **Les deux historiques de circuit sont sans règle d'accès**, ainsi que le journal de preuve (`aite.ecm.seal`). Documents et dossiers (`aite.workflow.history`) : un agent en lit 47 lignes sur 47, aucune sur un document refusé. Courriers (`aite.courrier.step.history`) : 501 sur 501, dont 28 sur 8 courriers refusés à l'agent — référence, étape, personnes et, pour 18 d'entre elles, commentaires. |
| **S-10** | **B** | trois lignes (code identique) ; hors WebDAV ; trouvé le 28/12, non recoupé par un tiers | **Les versions de document ne sont pas immuables.** Un compte doté d'un rôle AITE réécrit, par l'API standard, le champ `attachment_id` d'une version (ECM ou courrier) ou le contenu de sa pièce jointe Odoo : il lit alors n'importe quel fichier de la base, y compris celui d'un document qui lui est refusé, et remplace le fichier d'une version existante — même sur un document finalisé ou sous gel juridique — sans nouveau numéro de version ni ligne d'audit (seul reste le nom du dernier modificateur). Le contrôle d'intégrité signale après coup une version **scellée** altérée (bouton de la fiche ; tâche hebdomadaire), mais **pas** les versions issues d'un courrier : leur double ECM n'a pas d'empreinte `sha256` (219 sur 636 dans la démonstration), car `_ecm_sync` ne la recopie pas (`aite_courrier_ecm/models/aite_courrier_document.py:103`). Correctifs : droit d'écriture **et de création** retiré des deux `ir.model.access.csv`, création de la version en `sudo()` dans les deux `add_version`, `write()` limité à `comment` hors `sudo()`, interdiction de modifier la pièce jointe déjà rattachée (`ir.attachment`), champs de liaison (`latest_version_id`, `courrier_piece_id`, `ecm_document_id`) refusés à l'écriture et à la création, `action_reprocess_ocr` en `sudo()` (sinon plus aucun PDF/image ne se dépose dans un courrier), et `_ecm_sync` qui calcule l'empreinte. Mode opératoire détaillé : note privée remise au responsable, hors dépôt. |
| **S-11** | **B** | trois lignes (droits identiques) ; hors WebDAV ; trouvé le 28/12 | **Les dossiers métier n'ont aucune règle de visibilité.** Seule existe la règle multi-société, présente depuis le premier commit et déjà décrite comme insuffisante (état des lieux de septembre, § 4.3). Tout compte doté d'un rôle AITE lit les 40 dossiers de démonstration sur 40, dont 20 « Dossier du personnel » (matricule, date d'embauche, poste) ; `demo.agent1`, non responsable de 17 d'entre eux, a pu en modifier un (écriture acceptée). Correctif : une règle de lecture (et d'écriture) sur `aite.ecm.dossier`, selon la décision du responsable. Classé « partiel » à tort par la revérification initiale du § 5.9. |

### 5.5 Authentification (branche récente)

| N° | Gr. | Constat |
|---|---|---|
| **A-01** | m | Un mot de passe changé, une clé d'API supprimée ou expirée restent acceptés jusqu'à 300 s (mesuré : 297 s). Avec plusieurs processus, l'acceptation est intermittente. Après activation de la double authentification, le mot de passe seul passe encore 300 s. Annoncé par la fiche avant-vente, mais contraire à la spécification marquée « livrée ». |
| **A-02** | m | Un accès par clé d'API ou servi par le cache ne laisse aucune trace d'identité (journal, dernière connexion). Le compteur d'échecs d'Odoo n'est plus remis à zéro par les accès réussis. |
| **A-03** | m | La durée du cache n'est pas réglable. Une clé d'API vaut pour tout Odoo, pas seulement pour WebDAV, et dure trois mois au plus pour un utilisateur ordinaire. |

Sur `main` et sur ma branche, la clé d'API que la documentation recommande est refusée : un compte à double authentification n'a aucun accès WebDAV, et chaque requête coûte 0,4 s.

### 5.6 Installation, documentation, outillage

| N° | Gr. | Lignes | Constat |
|---|---|---|---|
| **I-01** | M | trois lignes | Après une installation neuve, le compte `admin` n'a **aucun rôle AITE** : menus Courrier et ECM invisibles, WebDAV refusé dès le listage (403, ou 500 sur ma branche). Aucun document ne dit d'attribuer un rôle, et le test du guide utilise `admin`. |
| **I-02** | M | branche récente | La commande d'installation du guide inclut `aite_courrier_sign_oca`, qui dépend d'un module absent du dépôt : arrêt en erreur, rien d'installé, page de connexion en erreur 500 jusqu'à relancer sans ce module. Le paquet `.zip` que décrit le guide n'existe dans aucune branche. |
| **I-03** | m | trois lignes | « Un seul module suffit » (`aite_ecm`) installe 17 modules, sans `aite_ecm_webdav` : le lecteur des courriers répond, le lecteur ECM répond 404. |
| **I-04** | m | branche récente, `main` | Sur un serveur à plusieurs bases sans `db_name`, WebDAV répond 404 et non le 401 annoncé, soit le symptôme que le dépannage attribue à « module non installé ». |
| **I-05** | M pour une base de démonstration | branche récente, `main` | Le générateur du jeu de démonstration, lancé par sa tâche planifiée, **ne se termine jamais** : il tente de désactiver sa propre tâche, Odoo refuse, le dernier lot est annulé et rejoué toutes les deux minutes (jeu bloqué vers 120 courriers sur 150). Le script du README et le bouton « Tout générer maintenant » aboutissent, mais la tâche planifiée reste active et continue d'échouer. |
| **I-06** | m | branche récente | Chiffres de la documentation faux : 302 tests annoncés (263 réels), « 34 réussis » attendus par le tutoriel WebDAV (67 obtenus, 44 sur base neuve). |
| **I-07** | m | branche récente, `main` | `uat_interfaces.py` échoue à tort dès la deuxième exécution sur une même base (corrigé sur la branche des tests du courrier seulement). `test_webdav.py` laisse un document archivé par exécution. |
| **I-08** | m | branche récente | La commande de mise à jour « toute la suite » ne met à niveau que 8 modules sur 24 (sans conséquence visible aujourd'hui). |
| **I-09** | m | branche récente | Le `Caddyfile` d'exemple envoie `/websocket` vers un port qui n'existe pas sur un Odoo Windows. Sans effet sur WebDAV. Mesuré sur Linux, non vu sur Windows. |

Relevé à la lecture de l'historique, non rejoué : du 24 septembre au 6 octobre, l'écran Paramètres plantait pour toutes les applications sans qu'aucun test le voie, alors qu'une campagne « 342 tests, 0 échec » était déclarée le 25 septembre. C'est corrigé depuis : j'ai vérifié que l'écran s'ouvre. Les parcours de recette par navigateur (créer, valider, signer) n'ont pas été rejoués sur le code de la branche récente : leurs résultats versionnés datent du 16 septembre. Seule une tournée des écrans en lecture a été faite (§ 5.8).

### 5.7 Ce que `main` et ma branche ont en plus comme défauts

| Défaut | `main` | Ma branche | Branche récente |
|---|---|---|---|
| Un fichier déposé est introuvable sous le nom déposé ; chaque enregistrement crée un doublon | oui (**bloquant**) | non | non |
| `HEAD` annonce 0 octet (Word ouvre une fenêtre vide, d'après le projet) | oui | non | non |
| Verrou sur un nom encore libre refusé (404) : aucun fichier ne peut être créé depuis un lecteur monté | oui | oui | non |
| Dossiers sans date de modification (l'Explorateur Windows refuse de les ouvrir, d'après le projet) | oui | oui | non |
| Dossiers ni renommables ni supprimables ; un dossier homonyme créé à chaque `MKCOL` | oui | oui | non |
| Clé d'API refusée ; 0,4 s par requête | oui | oui | non |
| Erreur 500 au lieu de 403 pour un compte sans rôle ou en lecture seule | non | oui | non |
| L'ancien nom d'un fichier renommé absorbe un nouveau fichier | non | oui | non |
| Refus (415) d'un dépôt dont le contenu a été perdu en route | absent | **présent** | absent |

### 5.8 Écrans de l'application (hors WebDAV)

J'ai ouvert dans un navigateur, sur la branche récente, toutes les entrées des menus Courrier et ECM, puis la première fiche de chaque liste et ses onglets : 32 entrées avec un compte qui a tous les rôles, 26 avec un simple agent. Une première tournée, le 27 décembre, s'était faite sur un jeu incomplet, sans partages ni dossiers métier (défaut I-05) ; celle-ci a été refaite le 28 sur le jeu complet. Deux écrans ne fonctionnent pas. C'est une tournée en lecture : aucun formulaire n'a été rempli.

| N° | Gr. | Lignes | Constat |
|---|---|---|---|
| **U-01** | M | trois lignes | Le menu **ECM › Preuve et archivage › Vérifier l'intégrité** est refusé à tout le monde, archiviste, auditeur et administrateur AITE compris (« No group currently allows this operation »). L'action est rattachée au journal de preuve, que personne n'a le droit de modifier. Le contrôle global de la chaîne de preuve n'est donc pas accessible depuis l'interface. Le bouton du même nom sur la fiche d'un document fonctionne. Déclarer sur l'action les groupes du menu — **archiviste, manager et administrateur** (pas « audit » : l'auditeur ne voit pas le menu) — suffit à le rétablir (essayé sur une copie). Défaut voisin : deux enregistrements simultanés rompent la chaîne de preuve, et l'écran rétabli affiche alors de fausses anomalies « chaînage rompu » (14 dans la démonstration) ; sérialiser `seal()`. |
| **U-02** | M | branche récente (mêmes droits sur les deux autres) | Pour un agent, **ECM › Documents › Partages externes** s'ouvre sur une erreur d'accès dès qu'un seul lien porte sur un document qu'il ne peut pas voir. La règle d'accès qui corrige S-07 répare aussi cet écran (essayé sur une copie). |

### 5.9 Constats de septembre hors WebDAV

L'état des lieux de septembre listait 22 constats (§ 9). Ceux qui pouvaient l'être simplement ont été revérifiés le 28 décembre sur la branche récente (le n° 3 est un constat WebDAV, repris ici) :

| N° | Sujet | État sur la branche récente |
|---|---|---|
| 3 | Clés d'API et double authentification en WebDAV | fermé (§ 4.3) |
| 4 | Partages externes | **ouvert** : S-07 (bloquant), S-08 (mineur ; majeur avec `pypdf` 7) ; la « consultation seule » reste sans effet réel — un lien en lecture seule sert le fichier entier (200, `Content-Disposition: inline`) |
| 5 | Dossiers métier et historique de circuit | **ouvert**, bloquant : aucune règle de visibilité, tout compte AITE lit les 40 dossiers, dont ceux du personnel, et un agent peut les modifier (essayé) — voir S-11 ; historique : S-09 |
| 10 | Filtre « À traiter par moi » | erreur supprimée (la recherche répond), mais le filtre a été retiré des écrans (remplacé par « En circuit — mes documents », qui montre autre chose) : à remettre dans les vues de recherche des documents et des dossiers |
| 14 | API REST | **ouvert** : clé encore acceptée dans l'adresse (`?api_key=`), en-tête CORS d'origine absent (essayés) ; détail des erreurs internes encore renvoyé (lu dans le code) |

Les constats 1, 2 et 13 sont traités ailleurs dans ce rapport ou étaient déjà fermés. **Les autres (6 à 9, 11, 12, 15 à 22) n'ont pas été revérifiés sur cette branche.**

---

## 6. Les chantiers que le projet s'est lui-même fixés

Le document `docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md` de la branche récente liste 14 chantiers WebDAV. Rapprochés des essais :

| Chantier | État d'après le projet | Ce que montrent les essais |
|---|---|---|
| F1 Enregistrement Office par fichier temporaire | à faire | confirmé (B-02) |
| F2 Verrous réels côté courrier | partiel (ECM seulement) | confirmé (C-02) |
| F3 Clé d'API, double authentification | livré | fonctionne |
| F4 Noms de fichiers côté courrier | à faire | confirmé, et plus grave que décrit (C-01) |
| F5 Socle commun aux deux contrôleurs | à faire | chaque correctif reste à faire deux fois |
| F6 Cache d'authentification | livré | fonctionne ; révocation différée de 300 s (A-01) |
| F7 `ETag`, `If-Match`, `Range` | à faire | confirmé (C-10) |
| F8 Volumétrie de la racine des courriers | à faire | non mesuré ici |
| F9 Suppression → archivage côté courrier | à faire | confirmé (C-04) |
| F10 à F14 | à faire ou partiel | F12 (documentation) confirmé en plusieurs points ; F14 (aide au montage) non vérifiable ici |

**Non listés par le projet et trouvés ici** : E-01, E-02, E-03, E-04, E-05, E-06, E-07, E-08, E-13, B-03, C-03, C-05, S-01, S-02, S-03, S-10, S-11, U-01, U-02 ; ainsi que S-07 à S-09, déjà signalés dans l'état des lieux de septembre.

---

## 7. Ordre de travail recommandé

1. **Réunir le code.** Avancer `main` sur la branche récente (aucun conflit), y fusionner les 17 tests réseau du courrier (aucun conflit, ils passent), puis reporter à la main le refus 415 et le champ en double de ma branche. Ne pas fusionner ma branche.
2. **Corriger ce qui perd ou expose des données**, dans cet ordre (ces défauts se corrigent dans les modèles, hors WebDAV, sauf indication) :
   - **S-07**, la seule fuite directe de contenu : des règles d'accès sur les partages, mais elles ne suffisent pas seules — il faut aussi refuser de changer `document_id`/`token` d'un lien hors `sudo()` et ajouter une règle globale de société (répare U-02) ;
   - **S-11** : une règle de visibilité sur les dossiers métier (dossiers du personnel ouverts à tout agent) ;
   - **S-08** : non pas une règle d'accès mais la fonction qui pose le filigrane — refuser de servir le fichier quand le filigrane échoue, et l'imposer aussi à la modification d'un partage ;
   - **S-10** : versions immuables (droits retirés, création en `sudo()`, pièce jointe protégée, OCR en `sudo()`, empreinte des versions de courrier) ;
   - **S-09** : règles d'accès sur les deux historiques de circuit et le journal de preuve ;
   - **S-01, S-02, S-03, E-05** (confidentialité, gel juridique) : règle sur `aite.ecm.folder`, objet non recopié, contrôle du droit réel d'écriture, dérogations de gel réservées à `sudo()` ;
   - **C-01**, une ligne à corriger, quatre pièces sur dix concernées ;
   - la façon dont le lecteur ECM nomme et retrouve les fichiers (E-01, E-02), puis le remplacement au déplacement (E-03) ; **E-07** (synchronisation destructrice) attend la décision sur le nom des fichiers ;
   - E-04 et C-06 (report du 415, à compléter pour les fichiers binaires) ;
   - C-03 puis C-02 et C-04 (enregistrements perdus, verrou, suppression) ; C-05 (écriture sur un courrier rejeté ou en signature) ;
   - E-06 (images recompressées), E-08 et E-13 (opérations simultanées), B-03 (noms accentués macOS) ;
   - U-01, hors WebDAV, mais la preuve d'intégrité est un argument du produit (et sérialiser `seal()`).
3. **Faire la recette sur de vrais postes** avant de déclarer quoi que ce soit « ok » pour la bureautique : Windows 11 avec Microsoft 365 (avec et sans le réglage par poste), une version d'Office sous licence en volume, un Mac. Le scénario existe (`docs/recette/SCENARIO_WEBDAV.md`, 50 étapes et 13 lignes de bilan, aucune cochée). C'est cette recette qui dira si B-02 est bloquant.
4. **Décider de la stratégie pour Word** si le réglage par poste n'est pas acceptable chez les clients : c'est une décision de produit, pas une correction.
5. **Remettre l'installation d'aplomb** : I-01, I-02, I-03, I-05.

---

## 8. Reproduire

```bash
# Parcours de base (branche récente) : 200, 207, 201 puis contenu identique, 200, 423 pour le collègue
curl -i -X OPTIONS -u A:mdp $ECM/
curl -X PROPFIND -H 'Depth: 1' -u A:mdp $ECM/
curl -u A:mdp -T note.txt $ECM/Dossier/note.txt && curl -u A:mdp $ECM/Dossier/note.txt
curl -u A:mdp -X LOCK -H 'Content-Type: text/xml' --data-binary @lockinfo.xml $ECM/Dossier/note.txt
curl -u B:mdp -T autre.txt $ECM/Dossier/note.txt          # 423
```

Suites du dépôt : `bash docs/recette/run_tests.sh` (tests Odoo), `python3 docs/recette/test_webdav.py` (scénario autonome, deux racines). Le détail de chaque essai, avec la commande et la réponse, figure dans l'annexe [`ETAT_WEBDAV_2026-12-27_ANNEXE.md`](ETAT_WEBDAV_2026-12-27_ANNEXE.md), **sauf les ajouts du 28 décembre** (S-07 à S-11, U-01, U-02 et le § 5.9), dont le relevé n'y est pas repris.

---

## 9. Sources extérieures

- Microsoft Learn, « Basic authentication sign-in prompts are blocked by default in Microsoft 365 Apps » : <https://learn.microsoft.com/DeployOffice/security/basic-authentication-prompts-blocked>. La page n'a pas pu être ouverte d'ici (le réseau de la session ne l'atteint pas). Les points repris viennent des extraits donnés par des recherches web du 27 décembre : blocage par défaut, stratégie d'exception, versions d'Office sous licence en volume (LTSC 2021, 2019) non concernées.
- Le nom de la valeur de registre `basichostallowlist` est recoupé par un index public des stratégies Office : <https://gpedit.tplant.com.au/en-us/policy/office16.Office.Microsoft.Policies.Windows/L_BasicAuthPromptBehavior/>. Le numéro de version « 2311 » ne vient que de la documentation du projet.
- Des messages de forum, vus dans les mêmes extraits, disent que ce réglage ne suffit pas toujours, ou qu'il permet d'ouvrir sans pouvoir enregistrer. C'est une raison de plus de l'essayer sur un vrai poste.

---

## 10. Rectificatif sur mes documents de septembre

Le dossier de recette du 9 septembre (`docs/uat/DOSSIER_UAT.md`) annonçait un « parcours bureautique complet, validé de bout en bout », en le décrivant comme un dépôt « depuis l'explorateur Windows » et une « ouverture dans Word ». **Ces essais avaient été faits avec `curl`, pas avec un poste Windows ni avec Word.** L'état des lieux (`docs/audit/ETAT_DES_LIEUX_2026-09-08.md`) en avait tiré « WebDAV ECM : opérationnel, testé » et classé « fermé » le constat « WebDAV non prêt pour Word/Excel/Finder ».

Ces conclusions étaient fausses pour un poste réel :

- les essais menés ensuite par le projet sur un poste Windows ont rencontré cinq échecs successifs (dossiers qui ne s'ouvrent pas, création de fichier impossible, fenêtre Word vide, bouton « Ouvrir dans Office » en erreur, dossier impossible à nommer), puis le blocage par Microsoft 365 ;
- ma branche de septembre porte encore trois de ces causes (dossiers sans date, verrou sur un nom libre refusé, dossiers non renommables) : elle ne passerait pas la création d'un fichier depuis l'Explorateur ;
- l'un de mes correctifs de septembre (`cd2cfc8`) a introduit le défaut E-01 sur ma branche ; la branche récente l'a introduit de son côté (`157bdf0`) ;
- le refus des fichiers temporaires, que je présentais comme une prise en charge, est précisément ce qui empêche l'enregistrement par fichier temporaire (B-02).

Les deux documents portent désormais un bandeau qui renvoie ici, et leurs passages en cause sont annotés.
