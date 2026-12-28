# Annexe — relevés des essais du 27 décembre 2026

*Annexe de [`ETAT_WEBDAV_2026-12-27.md`](ETAT_WEBDAV_2026-12-27.md).*

> **Nature de ce document.** Ce sont les relevés bruts des campagnes d'essais, produits par les agents qui les ont
> exécutées et conservés pour pouvoir reproduire chaque constat. Ils n'ont pas été relus ligne à ligne. Le rapport
> principal en est la synthèse, recoupée par son rédacteur avec ces relevés : **c'est lui qui fait foi** en cas de
> divergence. Vocabulaire : `LATEST` désigne
> la branche récente `claude/amazing-brown-9qymkv`, `MAIN` la branche `main`, `RECETTE` la branche
> `claude/ecm-webdav-analysis-vy4196`, `CLARKE` la branche `claude/happy-clarke-vpcctq`. Les chemins sous
> `/tmp/claude-0/…` et `/home/user/…` désignent le banc d'essai de la session, qui n'existe plus ; les ports 8171
> (MAIN), 8172 (LATEST) et 8173 (RECETTE) étaient ceux des trois serveurs du banc, les autres ceux de copies privées.
> Les mots de passe des comptes de démonstration du banc sont remplacés par `<mot de passe>`.

## 1. Correspondance avec les numéros du rapport

| Rapport | Fiches de cette annexe |
|---|---|
| E-01 | ECMDAV-01, WD-02 ; campagnes L1-D04 ; windows D02 ; clients DEF-01 |
| E-02 | windows D03 ; clients DEF-01 |
| E-03 | ECMDAV-12 ; litmus D03 ; windows D04 ; clients DEF-02 |
| E-04 | ECMDAV-02 ; campagnes L1-D03 ; windows D24 |
| E-05 | ECMDAV-04 ; constat nouveau du lot « états » (gel juridique contournable par add_version) |
| E-06 | ECMDAV-05, WDC-14 |
| E-07 | constat nouveau du lot « intégrité » (rclone sync) ; clients DEF-04 |
| E-08 | ECMDAV-20 ; clients DEF-15 |
| E-09 | ECMDAV-10 ; windows D01 |
| E-10 | clients DEF-03 ; constat nouveau du lot « états » (PUT à l'adresse d'un document en corbeille) |
| E-11 | ECMDAV-09, ECMDAV-13, ECMDAV-14, ECMDAV-23 (noms de dossiers) |
| E-13 | clients DEF-05 ; constat nouveau du lot « états » (8 PUT simultanés du même nom) |
| E-12 | constat nouveau du lot « intégrité » ; campagnes L1-D05 ; windows D21 ; clients DEF-10 |
| B-01 | windows W1-UNC-USAGE, D25 ; CHANGELOG 18.0.2.1.12 de la branche récente |
| B-02 | D01 (lot « états ») ; windows D05, D06 ; clients DEF-08 |
| B-03 | ECMDAV-23 ; windows D12 |
| B-04 | ECMDAV-06, ECMDAV-07, ECMDAV-18 ; windows D07, D08 ; litmus D10 |
| B-05 | ECMDAV-08 |
| B-06 | ECMDAV-22 |
| B-07 | litmus D06 ; constat nouveau du lot « intégrité » (complément à ECMDAV-11) |
| B-08 | ECMDAV-21, D02 (lot « états ») |
| C-01 | WDC-04 ; litmus D07 ; clients DEF-11 ; courrier D06 |
| C-02 | WDC-01, WDC-10 ; windows D09 ; courrier D02 ; campagnes L1-D13 |
| C-03 | constat nouveau du lot « états » (enregistrements simultanés) ; courrier D05 |
| C-04 | WDC-07, WDC-17 ; courrier D04 ; clients DEF-03 (côté courrier) |
| C-05 | courrier D03 |
| C-06 | WDC-03 ; courrier D08 |
| C-07 | WDC-08 ; windows D10 ; courrier D11 |
| C-08 | WDC-05, WDC-06 ; litmus D08 ; windows D11 ; courrier D07 |
| C-09 | WDC-09 ; courrier D12 |
| C-10 | courrier D16 |
| C-11 | campagnes L1-D02 ; courrier D09 |
| S-01 | WDC-12 ; courrier D01 |
| S-02 | constat nouveau du lot « confidentialité » (activités du circuit) |
| S-03 | WDC-13 |
| S-04 | constats nouveaux des lots « intégrité » et « confidentialité » (détection de doublons) |
| S-05 | AUTH-05 (lot « confidentialité ») |
| S-06 | DOC-01, ECMDAV-26 |
| A-01 | auth AUTH-01, AUTH-02 |
| A-02 | auth AUTH-03, AUTH-06 ; campagnes L1-D09 |
| A-03 | auth AUTH-07 |
| I-01 | D-17 |
| I-02 | D-02 |
| I-03 | D-06 |
| I-04 | DOC-03, D03 |
| I-05 | COORD-DEMO-CRON ; constat nouveau du lot « installation » |
| I-06 | D-05, D05 |
| I-07 | D-10 ; constat nouveau du lot « installation » |
| I-08 | D-07 |
| I-09 | D15 |
| § 5.2, autres constats | ECMDAV-19, ECMDAV-27, ECMDAV-28, WD-08 |
| S-07, S-08, S-09 | hors campagnes : essais du 28 décembre, sans relevé ici |
| U-01, U-02 | hors campagnes : tournées des écrans des 27 et 28 décembre |

## 2. Vérification contradictoire des défauts suspectés à la lecture

Verdicts possibles : CONFIRMÉ, PARTIEL, RÉFUTÉ, NON REPRODUCTIBLE ICI. Le verdict par défaut était « non confirmé ».

### 2.1 Intégrité des dépôts et des noms

Poste v-integrite (intégrité des dépôts et des noms) : les 19 prétentions du lot ont été rejouées sur trois instances PRIVÉES (LATEST :8410 base dav_v2_latest, MAIN :8411 base dav_v2_main, RECETTE :8412 base dav_v2_recette), au moins deux fois sur la ligne la plus récente, avec comparaison sha256 envoyé / servi / annoncé et relecture de l'état Odoo par XML-RPC. Résultat : 17 CONFIRMÉES, 2 PARTIELLES (images : PNG, JPEG et BMP altérés, TIFF intact), aucune réfutée en entier.
Ce qui pèse le plus pour un utilisateur : (1) ECMDAV-01 / WD-02, LATEST et RECETTE : Rapport.pdf puis Rapport.docx dans un même dossier deviennent UN document à deux versions ; les deux noms servent le dernier déposé, rclone et davfs2 annoncent un succès ; MAIN n'est pas concerné. (2) WDC-04, trois lignes : une pièce de courrier dont le nom contient un tiret long, une apostrophe typographique, « œ » ou « € » est listée mais GET et HEAD ne renvoient aucune réponse HTTP ; rclone n'a pu télécharger que 4 fichiers sur 14 ; le nom donné par l'assistant de réponse (« Réponse — … ») tombe dans ce cas. (3) ECMDAV-05 / WDC-14, trois lignes : une image PNG ou JPEG de plus de 1920 px est réduite et réencodée ; ETag, taille PROPFIND et empreinte enregistrée décrivent l'original, et le contrôle d'intégrité du SAE classe ces versions en « contenu modifié hors ECM ». (4) ECMDAV-02 / WDC-03, LATEST et MAIN : un PUT typé formulaire (curl --data-binary, urllib de Python) enregistre un fichier texte VIDE avec 201 ; RECETTE répond 415. (5) Constat nouveau : sur LATEST, « rclone sync » d'un dossier local inchangé met tous les documents à la corbeille une passe sur deux, code de sortie 0.
Corrections de périmètre par rapport aux fiches : ECMDAV-10 et le 409 d'ECMDAV-28 existent aussi sur MAIN et RECETTE ; WDC-05, 06, 08, 09 et WDC-14 existent aussi sur RECETTE ; la variante TIFF d'ECMDAV-05 / WDC-14 est fausse (TIFF de 2 pages rendu à l'octet près) ; WD-08 est un comportement déclaré par le CHANGELOG de LATEST ; RECETTE ne corrige ECMDAV-02 que pour les corps décodables (413 trompeur conservé pour un binaire).
Limites : pas d'Explorateur Windows, de Finder ni d'Office sur la machine (clients réels : rclone 1.60.1, davfs2 1.7.0, curl 8.5.0, Python) ; CLARKE non testé ; assistant de réponse non exécutable (wkhtmltopdf absent). Incident de banc : PostgreSQL a atteint max_connections de 07:07:53 à 07:08:50 ; un essai RECETTE a été invalidé (fichier renommé INVALIDE) puis rejoué deux fois, et deux requêtes MAIN sont annotées dans leurs traces.
État laissé : mes trois instances sont arrêtées, ports 8410-8419 libres, lecteur davfs2 démonté et points de montage /mnt/v2-* supprimés ; les bases dav_v2_latest, dav_v2_main, dav_v2_recette et leurs magasins de fichiers sont CONSERVÉS (non supprimés) pour relecture des preuves. Aucune requête n'a été envoyée aux serveurs partagés ; git status est vide sur /home/user/wt/latest, /home/user/wt/main et /home/user/AITE-COURRIER. Scripts : /tmp/claude-0/s/497757247712/scratchpad/live/v-integrite/scripts ; traces (83 fichiers) : /tmp/claude-0/s/497757247712/scratchpad/live/v-integrite/traces.

#### ECMDAV-01 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** La clé de repli « titre seul » ignore l'extension : un dépôt portant le titre d'un document du dossier, sous une autre extension, devient une version de ce document au lieu d'un nouveau document (LATEST ; clé équivalente sur RECETTE ; MAIN non concerné).
- **Lignes essayées.** LATEST : testé 2 fois + 2 essais de variantes + davfs2 + rclone, défaut présent ; RECETTE : testé 2 fois + 1 essai de variantes, défaut présent ; MAIN : testé 2 fois, non concerné ; CLARKE : non testé
- **Observé.** LATEST et RECETTE, résultats identiques aux deux essais : PUT Rapport.pdf -> 201 ; avant le second dépôt, PROPFIND Depth 0 et HEAD sur « Rapport.docx » répondent déjà 207 / 200 en décrivant le PDF (application/pdf, 348 octets) ; PUT Rapport.docx -> 204, ETag = sha256 du docx. État Odoo : 1 seul document (LATEST DOC-2026-01499 puis 01500 ; RECETTE DOC-2026-00340 puis 00341) portant v1 Rapport.pdf (348 o) et v2 Rapport.docx (531 o). PROPFIND Depth 1 : un seul fichier « DOC-… - Rapport.docx ». GET de Rapport.pdf, de Rapport.docx, du nom exposé et de l'ancien nom exposé en .pdf : 200 avec les octets du DOCX et le Content-Type docx. Aucun chemin WebDAV ne sert plus le PDF ; il reste en v1 dans l'historique, et sa pièce jointe relue en XML-RPC par demo.agent1 rend les octets d'origine. Variantes : ordre inverse -> même fusion ; DELETE Rapport.docx (204) met à la corbeille l'unique document qui porte les deux contenus ; un document créé dans l'application sous le titre « Contrat cadre » reçoit en v2 un PUT « Contrat cadre.pdf ». Clients réels (LATEST) : rclone copy d'un dossier contenant Rapport.pdf, .docx et .xlsx -> 3 fois « Copied (new) », code 0, 1 document à 3 versions ; davfs2 : cp des deux fichiers rc=0 (LOCK 200 puis PUT 204), le lecteur n'affiche que « DOC-2026-01534 - Rapport.docx ». Sous-affirmation confirmée (LATEST, 2 essais) : GET et HEAD d'un sous-dossier « Rapport » rendent le PDF du document homonyme du dossier parent (200 application/pdf) alors que PROPFIND le décrit comme collection ; DELETE vise bien le dossier (409, non vide). MAIN (2 essais) : PUT 201 puis 201, 2 documents, 2 fichiers listés.
- **Effet pour l'utilisateur.** L'utilisateur qui copie Rapport.pdf puis Rapport.docx dans un même dossier ne voit plus qu'un fichier et les deux noms ouvrent le dernier déposé ; le premier ne se retrouve que dans l'historique des versions de la fiche ECM, sans aucun message d'erreur.

#### ECMDAV-02 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Sur le WebDAV ECM, un PUT dont le corps est annoncé en type formulaire (application/x-www-form-urlencoded ou multipart/form-data) enregistre un fichier vide avec 201/204, ou répond un 413 trompeur ; corrigé sur RECETTE seulement (415).
- **Lignes essayées.** LATEST : testé 2 fois avec curl + 2 fois avec urllib, défaut présent ; MAIN : testé 2 fois avec curl + 2 fois avec urllib, défaut présent ; RECETTE : testé 2 fois avec curl + 2 fois avec urllib, corrigé pour un corps texte (415), 413 conservé pour un corps binaire ; CLARKE : non testé
- **Observé.** LATEST et MAIN : curl -X PUT --data-binary @note.txt (7 octets « bonjour », curl pose application/x-www-form-urlencoded) -> 201, ETag e3b0c442… (sha256 du vide) ; GET et HEAD -> 200, Content-Length 0 ; état Odoo : v1 de taille 0 (LATEST DOC-2026-01509 et 01517). multipart/form-data explicite -> 201 et fichier vide. Fichier binaire de 2056 octets non UTF-8 envoyé de la même façon -> 413 « Request Entity Too Large », rien de créé (GET 404). Témoins (Content-Type: application/octet-stream, puis curl -T) : contenu relu identique. Sur MAIN le GET par nom de dépôt répond 404 (autre défaut, WD-03) ; la taille 0 est lue par XML-RPC. RECETTE : texte et multipart -> 415 avec message explicite, rien de créé ; binaire -> 413. Exposition mesurée par capture des en-têtes sur un port de mon poste : envoient un type formulaire par défaut curl -d, curl --data-binary, curl -F, urllib.request de Python avec data=octets, requests avec data=dict ou files= ; n'en envoient pas curl -T, rclone (type MIME réel du fichier), requests avec data=octets. Bout en bout avec urllib (2 essais par ligne) : .csv de 37 octets -> 201 et 0 octet relu sur LATEST et MAIN, 415 sur RECETTE ; .pdf -> 413 sur les trois lignes.
- **Effet pour l'utilisateur.** Un script d'intégration écrit avec « curl -X PUT --data-binary » ou avec urllib de Python dépose des fichiers texte (csv, txt, xml, eml) vides en recevant un code de succès, et reçoit pour un fichier binaire un 413 « trop volumineux » sans rapport avec la cause ; les lecteurs réseau et rclone ne sont pas touchés.

#### ECMDAV-10 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Un PUT de 0 octet est accepté et crée une version vide ; la recherche de doublons, faite en sudo, affiche ensuite dans le chatter les références d'autres documents, y compris ceux que l'utilisateur ne voit pas.
- **Lignes essayées.** LATEST : testé 2 fois + 2 montages davfs2, défaut présent au niveau HTTP ; MAIN : testé 1 fois, défaut présent ; RECETTE : testé 1 fois, défaut présent (la fiche ne citait que LATEST) ; CLARKE : non testé
- **Observé.** PUT de 0 octet (application/octet-stream) -> 201, v1 de taille 0 et sha256 e3b0c442… ; GET -> 200, Content-Length 0 ; PUT du contenu ensuite -> 204, le document porte v1 vide et v2 (sur MAIN le second PUT crée un second document, effet de WD-03). Chatter du document : « ⚠ Contenu identique détecté dans : DOC-… » ; sur LATEST essai b, 23 références citées dont 2 (DOC-2026-01526 et DOC-2026-01529) invisibles de demo.agent2 (search_count = 0 sous son compte, GET 404) parce que rangées dans un dossier réservé à demo.admin ; même constat sur MAIN et RECETTE. Clients réels : davfs2 avec verrous (LOCK 201 sur le nom libre, HEAD 404, UNLOCK, PUT du contenu), davfs2 sans verrous et rclone n'envoient PAS de PUT vide préalable ; avec eux aucune « v1 vide » n'apparaît. Le comportement de l'Explorateur Windows n'est pas vérifiable ici.
- **Effet pour l'utilisateur.** Un fichier de 0 octet est enregistré comme un document valide, et l'historique de ce document affiche un avertissement listant les références d'autres documents vides, y compris de dossiers auxquels l'utilisateur n'a pas accès.

#### ECMDAV-05 — PARTIEL — gravité retenue : majeur

- **Prétention vérifiée.** Une image de plus de 1920 px déposée dans l'ECM est modifiée à l'enregistrement : le fichier servi diffère de l'original, alors que l'ETag, la taille PROPFIND et l'empreinte enregistrée décrivent l'original ; variante annoncée : un TIFF ressort en JPEG.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent pour PNG et JPEG, absent pour TIFF ; MAIN : testé 2 fois, même résultat ; RECETTE : testé 1 fois, même résultat (la fiche la disait non vérifiée) ; CLARKE : non testé
- **Observé.** CONFIRMÉ pour PNG et JPEG. LATEST essai b : PNG 3000x2000 de 26 314 octets -> PUT 201, ETag = sha256 de l'original ; GET sert 32 021 octets, PNG 1920x1280 ; HEAD Content-Length 32 021 ; PROPFIND getcontentlength 26 314 ; getetag et ETag du GET = sha256 de l'original, différent du sha256 des octets servis. JPEG 3000x2000 de 889 271 octets -> servi 190 467 octets, JPEG 1920x1280. XML-RPC : la version porte la taille et l'empreinte de l'original, la pièce jointe porte le fichier modifié. aite.ecm.seal.verify_documents() signale ces versions en « contenu modifié hors ECM » (LATEST DOC-2026-01545 et 01546 ; MAIN DOC-2026-01468 et 01469 ; RECETTE DOC-2026-00358 et 00359). RÉFUTÉ pour le TIFF : un TIFF de 2 pages 2480x3508 (1 142 080 octets) est rendu à l'octet près, 2 pages conservées, sur les trois lignes ; le journal dit « Post processing ignored : This file could not be decoded as an image file » (Odoo ne charge pas le décodeur TIFF de Pillow, /home/user/odoo18/odoo/tools/image.py:27-28). Témoins inchangés : PNG 1600x1200, GIF 3000x2000. Le BMP est refusé par l'ECM (409, format non admis).
- **Effet pour l'utilisateur.** Une photo ou une numérisation en JPEG ou PNG de plus de 1920 px est conservée en version réduite et recompressée : l'original est perdu, la taille affichée par le lecteur réseau est fausse et le contrôle d'intégrité de l'archivage classe le document en « contenu modifié hors ECM ».

#### ECMDAV-09 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Le chemin source est décodé deux fois : un nom contenant « % » suivi de deux chiffres hexadécimaux est altéré à l'enregistrement, alors que l'en-tête Destination n'est décodé qu'une fois.
- **Lignes essayées.** LATEST : testé 2 fois + 2 essais rclone, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois, défaut présent ; CLARKE : non testé
- **Observé.** Résultats identiques sur les trois lignes et aux deux essais. « Facture 30%acompte.pdf » (URL …30%25acompte.pdf) -> 201, titre enregistré « Facture 30 » + caractère de remplacement U+FFFD + « ompte » ; « Remise 100%de marge.pdf » -> « Remise 100 » + U+FFFD + « marge » ; « Taux 50%effectif.pdf » -> « Taux 50 » + U+FFFD + « fectif » ; « Note %41%42.pdf » -> « Note AB » ; « Budget 20%25.pdf » -> « Budget 20% » ; « Chemin a%2Fb.pdf » -> PUT 404 (le nom est redécoupé en un niveau de dossier). Témoin « Remise 100% nette.pdf » : conforme. PROPFIND expose les noms altérés (%EF%BF%BD). Asymétrie confirmée : un MOVE dont la Destination contient « 30%ac » enregistre correctement « Acompte 30%ac final ». Client réel : rclone copyto d'un fichier local « Facture 30%acompte.docx » -> code 0, document créé sous le titre altéré, rclone lsf le montre tel quel (2 essais).
- **Effet pour l'utilisateur.** Un fichier dont le nom contient un pourcentage collé à deux caractères hexadécimaux (« 30%acompte », « 100%de ») est enregistré sous un titre abîmé, avec un caractère illisible, sans avertissement.

#### ECMDAV-12 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** MOVE côté ECM : l'en-tête Overwrite n'est jamais lu, le statut est toujours 201 et des homonymes sont créés ; pour un dossier, un nom déjà pris donne 412 même avec Overwrite: T.
- **Lignes essayées.** LATEST : testé 2 fois + 2 essais davfs2, défaut présent (documents et dossier) ; MAIN : testé 2 fois, défaut présent pour les documents ; RECETTE : testé 2 fois, défaut présent pour les documents ; CLARKE : non testé
- **Observé.** MOVE « DOC-… - Alpha.docx » vers Beta.docx (qui existe) avec Overwrite: F -> 201 (412 attendu) ; MOVE de Gamma vers Beta.docx avec Overwrite: T -> 201 et Beta n'est pas remplacé : 3 documents actifs titrés « Beta », 3 fichiers listés « DOC-… - Beta.docx ». GET Beta.docx par nom client sert alors le contenu de l'ancien Alpha (plus petite référence) sur LATEST et RECETTE ; 404 sur MAIN (WD-03). Dossier sur LATEST : MOVE de Baux vers Archives (existant) avec Overwrite: T -> 412 « Un dossier « Archives » existe déjà ici. » ; sur MAIN et RECETTE le même MOVE de dossier répond 404 (le cas dossier est bien propre à LATEST). davfs2 (LATEST, 2 essais) : mv -f de « DOC-2026-01667 - Alpha.docx » sur « DOC-2026-01668 - Beta.docx » -> rc=0, MOVE 201 ; Beta n'est pas écrasé et Alpha prend pour titre « DOC-2026-01668 - Beta » : le lecteur affiche « DOC-2026-01667 - DOC-2026-01668 - Beta.docx » à côté de l'ancien Beta.
- **Effet pour l'utilisateur.** Renommer un fichier vers un nom déjà pris ne remplace rien et ne signale rien : l'utilisateur se retrouve avec plusieurs documents de même titre, dont un au nom incohérent sur un lecteur monté ; aucune donnée n'est perdue.

#### ECMDAV-13 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Un MOVE qui ne change que l'extension (« RÉF - Contrat.docx » vers « RÉF - Contrat.pdf ») répond 201 sans rien modifier ; le nouveau nom répond ensuite en servant le fichier Word et le listage affiche toujours .docx.
- **Lignes essayées.** LATEST : testé 2 fois + 2 essais davfs2, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois, défaut présent (la fiche ne la citait pas) ; CLARKE : non testé
- **Observé.** MOVE -> 201 sur les trois lignes. État Odoo avant et après identique : titre « Contrat », fichier « Contrat.docx », 1 version. GET du nouveau nom « DOC-… - Contrat.pdf » -> 200 avec le Content-Type et les octets du .docx (résolution par la référence en tête du nom). PROPFIND Depth 1 : le fichier reste listé « DOC-… - Contrat.docx ». davfs2 (LATEST, 2 essais) : mv du .docx en .pdf -> rc=0 ; après rafraîchissement puis démontage et remontage, le lecteur affiche toujours « DOC-… - Contrat.docx ».
- **Effet pour l'utilisateur.** L'utilisateur qui change l'extension d'un fichier dans le lecteur réseau voit l'opération acceptée, puis le fichier reprendre son ancienne extension au rafraîchissement.

#### ECMDAV-14 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** En-tête Destination du MOVE ECM : l'hôte n'est pas vérifié, la racine est reconnue par simple sous-chaîne et le nom est tronqué au point-virgule.
- **Lignes essayées.** LATEST : testé 2 fois + 2 essais rclone, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois, défaut présent ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes et aux deux essais. (1) Destination http://autre-serveur.example/x/webdav/aite_ecm/Sans%20classement/V2-Deplace-a.docx -> 201 (502 attendu par la RFC 4918) : le document « Epsilon » est renommé « V2-Deplace-a » et sorti de son dossier vers « Sans classement ». (2) Destination …/Zeta;v2.docx -> 201, titre inchangé « Zeta » (« Zeta;v2 » attendu) ; …/Proc%C3%A9dure;brouillon.docx -> titre « Procédure » ; témoin avec point-virgule encodé %3B -> « Zeta;v3 », correct. (3) Destination http://localhost/n-importe/quoi/webdav/aite_ecm/…/Zeta-final.docx -> 201, document renommé. Témoin hors racine (/web/login) -> 400. Client réel : rclone moveto vers « Note;version 2.docx » envoie le point-virgule non encodé ; le serveur répond 201, rclone échoue (« object not found », code 4) et le titre reste « Note » (2 essais). Nuance : ignorer l'hôte est aussi ce qui permet au MOVE de fonctionner derrière un proxy inverse dont l'hôte public diffère de celui du serveur.
- **Effet pour l'utilisateur.** Renommer un document vers un nom contenant un point-virgule coupe le nom à cet endroit (et échoue avec rclone) ; les deux autres écarts ne se voient qu'avec une requête fabriquée à la main.

#### ECMDAV-23 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Les segments de chemin sont comparés octet pour octet : ni normalisation Unicode, ni tolérance de casse ; MKCOL enregistre le nom brut alors que la résolution compare le nom assaini.
- **Lignes essayées.** LATEST : testé 2 fois + rclone (2 essais), défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois, défaut présent (la fiche ne la citait pas) ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes et aux deux essais. Dossier « V2 Direction générale » : PROPFIND en forme composée (NFC) -> 207 ; en forme décomposée (NFD) -> 404 ; en minuscules -> 404 ; PUT dans le chemin NFD -> 404 ; MKCOL du même nom en NFD -> 201, soit 2 dossiers Odoo d'aspect identique (23 et 25 caractères). Document : GET du nom exposé en NFD -> 200 (rattrapé par la référence en tête du nom) ; en minuscules -> 404 ; PUT du même nom client en NFD -> 201, soit 2 documents de même titre affiché. MKCOL de « V2 Budget 2026 : prévisions », « V2 Pourquoi ? » ou d'un nom finissant par un point -> 201, mais PROPFIND sous ce nom -> 404 et PUT dedans -> 404 (le dossier est servi sous le nom assaini, « V2 Budget 2026 _ prévisions ») ; un second MKCOL identique -> 201 à nouveau, y compris sur LATEST où le contrôle d'unicité compare le nom assaini au nom brut : chaque tentative ajoute un dossier. Témoin sans caractère remplacé sur LATEST : second MKCOL -> 405. Client réel : rclone copy d'un dossier local « V2 Projet : phase 3 » -> MKCOL 201 puis PUT 404, code 1, à chaque passe ; après 2 passes, 2 dossiers vides de même nom et aucun fichier déposé (2 essais).
- **Effet pour l'utilisateur.** Depuis un poste Linux ou macOS, copier un dossier dont le nom contient « : » ou « ? » échoue en laissant un dossier vide de plus à chaque tentative ; un client qui écrit les accents en forme décomposée ne retrouve pas les dossiers accentués et en crée des doubles.

#### ECMDAV-28 — CONFIRMÉ — gravité retenue : info

- **Prétention vérifiée.** Un fichier de plus de 100 Mio est lu en entier puis refusé en 409 (413 ou 507 attendus) ; aucun traitement en flux ; au-delà de la limite d'Odoo la réponse est un 413.
- **Lignes essayées.** LATEST : testé 2 fois (101, 99 et 130 Mio), présent ; MAIN : testé 1 fois (101 et 99 Mio), 409 présent ; RECETTE : testé 1 fois (101 et 99 Mio), 409 présent ; CLARKE : non testé
- **Observé.** LATEST, deux essais concordants : 101 Mio -> 409 « Fichier trop volumineux (101.0 Mo). Maximum : 100 Mo. » en 0,65 s après envoi complet des 105 906 191 octets, rien de créé ; mémoire du processus serveur +327 à +360 Mio pendant la requête. 99 Mio -> 201 en 1,3 à 1,4 s, mémoire +419 à +429 Mio (pic à 770 Mio), GET relu en 0,6 s avec un sha256 identique au fichier envoyé. 130 Mio -> 413 émis par Odoo en 0,02 s, connexion coupée après 2,7 Mo. La mémoire résidente ne redescend pas entièrement après la requête (200 Mio avant, 440 Mio après). MAIN et RECETTE : 101 Mio -> 409 aussi, et le PUT refusé y laisse un document ECM actif sans version (voir les constats nouveaux) ; 99 Mio -> 201.
- **Effet pour l'utilisateur.** Un fichier de plus de 100 Mio est refusé après son envoi complet avec un code « conflit » peu parlant ; en dessous, le dépôt fonctionne et le fichier est relu à l'identique, au prix d'environ 400 Mio de mémoire serveur par envoi.

#### WD-02 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Sur LATEST et RECETTE, deux fichiers de même nom et d'extensions différentes déposés dans un même dossier sont fusionnés en un seul document ; un PROPFIND préalable sur le second nom répond déjà 207.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent ; RECETTE : testé 2 fois, défaut présent ; MAIN : testé 2 fois, non concerné ; CLARKE : non testé
- **Observé.** Mesure demandée, identique sur LATEST et RECETTE aux deux essais : après Rapport.pdf (201) puis Rapport.docx (204) dans le même dossier, Odoo compte 1 document et 2 versions (v1 Rapport.pdf 348 o, v2 Rapport.docx 531 o) ; le listage montre 1 fichier, « DOC-… - Rapport.docx » ; Rapport.pdf, Rapport.docx et les deux noms exposés servent tous le DOCX (octets et Content-Type du docx). Le premier contenu reste récupérable, mais seulement par l'application : il est en v1 dans l'historique et sa pièce jointe relue en XML-RPC rend les octets d'origine ; aucun chemin WebDAV ne le sert. Avant le second dépôt, PROPFIND Depth 0 et HEAD sur Rapport.docx répondent 207 / 200 en décrivant le PDF. MAIN : 2 documents distincts (201 et 201). Détails et variantes sous ECMDAV-01.
- **Effet pour l'utilisateur.** Après avoir déposé Rapport.pdf puis Rapport.docx, l'utilisateur ne trouve plus qu'un fichier dans le lecteur et ouvre le Word quel que soit le nom demandé ; le PDF n'est plus accessible que par l'historique de la fiche dans l'application.

#### WD-08 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Après un MOVE, l'ancien chemin exposé répond encore 200 parce que le document est retrouvé par la référence en tête du nom ; comportement déclaré par le CHANGELOG de LATEST.
- **Lignes essayées.** LATEST : testé 2 fois + 2 essais davfs2, présent ; MAIN : testé 2 fois, présent ; RECETTE : testé 2 fois, présent ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes et aux deux essais : MOVE de « DOC-… - Delta.docx » vers « DOC-… - Delta renomme.docx » -> 201 ; GET de l'ANCIEN chemin -> 200 avec le contenu du document renommé ; PROPFIND de l'ancien chemin -> 207 ; GET du nouveau chemin -> 200 ; le listage ne contient plus l'ancien nom et contient le nouveau. Conséquence mesurée : DELETE de l'ancien chemin -> 204 et le document renommé part à la corbeille (actif = False). Le comportement est bien déclaré dans /home/user/wt/latest/addons/CHANGELOG.md (« le harnais vérifie que l'ancien nom a disparu du listage, et non qu'il répond 404 : l'ECM retrouve un document par la référence en tête du nom »). Sur un lecteur monté par davfs2 l'ancien nom n'est plus accessible après le renommage (2 essais) : l'effet est invisible pour ce client.
- **Effet pour l'utilisateur.** Rien de visible dans un lecteur réseau ; un script ou un outil qui agit encore sur l'ancien nom, par exemple pour le supprimer, agit en réalité sur le document renommé.

#### WDC-03 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Sur le WebDAV courrier, un PUT dont le corps est typé formulaire enregistre une version vide avec un statut de succès ; le garde 415 de RECETTE n'a été reporté ni sur MAIN ni sur LATEST.
- **Lignes essayées.** LATEST : testé 2 fois avec curl + 2 fois avec urllib, défaut présent ; MAIN : testé 2 fois avec curl + 2 fois avec urllib, défaut présent ; RECETTE : testé 2 fois avec curl + 2 fois avec urllib, corrigé pour un corps texte (415), 413 conservé pour un binaire ; CLARKE : non testé
- **Observé.** LATEST et MAIN, courrier d'essai : curl -X PUT --data-binary @note.txt (7 octets) -> 201 ; GET et HEAD -> 200, Content-Length 0 ; pièce « V2-note-a » avec v1 file_size = 0 et pièce jointe de 0 octet (sha256 e3b0c442…). multipart/form-data -> 201 et pièce vide. Binaire de 2056 octets non UTF-8 -> 413, aucune pièce créée (GET 404). Témoins (application/octet-stream, curl -T) : contenu relu identique. urllib de Python (2 essais par ligne) : .csv -> 201 et 0 octet relu ; .pdf -> 413. RECETTE : texte et multipart -> 415, rien de créé ; binaire -> 413 ; le témoin .txt y reçoit 409 parce que le format txt n'est pas admis sur le courrier de cette ligne. Exposition : curl -d, curl --data-binary, curl -F, urllib de Python, requests avec data=dict ; pas curl -T, rclone ni requests avec data=octets (capture des en-têtes).
- **Effet pour l'utilisateur.** Un script qui dépose des pièces de courrier avec « curl --data-binary » ou urllib enregistre des pièces texte vides en recevant un code de succès, et un 413 incompréhensible pour un PDF ; les clients WebDAV habituels ne sont pas touchés.

#### WDC-04 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Une pièce de courrier dont le nom contient un caractère hors ISO-8859-1 est listée par PROPFIND, mais GET et HEAD ne renvoient aucune réponse HTTP (UnicodeEncodeError à l'envoi de l'en-tête Content-Disposition).
- **Lignes essayées.** LATEST : testé 2 fois + 2 copies rclone, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois, défaut présent ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes et aux deux essais. Noms « V2 Réponse — test.pdf » (tiret long U+2014), « V2 Lettre d’accompagnement.pdf » (U+2019), « V2 Sœur et cœur.pdf » (U+0153), « V2 Devis 1200 €.pdf » (U+20AC) : PUT 201, PROPFIND 207 avec le fichier listé à la bonne taille, puis GET et HEAD -> aucune réponse (connexion fermée après 2 s) ; curl -> « (52) Empty reply from server ». Journal serveur : « UnicodeEncodeError: 'latin-1' codec can't encode character '\u2014' » levé à l'écriture des en-têtes. Témoins : « V2 Été à Noël.pdf » (accents présents dans ISO-8859-1) et un nom ASCII -> 200, contenu identique. Cause : en-tête Content-Disposition construit avec le nom brut (addons/aite_courrier_webdav/controllers/webdav.py, ligne 204 sur LATEST, 206 sur MAIN, 205 sur RECETTE). Cas métier : une pièce créée avec les valeurs de l'assistant de réponse (nom « Réponse — <objet> », fichier « <objet>.pdf ») est listée mais son GET n'obtient aucune réponse ; l'assistant lui-même n'a pas pu être exécuté (wkhtmltopdf absent). Le serveur continue de répondre aux autres requêtes. Client réel : rclone copy du dossier du courrier -> code 5, 10 erreurs « EOF », 4 fichiers téléchargés sur 14 listés (2 essais). Témoin ECM sur les trois lignes : les mêmes caractères passent (200, contenu identique), l'ECM n'émettant pas cet en-tête.
- **Effet pour l'utilisateur.** Dans le lecteur réseau du courrier, une pièce dont le nom contient un tiret long, une apostrophe typographique, « œ » ou « € » apparaît dans la liste mais ne s'ouvre ni ne se copie ; c'est le cas du nom que l'assistant de réponse donne à ses pièces.

#### WDC-05 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Le courrier sert les noms de pièces bruts : une pièce dont le nom contient « / », ou une pièce homonyme d'une autre, est listée mais inatteignable ; une pièce sans version s'appelle par son nom nu.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 3 fois valides (essai a pour cette partie, essais c et d), défaut présent (la fiche ne la citait pas) ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes. (1) Pièce nommée « V2 Facture 2026/09 » (créée par XML-RPC par demo.agent1, la saisie du nom étant libre) : PROPFIND Depth 1 la liste sous un href à 3 segments (…/V2%20Facture%202026/09%20a.pdf, 222 octets) ; GET de ce href -> 403, HEAD -> 403, PROPFIND -> 404, GET avec la barre encodée %2F -> 403, DELETE -> 403, MOVE -> 403 : la pièce ne peut être ni lue, ni renommée, ni supprimée par WebDAV. (2) Deux pièces de même nom « V2 Note de service » : PROPFIND rend 2 entrées de même href ; GET sert la plus récente ; DELETE (204) supprime la plus récente, et le GET suivant sert l'autre. (3) Pièce sans version : listée sous son nom nu, 0 octet, application/octet-stream ; PUT sur ce nom -> 409 « Format de fichier non autorisé » ; PUT sur nom.pdf -> 201 et crée une SECONDE pièce de même nom (une avec version, une sans).
- **Effet pour l'utilisateur.** Une pièce dont le nom contient une barre oblique apparaît dans le lecteur du courrier mais ne peut être ni ouverte ni supprimée ; deux pièces de même nom s'affichent en double et seule la plus récente s'ouvre.

#### WDC-06 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** MOVE côté courrier : aucune détection de collision, Overwrite ignoré, extension de destination ignorée, hôte de Destination ignoré, statut toujours 201, aucun renommage tracé à l'audit.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 3 fois valides (essai a pour cette partie, essais c et d), défaut présent (la fiche ne la citait pas) ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes. (1) MOVE de A.pdf vers B.pdf (existant) avec Overwrite: F -> 201 (412 attendu) : 2 pièces nommées « V2-B » listées sous le même href ; GET B.pdf sert le contenu de l'ancien B, celui de A n'est plus atteignable ; GET A.pdf -> 404. Avec Overwrite: T -> 201 et 2 entrées : la destination n'est pas remplacée. (2) MOVE de G.pdf vers C.docx -> 201 ; GET C.docx (l'URL de destination) -> 404 ; la pièce répond sous C.pdf. (3) Destination http://autre-hote.invalid/… -> 201 (502 attendu), la pièce est renommée localement. Témoin : MOVE vers un autre courrier -> 403. (4) Journal aite.courrier.audit.log : 6 lignes écrites pendant la séquence, toutes pour les 3 dépôts de préparation ; aucune pour les 4 renommages réussis. À relativiser : le modèle des pièces ne trace que l'ajout de version (un seul appel au journal dans addons/aite_courrier_ged/models/aite_courrier_document.py), donc un renommage fait dans l'application n'est pas tracé non plus. L'artefact « 0 entrées » de l'essai a de MAIN (un PROPFIND touché par la saturation PostgreSQL) est annoté dans la trace ; l'essai b donne 2 entrées.
- **Effet pour l'utilisateur.** Renommer une pièce vers un nom déjà pris crée deux pièces de même nom dont une devient inatteignable par le lecteur ; changer l'extension en renommant est accepté mais sans effet ; aucun renommage ne laisse de trace d'audit.

#### WDC-08 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Le WebDAV courrier ne filtre aucun fichier temporaire : « ~$nom.docx » et « ._nom.pdf » deviennent de vraies pièces du courrier, alors que l'ECM les refuse en 403.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois valides (essais c et d ; les essais a et b sont invalidés pour cette partie), défaut présent (la fiche ne la citait pas) ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes. PUT « ~$Rapport.docx » sur le courrier -> 201 ; PUT « ._Rapport.pdf » -> 201 ; les deux sont listés par PROPFIND, existent comme pièces avec une version de 1 octet et ont un jumeau ECM actif (LATEST DOC-2026-01611 et 01612). Les mêmes noms sur l'ECM -> 403. « .~lock.Rapport.docx# » et « ~WRD001.tmp » -> 409 sur le courrier (403 sur l'ECM) ; .DS_Store, Thumbs.db et desktop.ini -> 409 des deux côtés. Prouvé au niveau HTTP seulement : les fichiers réellement émis par Word et par le Finder n'ont pas pu être observés ici.
- **Effet pour l'utilisateur.** Si un poste écrit ses fichiers de travail dans le dossier d'un courrier (fichier propriétaire de Word, ressource « ._ » de macOS), ceux-ci s'ajoutent comme pièces du courrier et comme documents ECM.

#### WDC-09 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Avec le pont courrier-ECM, chaque PUT refusé sur un nom nouveau laisse un document ECM vide à la corbeille et deux lignes d'audit.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent ; MAIN : testé 2 fois, défaut présent ; RECETTE : testé 2 fois valides (essais c et d), défaut présent (la fiche ne la citait pas) ; CLARKE : non testé
- **Observé.** Identique sur les trois lignes (aite_courrier_ecm installé partout). 3 PUT de « V2-essai.exe » -> 409, 409, 409 ; aucune pièce de courrier ne reste ; documents ECM « V2-essai » : 0 avant, 3 après, tous à la corbeille, 0 version, rangés dans le dossier du courrier (LATEST DOC-2026-01621 à 01623) ; 6 lignes d'audit de source webdav, soit 3 paires « Création document » / « Mise à la corbeille ». Complément LATEST : les 5 temporaires refusés de WDC-08 laissent chacun le même reliquat (10 documents sans version à la corbeille pour 2 essais, dont un au titre vide pour .DS_Store). Témoin : les PUT refusés côté ECM ne laissent rien sur LATEST. Atténuation : la tâche planifiée « AITE ECM : purge de la corbeille » est active (quotidienne, rétention de 30 jours par défaut) et finit par supprimer ces reliquats ; les lignes d'audit et les numéros de référence consommés restent. Seul le refus 409 a été rejoué (pas les refus 423 ni 403).
- **Effet pour l'utilisateur.** Chaque dépôt refusé dans un dossier de courrier ajoute un document vide dans la corbeille de l'ECM et deux lignes au journal d'audit ; la corbeille se vide d'elle-même après 30 jours.

#### WDC-14 — PARTIEL — gravité retenue : majeur

- **Prétention vérifiée.** Une image de plus de 1920 px déposée comme pièce de courrier est altérée à l'enregistrement : le contenu relu diffère du contenu déposé et la taille annoncée par PROPFIND est fausse ; variante annoncée : un TIFF de deux pages ressort en JPEG d'une page.
- **Lignes essayées.** LATEST : testé 2 fois, défaut présent pour PNG, JPEG et BMP, absent pour TIFF ; MAIN : testé 2 fois, même résultat ; RECETTE : testé 1 fois, présent pour PNG et JPEG, absent pour TIFF, BMP refusé (la fiche ne citait pas cette ligne) ; CLARKE : non testé
- **Observé.** CONFIRMÉ pour PNG, JPEG et BMP. LATEST essai b, courrier d'essai : PNG 3000x2000 de 26 314 octets -> PUT 201, GET rend 32 021 octets (PNG 1920x1280) ; JPEG 3000x2000 de 889 271 octets -> GET rend 190 467 octets (JPEG 1920x1280) ; PROPFIND annonce la taille d'origine et HEAD la taille servie ; la version garde file_size de l'original alors que la pièce jointe porte le fichier modifié. BMP 2400x1000 de 7 200 054 octets (format admis par le courrier sur LATEST et MAIN) -> GET rend 22 171 octets qui sont un PNG 1920x800, servi sous le nom .bmp avec Content-Type image/bmp. RÉFUTÉ pour le TIFF : un TIFF de 2 pages 2480x3508 (A4 à 300 points par pouce, 1 142 080 octets) est rendu à l'octet près avec ses 2 pages sur les trois lignes (Odoo ne sait pas décoder le TIFF et le laisse intact). Témoins inchangés : PNG 1600x1200, GIF 3000x2000. Défaut général de la GED (tous canaux de dépôt), non propre au WebDAV.
- **Effet pour l'utilisateur.** Un courrier numérisé en JPEG ou en PNG à haute résolution est conservé réduit à 1920 px et recompressé, et la taille affichée par le lecteur réseau ne correspond pas au fichier obtenu ; une numérisation en TIFF, elle, est conservée intacte.

#### Constats nouveaux du lot « intégrité des dépôts et des noms »

- **(majeur ; LATEST (corbeille une passe sur deux, versions identiques empilées) ; MAIN (chaque passe échoue en code 4 et crée de nouveaux documents en double) ; RECETTE (chaque passe recrée le dossier de destination et disperse les fichiers entre des dossiers homonymes)) rclone sync d'un dossier local inchangé : sur LATEST, une passe sur deux met tous les documents du dossier à la corbeille avec un code de sortie 0 ; rclone copy répété ajoute une version identique à chaque passe**
  - Observé : Cause commune : le serveur liste « RÉF - nom.ext » alors que le client a déposé « nom.ext » ; un outil de synchronisation ne reconnaît donc pas ses propres fichiers. LATEST, 2 essais identiques, 3 passes de « rclone sync » sans toucher aux fichiers locaux (contrat.pdf, note.docx) : passe 1 -> 2 PUT 201 ; passe 2 -> 2 PUT 204 (v2 identique à v1) puis DELETE de « DOC-2026-01659 - contrat.pdf » et « DOC-2026-01660 - note.docx » (204) : rclone lsf ne rend plus rien, les 2 documents sont à la corbeille avec 2 versions, rclone affiche « Deleted: 2 » et sort en code 0 ; passe 3 -> 2 PUT 201, deux NOUVEAUX documents (DOC-2026-01661 et 01662). Avec « rclone copy » répété (2 essais) : chaque passe ajoute une version de même sha256 à chaque fichier (v1 et v2 identiques). MAIN : chaque passe finit en « Failed to copy: object not found », code 4, et laisse 2 documents actifs de plus (6 après 3 passes). RECETTE : rclone envoie un MKCOL du dossier de destination à chaque passe et le serveur répond 201 sur un dossier existant (défaut WD-05) : 6 dossiers « V2-sync-a » à la racine après 3 passes ; les documents des passes précédentes restent actifs dans Odoo mais ne sont plus listés par WebDAV, et les DELETE de rclone répondent 404 (code 1).
  - Reproduction : Instance LATEST privée : créer un dossier par MKCOL, puis exécuter trois fois, sans modifier les fichiers locaux : rclone sync /dossier/local ':webdav,url="http://HOTE:PORT/webdav/aite_ecm",user=demo.admin,pass=<mot de passe obscurci>:Dossier' -v --retries 1 ; entre chaque passe, rclone lsf du dossier distant, puis search_read XML-RPC sur aite.ecm.document avec active in [True, False]. Les commandes exactes et les requêtes reçues par le serveur figurent dans les traces.

- **(mineur ; LATEST, MAIN, RECETTE) La détection de doublons en sudo révèle la référence d'un document confidentiel à qui dépose le même contenu (contenu NON vide, tous canaux de dépôt)**
  - Observé : demo.admin dépose « V2-plan-social.pdf » dans un dossier réservé à lui seul ; demo.agent2 dépose les mêmes octets sous un autre nom dans un dossier ouvert. Le chatter du document de demo.agent2, lu sous son compte, affiche « ⚠ Contenu identique détecté dans : DOC-… » avec la référence du document réservé (LATEST DOC-2026-01531, MAIN DOC-2026-01454, RECETTE DOC-2026-00356), alors que search_count sur ce document vaut 0 pour demo.agent2. Le mécanisme est dans add_version du socle (addons/aite_ecm_document/models/aite_ecm_document.py), donc indépendant de WebDAV. Reproduit une fois par ligne, soit 3 reproductions ; la variante à contenu vide a été reproduite 2 fois sur LATEST (ECMDAV-10).
  - Reproduction : /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/v-integrite/scripts/t10_put_vide.py <ligne> <port> <base> <essai> sur une instance privée (étape 5) : MKCOL d'un dossier réservé par demo.admin, PUT du fichier par demo.admin, PUT des mêmes octets par demo.agent2 ailleurs, puis lecture de mail.message du second document sous demo.agent2.

- **(mineur ; MAIN, RECETTE (LATEST : aucun reliquat)) MAIN et RECETTE : chaque PUT refusé (409) côté ECM laisse un document ECM ACTIF sans aucune version (corrigé sur LATEST)**
  - Observé : Après les PUT refusés en 409 sur /webdav/aite_ecm : .DS_Store, Thumbs.db, desktop.ini (format non admis) et un fichier de 101 Mio (trop volumineux), il reste pour chacun un document ECM actif, hors corbeille, sans version : MAIN DOC-2026-01535 (titre vide), 01537 « Thumbs », 01539 « desktop », 01583 « V2-gros-101 » ; RECETTE DOC-2026-00439, 00441, 00443, 00462, 00464, 00466, 00486. Ces documents ne sont pas listés par WebDAV mais existent dans l'application ; rien ne les purge puisqu'ils ne sont pas à la corbeille. Sur LATEST les mêmes requêtes ne laissent rien. Total des documents actifs sans version dans mes bases privées en fin d'essais : MAIN 38, RECETTE 43, LATEST 2.
  - Reproduction : Sur une instance MAIN ou RECETTE privée : curl -u demo.agent1:<mot de passe> -T fichier 'http://HOTE:PORT/webdav/aite_ecm/Dossier/Thumbs.db' -> 409 ; puis search_read XML-RPC sur aite.ecm.document avec [('folder_id','=',id du dossier), ('version_ids','=',False), ('active','in',[True,False])].

- **(info ; RECETTE (ECM et courrier)) RECETTE : le garde 415 ne couvre pas un corps binaire typé formulaire, qui reçoit toujours un 413 trompeur**
  - Observé : Sur RECETTE, un PUT typé application/x-www-form-urlencoded dont le corps n'est pas décodable en UTF-8 (fichier binaire de 2056 octets avec curl --data-binary, PDF de 1034 octets avec urllib) répond 413 « Request Entity Too Large » et non 415 : le rejet vient de l'analyse du formulaire par werkzeug, avant le contrôleur et donc avant le garde. Rien n'est créé. 2 essais avec curl et 2 essais avec urllib, sur les deux points d'entrée.
  - Reproduction : Instance RECETTE privée : curl -i -u demo.agent1:<mot de passe> -X PUT --data-binary @fichier-binaire.docx 'http://HOTE:PORT/webdav/aite_ecm/Dossier/essai.docx' -> 413 ; le même envoi d'un fichier texte -> 415.

- **(mineur ; LATEST (seule ligne testée pour ce complément)) Complément à ECMDAV-11 (hors de mon lot) : le 404 rendu par MKCOL quand le dossier parent manque fait échouer rclone par intermittence sur une arborescence à plusieurs niveaux**
  - Observé : curl -X MKCOL d'un chemin dont le parent n'existe pas -> 404 aux 2 essais (409 attendu par la RFC 4918 § 9.3.1) ; PUT dans le même chemin -> 404. rclone ne crée les dossiers parents que sur un 409 : lors de la copie d'un arbre local (racine.pdf, niveau1/un.pdf, niveau1/niveau2/deux.pdf), l'essai a échoue à la première passe (« niveau1/niveau2/deux.pdf: Failed to copy: Update mkParentDir failed: 404 NOT FOUND », code 1) parce que le MKCOL de niveau2 est arrivé avant celui de niveau1 ; la seconde passe réussit. L'essai b réussit dès la première passe. L'effet dépend donc de l'ordre des requêtes parallèles ; les tentatives automatiques de rclone (3 par défaut, ramenées à 1 dans mon essai) le rattrapent.
  - Reproduction : Instance LATEST privée : curl -u demo.admin:<mot de passe> -X MKCOL 'http://HOTE:PORT/webdav/aite_ecm/Inexistant/niveau1/' -> 404 ; puis rclone copy d'un arbre local à deux niveaux vers un dossier distant inexistant, avec --retries 1.

- **(info ; MAIN et RECETTE observées pendant l'incident ; LATEST non touchée à ce moment ; le mécanisme appartient au socle Odoo commun aux trois lignes) Quand PostgreSQL refuse de nouvelles connexions, les deux serveurs WebDAV répondent 404 à toutes les requêtes au lieu de 503 (comportement du socle Odoo, observé sans l'avoir provoqué)**
  - Observé : Le 27/12/2026 de 07:07:53 à 07:08:50, PostgreSQL de la machine partagée a atteint max_connections (100 ; 103 sessions relevées en lecture seule). Pendant cette fenêtre, mon instance RECETTE privée a écrit « odoo.sql_db: Connection to the database failed » avant chaque requête WebDAV et a répondu 404 à 67 requêtes WebDAV consécutives, y compris au PROPFIND du dossier d'un courrier existant, pendant que XML-RPC (connexions déjà ouvertes) répondait 200 ; 2 requêtes WebDAV de MAIN ont subi le même sort. Mécanisme lu dans /home/user/odoo18/odoo/http.py : sans base joignable, la requête est servie hors base, où les routes des modules n'existent pas. Risque : un client de synchronisation peut lire ces 404 comme la disparition des fichiers. Constat de banc, non provoqué et non rejoué.
  - Reproduction : Non rejoué volontairement, pour ne pas saturer la base partagée. Pour le reproduire sur un poste isolé : abaisser max_connections de PostgreSQL ou occuper toutes les connexions, puis envoyer un PROPFIND authentifié sur un dossier existant.

**Non fait dans ce lot**

- CLARKE : aucune instance privée possible (le script de clonage ne propose que main, latest et recette) ; les mentions CLARKE des fiches ne sont ni confirmées ni réfutées.
- Explorateur Windows, Finder macOS, Microsoft Office et LibreOffice sont absents de la machine : les effets sur client réel ne sont mesurés qu'avec rclone 1.60.1, davfs2 1.7.0, curl 8.5.0 et Python (urllib, requests). Restent donc non établis : le PUT vide préalable de l'Explorateur (ECMDAV-10), les fichiers ~$ et ._ réellement émis par Word et le Finder (WDC-08), la forme NFD réellement émise par le Finder (ECMDAV-23), la réaction de l'Explorateur au 207 rendu sur un nom encore libre (ECMDAV-01).
- WDC-04, cas métier : l'assistant de réponse n'a pas pu être exécuté (« Unable to find Wkhtmltopdf on this system ») ; il a été remplacé par la création en XML-RPC d'une pièce portant les mêmes valeurs que _attach_pdf_to_ged (nom « Réponse — <objet> », fichier « <objet>.pdf »).
- WDC-09 : seul le refus 409 (format non admis) a été rejoué ; les refus 423 (pièce figée) et 403 cités par la fiche ne l'ont pas été.
- ECMDAV-28 : mesures faites en boucle locale sur une instance en mode multi-fils, sans limite mémoire de worker ; la tenue sous limit_memory_hard et limit_time_real en mode multi-processus, et sur un réseau lent, n'est pas mesurée ; le dépôt de 130 Mio n'a été fait que sur LATEST.
- Nombre d'essais inférieur à deux sur certaines lignes secondaires : ECMDAV-10 et ECMDAV-28 une fois sur MAIN et une fois sur RECETTE ; ECMDAV-05 / WDC-14 une fois sur RECETTE ; la fuite de référence par le chatter avec contenu non vide une fois par ligne ; le complément rclone à ECMDAV-11 sur LATEST seulement.
- Observation non vérifiée et donc non rapportée comme défaut : un dossier réservé en lecture à demo.admin répond 207 (collection seule, sans document) au PROPFIND de demo.agent2 ; non rapproché du comportement de l'application.
- Les trois serveurs partagés (:8171, :8172, :8173) n'ont reçu aucune requête de ma part : aucun rapprochement avec leurs données.
- Les bases privées dav_v2_latest, dav_v2_main et dav_v2_recette et leurs magasins de fichiers (dont quatre fichiers de 99 Mio) n'ont pas été supprimés : la consigne demandait d'arrêter les instances, ce qui est fait ; leur suppression reste à décider.

### 2.2 États figés, verrous, concurrence, langue

Lot v-etats (états figés, verrous, concurrence, langue) : les 14 fiches ont été rejouées sur des instances PRIVÉES (ports 8420-8426, bases dav_v3_latest, dav_v3_latest2, dav_v3_main, dav_v3_recette), au moins deux fois sur LATEST puis sur MAIN et RECETTE. Bilan : 13 CONFIRMÉ, 1 PARTIEL (ECMDAV-20 : confirmé sur LATEST seulement, réfuté sur MAIN et RECETTE), aucun RÉFUTÉ en entier.
Aucune requête n'a visé les serveurs partagés 8171-8173. Aucun fichier des dépôts n'a été modifié (git status vide sur les trois). Mes instances sont arrêtées (ports 8420-8429 fermés, aucune connexion restante) ; les quatre bases privées sont conservées pour relire les preuves. Scripts et traces : /tmp/claude-0/s/497757247712/scratchpad/live/v-etats/
TABLEAU ÉTATS x VERBES (LATEST, compte Agent, deux passes identiques ; MAIN et RECETTE identiques, deux passes chacune, sauf mention)
- Réservé par un autre : PUT 423, MOVE renommage 403, MOVE reclassement 403, DELETE 403, LOCK 423, UNLOCK 204 sans effet. La protection tient comme dans l'application, qui refuse tout ; seul le code diffère (403 au lieu de 423 pour MOVE et DELETE). Avec un compte Manager : PUT 423 et LOCK 423, mais MOVE 201 et DELETE 204 passent, comme dans l'application où le manager passe outre la réservation ; son UNLOCK répond 204 sans libérer, alors que l'application le lui permet.
- Finalisé : PUT 423, LOCK 423 et DELETE 403 tiennent. MOVE renommage 201 et MOVE reclassement 201 modifient titre et dossier, exactement comme l'application (write(name) et write(folder_id) acceptés, formulaire non verrouillé) : la protection n'existe ni d'un côté ni de l'autre, contrairement au README. UNLOCK 204 sans effet.
- Archivé : PUT 423, MOVE renommage 403, MOVE reclassement 403, DELETE 403, LOCK 423 : tout tient, comme dans l'application. UNLOCK 204 libère la réservation antérieure de l'appelant (l'application aussi).
- Gelé (gel sur le document ou sur son dossier) : PUT 204 et une version de plus, la protection NE TIENT PAS, alors que le formulaire de l'application refuse (« Gel juridique actif »). MOVE renommage 403, MOVE reclassement 403 et DELETE 403 tiennent. LOCK 403 (refus correct, mais 403 au lieu du 423 annoncé). UNLOCK 500 : la réservation prise avant le gel reste posée ; l'application refuse aussi la libération, avec un message.
- En corbeille : MOVE 404 et DELETE 404 (document invisible, rien n'est modifié). PUT 201 crée un NOUVEAU document titré « DOC-… - titre » ; le document en corbeille reste intact. LOCK 201 et UNLOCK 204 sur LATEST (verrou de nom libre), 404 sur MAIN et RECETTE. Par l'API de l'application, un document en corbeille reste en revanche modifiable (version, titre, dossier, réservation).
COMPARAISON DES LIGNES : ECMDAV-04 (PUT 204 sous gel) et ECMDAV-19 (MOVE 201 sur un document finalisé) se reproduisent à l'identique sur LATEST, MAIN et RECETTE. ECMDAV-08 (UNLOCK 500 sous gel) aussi, alors que la fiche ne citait que LATEST.
HORS FICHES, À TRAITER
1. Courrier : deux enregistrements simultanés sur la même pièce reçoivent tous deux 204 alors qu'un seul est enregistré (perte silencieuse, sur les trois lignes).
2. ECMDAV-20 est une régression de LATEST : le point de sauvegarde ajouté au contrôleur ECM transforme en 500 un conflit que MAIN et RECETTE laissent Odoo rejouer.
3. RECETTE répond 500 au lieu de 403 à un compte en lecture seule sur la racine courrier.
AVERTISSEMENT BANC : le PostgreSQL partagé (100 connexions) a saturé vers 06:53 puis de 07:07 à 07:09 (heure du banc). Mes instances y contribuaient pour une trentaine de connexions, gardées en réserve par Odoo après les salves de concurrence. Pendant ces fenêtres, mes serveurs répondaient 404 ou 401 faute de connexion à la base : des 404 ou 401 inexpliqués relevés par d'autres postes à ces heures sont à rejouer avant conclusion. J'ai ensuite borné mes instances (--db_maxconn=16, une seule à la fois) ; les essais de concurrence retenus sont ceux faits hors saturation.

#### ECMDAV-04 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Un PUT WebDAV ajoute une version à un document placé sous gel juridique actif, alors que le README annonce un refus 423 ; LOCK sous gel répond 403 et non 423.
- **Lignes essayées.** LATEST : oui (2 passes Agent + 1 passe Manager, gel sur le document et gel sur le dossier) ; MAIN : oui (2 passes) ; RECETTE : oui (2 passes) ; CLARKE : non testé
- **Observé.** Gel créé et activé depuis l'application (aite.ecm.legal.hold, action_activate). Sur les trois lignes : PUT -> 204 avec ETag, version_count 1 -> 2 sur le document gelé, que le gel vise le document ou son dossier. LOCK -> 403 « Gel juridique actif (…) » au lieu de 423. MOVE renommage 403, MOVE reclassement 403 et DELETE 403 tiennent. Dans l'application, le dépôt par le formulaire est refusé dès write(upload_file) (« Gel juridique actif … ne peut pas être modifié »), mais un appel direct à add_version par XML-RPC ajoute lui aussi la version (1 -> 2) : le trou est dans le modèle (aite_ecm_records ne garde que write, action_trash et unlink), le WebDAV ne fait que l'exposer. Les versions antérieures restent intactes. README LATEST l.250-252 et README RECETTE l.181-182 : sous gel juridique, l'enregistrement est refusé avec un code 423.
- **Effet pour l'utilisateur.** Un agent qui enregistre depuis Word ou l'Explorateur sur un document sous gel juridique y ajoute une version sans aucun refus, alors que l'application et le README le disent figé (les versions antérieures ne sont pas détruites).

#### ECMDAV-08 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** UNLOCK répond 500 quand un gel juridique a été activé alors que l'appelant tenait déjà une réservation.
- **Lignes essayées.** LATEST : oui (3 passes, deux types de gel chacune) ; MAIN : oui (2 passes) ; RECETTE : oui (2 passes) ; CLARKE : non testé
- **Observé.** Réservation prise par le compte, gel activé ensuite, puis UNLOCK -> HTTP 500 corps vide ; la réservation reste posée (checkout_user_id inchangé). Journal serveur : unlock -> action_checkin -> write -> aite_ecm_records, « UserError: Gel juridique actif (…) : le document « V3-gel-W7-r1 » ne peut pas être modifié ». L'application refuse aussi la libération (action_checkin -> même message), y compris pour un manager : la réservation reste jusqu'à son échéance de 48 h ou la levée du gel. La fiche ne citait que LATEST ; MAIN et RECETTE se comportent de même.
- **Effet pour l'utilisateur.** À la fermeture d'un document gelé entre-temps, le poste reçoit une erreur serveur et la réservation reste posée ; aucune donnée n'est perdue.

#### ECMDAV-19 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** MOVE renomme ou reclasse un document finalisé (201) alors que le README le dit en lecture seule.
- **Lignes essayées.** LATEST : oui (2 passes Agent + 1 passe Manager) ; MAIN : oui (2 passes) ; RECETTE : oui (2 passes) ; CLARKE : non testé
- **Observé.** État final posé depuis l'application. MOVE renommage -> 201, titre modifié ; MOVE reclassement -> 201, dossier modifié. Témoins sur le même état : PUT 423 « Document finalisé ou archivé », LOCK 423, DELETE 403. Comparaison avec l'application : write(name) et write(folder_id) sont acceptés sur un document finalisé (le formulaire ne met pas ces champs en lecture seule) ; le WebDAV se comporte donc comme l'application. Seul l'état archivé fige titre et dossier (MOVE 403 des deux côtés). L'écart est avec le README (« un document finalisé, archivé ou réservé par un autre apparaît en lecture seule ») et le commentaire du modèle. RECETTE, absente de la fiche, est concernée à l'identique.
- **Effet pour l'utilisateur.** Un document finalisé peut encore être renommé ou changé de dossier depuis le lecteur réseau, exactement comme depuis l'application ; son contenu, lui, reste protégé.

#### ECMDAV-06 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Le serveur annonce la classe 2 (DAV: 1, 2) mais les jetons de verrou ne sont ni conservés ni vérifiés ; le verrou sur un nom libre n'est pas exclusif.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe ; le verrou de nom libre n'y existe pas, LOCK 404) ; RECETTE : oui (1 passe, idem MAIN) ; CLARKE : non testé
- **Observé.** OPTIONS : DAV: 1, 2. A LOCK -> 200 + jeton. PUT du même compte sans en-tête If -> 204 ; avec un jeton faux dans If -> 204. B UNLOCK avec le jeton de A -> 204, mais le document reste réservé par A (PUT de B -> 423). A UNLOCK avec un jeton bidon (0000…) -> 204 et la réservation est libérée ; UNLOCK sans Lock-Token -> 204. Chaque LOCK de rafraîchissement rend un jeton différent. Nom libre, LATEST seulement : A LOCK -> 201, B LOCK -> 201 (deux jetons distincts), A PUT -> 201, B PUT -> 204 : un seul document à 2 versions (auteurs A puis B), GET sert le contenu de B. Témoin : entre deux comptes différents sur un document existant, la protection tient (LOCK 423, PUT 423).
- **Effet pour l'utilisateur.** Un même compte ouvert sur deux postes n'est pas protégé contre lui-même et n'importe quel jeton libère la réservation ; entre deux utilisateurs différents, la réservation protège bien.

#### ECMDAV-07 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** La durée de verrou annoncée reprend l'en-tête Timeout du client alors que la réservation dure 48 h, n'est pas prolongée par un rafraîchissement et n'est pas libérable par un tiers en WebDAV.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe) ; RECETTE : oui (1 passe) ; CLARKE : non testé
- **Observé.** LOCK avec Timeout: Second-60 -> 200, corps <D:timeout>Second-60</D:timeout>. En base : checkout_expiry - checkout_date = 2 jours (aucun paramètre aite_ecm.checkout_hours en base). LOCK de rafraîchissement 5 s plus tard : échéance inchangée. PROPFIND d'un tiers : lockdiscovery sans propriétaire ni durée. Après 63 à 80 s sans UNLOCK : PUT de B -> 423 « Réservé par Aurélie Mbarga », LOCK de B -> 423, UNLOCK de B -> 204 sans effet, UNLOCK d'un Manager -> 204 sans effet. Seule action_checkin d'un manager dans l'application libère.
- **Effet pour l'utilisateur.** Après un plantage du poste, le document reste refusé aux collègues jusqu'à 48 h, et non la minute annoncée, tant que l'auteur ou un manager ne le libère pas dans l'application.

#### ECMDAV-18 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** DELETE et MOVE d'un document réservé par un autre répondent 403 au lieu de 423 ; LOCK d'un sous-dossier existant répond 201 avec jeton et LOCK d'un dossier racine 403, alors que supportedlock est annoncé partout.
- **Lignes essayées.** LATEST : oui (2 passes, tous les points) ; MAIN : oui (1 passe : 403 au lieu de 423 ; LOCK de dossier 404) ; RECETTE : oui (1 passe, idem MAIN) ; CLARKE : non testé
- **Observé.** A réserve (LOCK 200). B DELETE -> 403 « Accès en écriture refusé. » ; B MOVE -> 403 « … est réservé par … » ; B PUT -> 423 (témoin). LATEST : LOCK d'un sous-dossier existant, avec ou sans barre finale -> 201 + Lock-Token, dossier inchangé ; LOCK d'un dossier racine -> 403 corps vide ; LOCK de la racine du lecteur -> 403 ; supportedlock présent sur 6 réponses PROPFIND sur 6. MAIN et RECETTE : mêmes 403 pour DELETE et MOVE ; LOCK de sous-dossier, de dossier racine et de racine -> 404. La protection tient partout : seuls les codes sont incohérents.
- **Effet pour l'utilisateur.** Un collègue qui tente de supprimer ou renommer un document réservé voit un « accès refusé » au lieu d'un « verrouillé par… » ; rien n'est modifié.

#### ECMDAV-20 — PARTIEL — gravité retenue : mineur

- **Prétention vérifiée.** Des écritures simultanées par WebDAV échouent en 500 (erreur de sérialisation PostgreSQL absorbée par le contrôleur) au lieu d'être rejouées par Odoo.
- **Lignes essayées.** LATEST : oui, confirmé (3 séries complètes) ; MAIN : oui, réfuté (1 série complète hors saturation + la première salve d'une série écourtée) ; RECETTE : oui, réfuté (2 séries) ; CLARKE : non testé
- **Observé.** Serveur en mode multi-fil, départ des requêtes sur une barrière commune. LATEST, 8 PUT simultanés sur le MÊME document : à chaque salve 1 réponse 204 (une fois 2) et 6 à 7 réponses 500, que les requêtes viennent d'un compte ou de 8 comptes ; sur les trois séries, 125 réponses 500 pour 144 PUT. 2 PUT simultanés : 1 x 204 et 1 x 500 à chacune des 12 salves. 8 PUT simultanés créant 8 documents différents dans le même dossier : 144 créations, 144 x 201, aucun 500. Journal LATEST : psycopg2.errors.SerializationFailure « could not serialize access due to concurrent update » sur UPDATE aite_ecm_document (latest_version_id, version_count), levée à la sortie de « with request.env.cr.savepoint() » (controllers/webdav.py l.50) puis absorbée par « except Exception » -> 500. Les versions créées correspondent exactement aux 204 : ni perte silencieuse, ni libellé de version en double. MAIN, série hors saturation : 48 PUT sur le même document -> 48 x 204 et 48 versions de plus ; 12 paires -> 24 x 204 ; le journal montre le rejeu standard d'Odoo (« SERIALIZATION_FAILURE, n tries left, try again in … », 38 lignes sur les deux séries). RECETTE, deux séries : 80 PUT à 8 simultanés et 24 PUT par paires -> tous 204, aucun 500. La cause décrite par la fiche ne vaut donc que pour LATEST : le point de sauvegarde ajouté à son contrôleur vide les écritures à l'intérieur du try ; sur MAIN et RECETTE elles partent en fin de requête, hors du contrôleur, et Odoo rejoue. C'est une régression de LATEST. Réserve : dans la série MAIN, 3 x 500 et 5 x 401 sur la salve de lectures témoin viennent de ma réserve de connexions bornée à 16 (PoolError), pas du produit.
- **Effet pour l'utilisateur.** Sur LATEST, quand deux enregistrements visent le même document au même instant, l'un réussit et l'autre reçoit une erreur 500 à relancer (rien n'est perdu ni corrompu) ; MAIN et RECETTE absorbent le conflit sans erreur.

#### ECMDAV-22 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Les noms de dossiers étant traduisibles, deux comptes de langues différentes ne voient pas la même arborescence WebDAV après un renommage fait dans une langue autre que en_US.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe ; le renommage de dossier par WebDAV n'y existe pas, l'écart apparaît par la traduction saisie dans l'application) ; RECETTE : oui (1 passe, idem MAIN) ; CLARKE : non testé
- **Observé.** fr_FR installée par l'assistant standard sur l'instance privée ; demo.manager1 passé en fr_FR, demo.agent1 resté en en_US. LATEST : MKCOL « Nouveau dossier » par le compte fr_FR -> 201, le nom est écrit dans les deux langues ; MOVE vers « V3-Baux » -> 201, la base contient alors en_US = « Nouveau dossier » et fr_FR = « V3-Baux ». PROPFIND Depth 1 : le compte fr_FR voit V3-Baux, le compte en_US voit Nouveau dossier. PROPFIND de …/V3-Baux/ par le compte en_US -> 404 (207 pour fr_FR) ; l'ancien nom -> 207 pour en_US, 404 pour fr_FR. Document déposé dedans : GET sous …/V3-Baux/… -> 200 pour fr_FR, 404 pour en_US ; le champ « Adresse WebDAV » affiche …/V3-Baux/… au compte fr_FR et …/Nouveau%20dossier/… au compte en_US ; le lien copié par le premier donne 404 au second. Traduction saisie dans l'application (écriture en contexte fr_FR sur un dossier créé en en_US : en_US = « V3-Contracts », fr_FR = « V3-Contrats ») : mêmes arborescences divergentes et 404 croisés, reproduit aussi sur MAIN et RECETTE, où le MOVE de dossier répond 404. Témoin : un dossier créé et renommé par un compte en_US porte le même nom pour tous. Condition : deux langues actives et des comptes de langues différentes ; les bases du banc n'ont que en_US active et tous les comptes en en_US, le défaut ne s'y déclenche donc pas en l'état.
- **Effet pour l'utilisateur.** Dès qu'une seconde langue est activée, un dossier créé puis renommé depuis l'Explorateur par un compte francophone reste « Nouveau dossier » pour les comptes de l'autre langue, et les liens WebDAV copiés par l'un donnent 404 chez l'autre.

#### ECMDAV-21 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Le README ECM déclare journalisés avec la source WebDAV lecture, dépôt, version, renommage, reclassement, réservation et mise à la corbeille ; la lecture, le renommage, le reclassement, les refus et les opérations sur dossiers ne laissent aucune ligne d'audit.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe) ; RECETTE : oui (1 passe) ; CLARKE : non testé
- **Observé.** Relevé des nouvelles lignes de aite_courrier_audit_log après chaque opération. Lignes produites, source webdav : PUT de création (« Création document » + « Ajout de version »), PUT de version, LOCK (« Réservation (check-out) »), UNLOCK (« Libération (check-in) »), DELETE (« Mise à la corbeille »). Aucune ligne pour : GET, HEAD, PROPFIND, GET par un autre compte, MOVE de renommage (201), MOVE de reclassement (201), PUT refusé 423, DELETE et MOVE refusés 403, PUT refusé 409 (.exe), MKCOL (201), MOVE et DELETE de dossier ; le journal ne contient aucune ligne visant un dossier (model_name = aite.ecm.folder : 0). Nuance : renommage et reclassement laissent un suivi de champ dans le fil du document (ancien -> nouveau, auteur), mais pas dans le journal d'audit et sans mention de la source WebDAV. L'application elle-même ne journalise ni lecture, ni renommage, ni reclassement (aucun appel _audit pour ces gestes) : le WebDAV trace autant que l'application, c'est le README qui promet davantage. MAIN et RECETTE : même tableau, avec en plus une ligne « Création document » et un document vide resté actif après un PUT refusé 409.
- **Effet pour l'utilisateur.** Un auditeur ne peut pas savoir qui a lu un document par le lecteur réseau, ni retrouver dans le journal un renommage, un reclassement ou une opération sur un dossier, alors que le README l'annonce.

#### WDC-01 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Sur /webdav/aite_courrier le verrou est factice : deux utilisateurs obtiennent chacun un LOCK 200 sur la même pièce et s'écrasent sans conflit ; UNLOCK accepte n'importe quel jeton.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe) ; RECETTE : oui (1 passe) ; CLARKE : non testé
- **Observé.** OPTIONS : DAV: 1, 2. A LOCK (Timeout: Second-3600) -> 200 + jeton T1 ; B LOCK -> 200 + jeton T2 (423 attendu) ; PROPFIND de B : aucun lockdiscovery. A PUT avec If: (<T1>) -> 204 ; B PUT sans jeton -> 204 (423 attendu) ; GET rend le contenu de B. B UNLOCK avec le jeton 0000… -> 204. Historique en base : v1 demo.admin, v2 demo.agent1, v3 demo.agent2, v4 demo.agent1 ; aucun octet perdu, mais la version courante est remplacée sans avertissement. LOCK répond aussi 200 à un compte en lecture seule (demo.assist1) et sur une pièce finalisée, où l'écriture échoue ensuite (403 ou 423). Témoins : pièce finalisée -> PUT, MOVE et DELETE 423 (la vraie protection is_locked tient) ; même séquence sur /webdav/aite_ecm -> LOCK de B 423 et PUT de B 423. La limite est déclarée dans la documentation du module (verrou consultatif, jeton non persisté).
- **Effet pour l'utilisateur.** Deux agents qui ouvrent la même pièce depuis le lecteur courrier croient chacun la tenir ; le dernier enregistrement remplace sans avertissement la version courante de l'autre (l'historique garde les deux).

#### WDC-07 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** DELETE sur une pièce de courrier la supprime définitivement avec toutes ses versions, sans corbeille ni ligne d'audit côté courrier ; le jumeau ECM part à la corbeille vidé de ses versions.
- **Lignes essayées.** LATEST : oui (2 passes + 2 passes de compléments) ; MAIN : oui (1 passe + 1 de compléments) ; RECETTE : oui (1 passe + 1 de compléments), atténué : le jumeau ECM y garde ses versions ; CLARKE : non testé
- **Observé.** PUT v1 -> 201, PUT v2 -> 204, DELETE par un Agent -> 204 ; PROPFIND : pièce absente. LATEST et MAIN : 0 pièce, 0 version, 0 ir_attachment restant ; la table aite_courrier_document n'a ni colonne active ni corbeille. Journal d'audit de la séquence : « Création document » (jumeau ECM), 2 x « Ajout pièce jointe » (pièce), « Mise à la corbeille » (jumeau ECM, source webdav, auteur) ; aucune ligne sur aite.courrier.document pour la suppression. Jumeau ECM : inactif, 0 version ; sa restauration depuis la corbeille ECM rend un document vide. Les fichiers ne subsistent que dans le magasin de fichiers, marqués pour le ramasse-miettes d'Odoo. Un Agent non auteur supprime de même une pièce déposée par un autre (204). Jumeau ECM réservé par un tiers : la pièce est supprimée (204) et le jumeau reste actif, réservé et vide. Comparaison : la suppression par l'application (unlink par le même Agent) a exactement le même effet et le même silence (seule ligne : « Mise à la corbeille » du jumeau, source ui) ; le défaut est dans le modèle GED, le WebDAV le met à portée d'une touche Suppr. Témoins : compte Assistant -> 403 sur LATEST et MAIN ; pièce finalisée -> 423. RECETTE : pièce et versions supprimées côté courrier, mais les 2 ir_attachment subsistent et le jumeau ECM part à la corbeille avec ses 2 versions, restaurable avec son fichier.
- **Effet pour l'utilisateur.** Un agent qui supprime une pièce depuis l'Explorateur détruit la pièce et tout son historique, sans corbeille côté courrier ni ligne d'audit sur le courrier ; sur LATEST et MAIN rien n'est restaurable depuis l'application.

#### WDC-17 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** La documentation du module courrier affirme que chaque opération réseau est journalisée avec source='webdav' ; seul l'ajout de version l'est.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe) ; RECETTE : oui (1 passe) ; CLARKE : non testé
- **Observé.** Relevé des lignes d'audit après chaque opération sur une pièce. PUT de création -> 1 ligne « Ajout pièce jointe » (source webdav) sur la pièce, plus « Création document » sur le jumeau ECM ; PUT de version -> 1 ligne. PROPFIND, GET, HEAD, GET par un autre compte, LOCK, UNLOCK, MOVE de renommage (201) et DELETE (204) -> 0 ligne sur le courrier ou la pièce. DELETE ne laisse que « Mise à la corbeille » sur le jumeau ECM ; le renommage ne laisse qu'un suivi de champ sur le jumeau ECM, rien côté courrier. Textes en cause : addons/aite_courrier_webdav/docs/WEBDAV.md l.62-66 et __manifest__.py l.28. Les trois autres écarts documentaires cités par la fiche (clé d'API, « 401 systématique » en multi-base, nombre de tests) n'ont pas été vérifiés.
- **Effet pour l'utilisateur.** Un auditeur qui se fie à la documentation cherchera en vain la trace d'une lecture, d'un renommage ou d'une suppression de pièce faits par le lecteur réseau.

#### D01 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Le README annonce que les fichiers temporaires d'Office sont ignorés et que l'enregistrement « temporaire puis renommage » de Word crée la version sur le bon document ; le service refuse ces fichiers (403) et ne reconnaît pas le schéma ; côté courrier un ~$x.docx devient une pièce.
- **Lignes essayées.** LATEST : oui (2 passes) ; MAIN : oui (1 passe) ; RECETTE : oui (1 passe) ; CLARKE : non testé ; essai avec un vrai Word : non fait
- **Observé.** ECM, trois lignes : PUT Sans classement/~WRD….tmp -> 403 corps vide ; MOVE de ce temporaire -> 404 ; aucun document créé. PUT de ~$x.docx, .~lock.x.odt#, ._x.docx et x.tmp -> 403 : refus signalé au client, non « ignorés » ; rien n'est créé. Séquence attribuée à Word rejouée avec curl : LOCK de l'original 200, PUT ~WRD0001.tmp 403, MOVE original -> ~WRL0002.tmp 403, MOVE ~WRD0001.tmp -> original 404 ; le document reste à 1 version, le schéma n'est pas reconnu. Témoin : PUT direct à l'adresse du document -> 204, 2 versions. Variante avec un fichier voisin d'extension admise puis MOVE Overwrite: T sur l'original : LATEST et RECETTE -> 201 et un second document titré « DOC-… - titre » apparaît, original inchangé (document fantôme, cf. ECMDAV-12) ; MAIN -> 404, le voisin reste un document à part. Courrier, trois lignes : PUT ~$x.docx -> 201 et une pièce « ~$V3-essai » apparaît dans le courrier ; ._x.pdf -> 201 (pièce) ; .tmp et .odt# -> 409, chacun laissant un jumeau ECM vide à la corbeille (WDC-09). Texte en cause : README LATEST l.243 et l.247-249, repris à l'identique dans les README de MAIN et RECETTE (l.173 et 177). L'effet sur un vrai Word n'a pas pu être observé ici : la sévérité tient à ce que le README présente ce schéma comme pris en charge.
- **Effet pour l'utilisateur.** Un client qui enregistre par fichier temporaire puis renommage, schéma que le README attribue à Word et dit pris en charge, se voit refuser l'enregistrement, et côté courrier les fichiers de verrou de Word deviennent des pièces du dossier.

#### D02 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Les documents annoncent la traçabilité WebDAV de la lecture, du renommage et du reclassement (ECM) et de « chaque opération réseau » (courrier) ; seuls dépôts, réservations et mises à la corbeille ECM laissent une ligne.
- **Lignes essayées.** ECM : LATEST oui (2 passes), MAIN oui (1 passe), RECETTE oui (1 passe) ; courrier : LATEST oui (2 passes), MAIN oui (1 passe), RECETTE oui (1 passe) ; CLARKE : non testé
- **Observé.** ECM : 0 ligne d'audit après GET, HEAD, PROPFIND, GET par un autre compte, MOVE de renommage, MOVE de reclassement, opérations refusées et opérations sur dossiers ; lignes présentes, source webdav, pour PUT, LOCK, UNLOCK et DELETE (mise à la corbeille). Courrier : seules les lignes « Ajout pièce jointe » des PUT ; rien pour GET, PROPFIND, LOCK, UNLOCK, MOVE ni DELETE (qui ne laisse qu'une ligne « Mise à la corbeille » sur le jumeau ECM). Nuance ECM : renommage et reclassement laissent un suivi de champ dans le fil du document, hors journal d'audit. L'application ne journalise pas non plus lecture, renommage ni reclassement : ce sont les documents (README ECM l.266-268, WEBDAV.md de l'office, WEBDAV.md du courrier l.62-66) qui promettent plus que le produit. Même constat que ECMDAV-21 et WDC-17, dont cette fiche est le volet documentaire ; la suppression de pièce non tracée côté courrier, seul effet grave, est portée par WDC-07.
- **Effet pour l'utilisateur.** La documentation promet une traçabilité des lectures, renommages et reclassements qui n'existe ni par le lecteur réseau ni dans l'application ; un auditeur ne peut pas s'appuyer sur le journal pour ces gestes.

#### Constats nouveaux du lot « états figés »

- **(majeur ; LATEST, MAIN, RECETTE (exécuté sur les trois) ; CLARKE non testé) Courrier : deux enregistrements simultanés sur la même pièce reçoivent 204, un seul est enregistré (perte silencieuse)**
  - Observé : PUT simultanés sur la même pièce de /webdav/aite_courrier : toutes les réponses sont 204, mais une partie des versions n'existe pas en base et GET ne rend que le contenu d'un seul. LATEST : 8 simultanés, 3 salves par série -> 24 x 204 pour 3 versions créées (21 enregistrements perdus), deux séries ; 2 simultanés, 6 salves -> 12 x 204 pour 6 versions (6 perdus sur 12). MAIN : 18 perdus sur 24 et 4 sur 12. RECETTE : 17 sur 24 et 3 sur 12, puis 6 sur 16 et 5 sur 12. Le client n'a aucun moyen de le savoir. Mécanisme lu dans le journal et le code : le pont aite_courrier_ecm appelle _ecm_try_sync, qui ouvre « with self.env.cr.savepoint() » dans un « try / except Exception » ; ce point de sauvegarde commence par vider les écritures en attente, donc l'UPDATE de aite_courrier_document (latest_version_id, version_count) échoue en « could not serialize access due to concurrent update » AVANT la pose du point de sauvegarde ; l'erreur est avalée (simple WARNING « [courrier→ecm] … »), la transaction est avortée, le contrôleur répond 204 et la validation finale d'une transaction avortée vaut annulation sans erreur. Le nombre d'avertissements du pont égale le nombre d'enregistrements perdus (48 sur LATEST, 31 sur RECETTE). Le verrou factice (WDC-01) laisse justement deux personnes éditer la même pièce. La voie de l'application (deux téléversements simultanés) passe par le même code mais n'a pas été testée. Probabilité faible (il faut deux enregistrements dans la même fraction de seconde, davantage sous charge ou avec de gros fichiers), effet grave.
  - Reproduction : Pont aite_courrier_ecm installé. U=http://HOTE:PORT/webdav/aite_courrier/REF/Piece.pdf ; lancer ensemble : curl -s -o /dev/null -w '%{http_code}\n' -u a:pa -T a.pdf "$U" & curl -s -o /dev/null -w '%{http_code}\n' -u b:pb -T b.pdf "$U" & wait -> 204 et 204 ; puis select count(*) from aite_courrier_document_version where document_id=… : une seule version de plus ; GET ne rend qu'un des deux contenus ; journal : WARNING « [courrier→ecm] … could not serialize access due to concurrent update ». Rejouer quelques fois : la collision n'est pas systématique à 2. Script : /tmp/claude-0/s/497757247712/scratchpad/live/v-etats/concurrence.py <instance> <suffixe> 8 3 (scénarios G et G2).

- **(majeur ; LATEST, MAIN, RECETTE (2 passes chacune)) Gel juridique contournable par tout appel à add_version, pas seulement par WebDAV (extension de ECMDAV-04)**
  - Observé : Sur un document sous gel actif (gel sur le document ou sur son dossier), le dépôt par le formulaire de l'application est refusé, mais un appel direct à aite.ecm.document.add_version par XML-RPC, avec un compte Agent, ajoute la version (version_count 1 -> 2). La correction de ECMDAV-04 doit donc porter sur le modèle (add_version ou _check_document_access dans aite_ecm_records), sans quoi les autres voies resteront ouvertes. Seul l'appel XML-RPC a été exécuté ; l'API REST (aite_ecm_api) et un connecteur Nextcloud actif n'ont pas été testés.
  - Reproduction : Avec un compte Agent, sur un document sous gel actif : execute_kw(base, uid, mdp, 'aite.ecm.document', 'add_version', [[id], 'x.txt', '<contenu base64>']) -> la version est créée et validée (l'appel se termine par une erreur de sérialisation de la réponse, « cannot marshal », après validation : vérifier version_count en base).

- **(mineur ; RECETTE seulement (LATEST et MAIN répondent 403)) RECETTE : un compte en lecture seule reçoit 500 au lieu de 403 sur la racine courrier (PUT d'un nom nouveau, MOVE, DELETE)**
  - Observé : Compte demo.assist1 (lecture seule) sur une pièce d'un courrier visible : GET 200 ; PUT sur la pièce existante 403 ; PUT d'un nom nouveau 500 « Internal Server Error » ; MOVE 500 ; DELETE 500 ; deux passes identiques. La pièce reste intacte. Le journal montre l'AccessError d'Odoo (« You are not allowed to delete … ») non interceptée : le contrôleur courrier de RECETTE n'a pas la clause « except AccessError » présente sur LATEST et MAIN.
  - Reproduction : Sur RECETTE : curl -i -u demo.assist1:MDP -X DELETE http://HOTE:PORT/webdav/aite_courrier/REF/Piece.pdf -> 500 (403 attendu) ; de même pour un MOVE et pour un PUT vers un nom nouveau.

- **(mineur ; LATEST, MAIN, RECETTE (2 passes chacune)) PUT à l'adresse d'un document envoyé à la corbeille : 201 et création d'un nouveau document titré « DOC-… - titre »**
  - Observé : Un PUT sur l'adresse WebDAV d'un document ECM mis à la corbeille entre-temps répond 201 et crée un document actif neuf dont le titre reprend la référence de l'ancien (exemple : « DOC-2026-01584 - V3-corbeille-W1-r1 », référence DOC-2026-01590) ; le document en corbeille reste intact avec sa version. Cas d'usage : un utilisateur a le fichier ouvert, un collègue le met à la corbeille, l'utilisateur enregistre. Rien n'est perdu, mais un doublon au titre aberrant apparaît dans le dossier.
  - Reproduction : Mettre un document à la corbeille depuis l'application, puis curl -i -u LOGIN:MDP -T v2.txt 'http://HOTE:PORT/webdav/aite_ecm/DOSSIER/DOC-AAAA-NNNNN%20-%20Titre.txt' -> 201 ; un nouveau document « DOC-AAAA-NNNNN - Titre » apparaît dans le dossier.

- **(info ; LATEST, MAIN, RECETTE) Un document à la corbeille reste modifiable par l'API de l'application (version, titre, dossier, réservation)**
  - Observé : Sur un document inactif (corbeille), les appels XML-RPC d'un Agent aboutissent : add_version (1 -> 2 versions), write(name), write(folder_id), action_checkout. Par WebDAV le même document est invisible (MOVE 404, DELETE 404) : sur cet état, la voie WebDAV protège mieux que l'API. Hors périmètre WebDAV, signalé pour le tableau des états.
  - Reproduction : Mettre un document à la corbeille, puis appeler add_version ou write({'name': …}) sur son identifiant par XML-RPC avec un compte Agent.

- **(info ; LATEST et MAIN ; RECETTE non concernée (1 document + 7 versions)) 8 PUT simultanés du même nom nouveau créent 8 documents homonymes sur LATEST et MAIN**
  - Observé : Course à la création : 8 PUT simultanés vers le même nom inexistant -> 8 x 201 et 8 documents de même titre dans le dossier, à chacune des salves sur LATEST (3 séries de 3 salves) et sur MAIN. En séquence, LATEST fait du second PUT une version (204) : la détection d'homonyme ne tient pas sous concurrence. RECETTE : 1 x 201 et 7 x 204, un seul document à 8 versions (les conflits y sont rejoués par Odoo). Cas réel rare ; les homonymes restent adressables par leur préfixe de référence.
  - Reproduction : Lancer en parallèle 8 fois : curl -s -o /dev/null -w '%{http_code} ' -u LOGIN:MDP -T f.txt 'http://HOTE:PORT/webdav/aite_ecm/DOSSIER/Nouveau.txt' & ; puis compter les documents de titre « Nouveau » dans le dossier.

- **(info ; LATEST, MAIN, RECETTE (instances privées, pendant la saturation du PostgreSQL partagé)) Faute de connexion PostgreSQL, les serveurs WebDAV répondent 404, 401 ou 500, jamais 503 (constaté pendant la saturation du banc)**
  - Observé : Quand PostgreSQL refuse une connexion (limite de 100 atteinte vers 06:53 et de 07:07 à 07:09), Odoo journalise « Connection to the database failed » et la requête WebDAV reçoit 404 (base non résolue) ou 401 (échec pendant l'authentification) ; avec une réserve de connexions pleine côté Odoo (PoolError), 401 ou 500. Un client WebDAV comprend alors « fichier absent » ou « mot de passe refusé » au lieu de « service indisponible ». Défaut induit par l'environnement, non rejoué volontairement. À retenir surtout pour le banc : des 404 ou 401 inexpliqués relevés par d'autres postes dans ces fenêtres peuvent en venir.
  - Reproduction : Saturer max_connections de PostgreSQL (ou limiter --db_maxconn puis lancer plus de requêtes simultanées que la réserve), puis PROPFIND ou PUT avec des identifiants valides -> 404 ou 401.

- **(info ; Courrier : LATEST, MAIN, RECETTE ; ECM : MAIN et RECETTE (LATEST corrigé)) Hors lot : WDC-09 corroboré, y compris sur RECETTE ; sur MAIN et RECETTE un PUT ECM refusé laisse un document vide actif**
  - Observé : Courrier : chaque PUT refusé 409 sur un nom nouveau (.exe, .tmp, .odt#) laisse un document ECM vide à la corbeille et deux lignes d'audit (« Création document », « Mise à la corbeille »), 0 pièce côté courrier ; observé 12 fois sur LATEST, 6 fois sur MAIN et 6 fois sur RECETTE, ligne que la fiche WDC-09 ne citait pas. ECM : sur MAIN et RECETTE, un PUT refusé 409 (.exe) laisse un document vide ACTIF dans le dossier et une ligne « Création document » ; sur LATEST rien ne reste (point de sauvegarde du contrôleur).
  - Reproduction : curl -i -u LOGIN:MDP -T x.exe 'http://HOTE:PORT/webdav/aite_courrier/REF/x.exe' -> 409 ; puis chercher dans aite_ecm_document un document « x » inactif à 0 version. ECM : même PUT sous /webdav/aite_ecm/DOSSIER/ sur MAIN ou RECETTE -> 409 et un document « x » actif à 0 version.

**Non fait dans ce lot**

- Ligne CLARKE : aucune instance (le script de clonage ne propose que main, latest et recette), donc aucun essai ; seule lecture : son contrôleur ECM traite les exceptions comme celui de MAIN, sans point de sauvegarde.
- D01, étape 4 de la fiche : essai avec un vrai Word ou Excel sur un poste Windows, impossible ici ; la séquence « temporaire puis renommage » a été rejouée à la main avec curl, l'effet côté Word n'est donc pas observé.
- ECMDAV-04 avec un connecteur Nextcloud actif : module installé mais aucun serveur Nextcloud configuré sur le banc.
- Gel juridique par l'API REST (aite_ecm_api) : non testé ; seul l'appel XML-RPC direct à add_version l'a été.
- ECMDAV-20 en mode multi-processus (--workers) : non fait ; essais en mode multi-fil uniquement, suffisant pour reproduire sur LATEST.
- Perte silencieuse côté courrier : la voie de l'application (deux téléversements simultanés par l'interface) n'a pas été testée, seule la voie WebDAV l'a été.
- WDC-17 : les trois autres écarts documentaires de la fiche (clé d'API non mentionnée, « 401 systématique » en multi-base, nombre de tests du plan de test) n'ont pas été vérifiés.
- Une seule passe sur MAIN et une seule sur RECETTE pour ECMDAV-06, ECMDAV-07, ECMDAV-18, ECMDAV-21, ECMDAV-22, WDC-01, WDC-17 et D01 (deux passes sur LATEST pour chacune).
- ECMDAV-22 : la seconde langue n'a été activée que sur mes bases privées ; les bases du banc n'ayant que en_US active, le défaut n'y est pas observable en l'état.
- Serveurs partagés 8171-8173 : aucune vérification (interdit) ; tous les constats viennent de copies privées des bases prises en début de session.
- Séries de concurrence concurrence_main_r1 et concurrence_recette_r1 polluées par la saturation du PostgreSQL du banc (réponses 404 et 401) : non retenues, rejouées hors saturation.
- Bases privées non supprimées (dav_v3_latest, dav_v3_latest2, dav_v3_main, dav_v3_recette) : conservées pour relire les preuves en SQL ; à supprimer si le banc doit être nettoyé.

### 2.3 Confidentialité et droits

Lot « confidentialité et droits » : les neuf défauts suspectés se reproduisent tous, aucun n'est réfuté. Chacun a été rejoué au moins deux fois sur des instances privées (ports 8400-8406, bases dav_v1_*), d'abord sur LATEST, puis sur MAIN, et sur RECETTE quand c'était pertinent.
Le point rassurant d'abord : par WebDAV, aucune des deux racines ne laisse lire ni lister un document que l'application refuse. Vérifié avec demo.agent3 sur neuf documents (dossier réservé aux Managers, dossier de la Comptabilité, Confidentiel, Secret sans classement, corbeille, et trois jumeaux de courriers CONF/SEC du jeu de démonstration), LATEST deux fois et MAIN deux fois : l'application refuse, WebDAV répond 404 partout (nom exact, référence seule, titre seul, index HTML, DELETE, MOVE), rien n'est modifié. Même résultat pour le courrier confidentiel créé pour l'essai : ni ses pièces ni leur contenu ne sortent, par aucune des deux racines, pour un non-destinataire (Agent, Assistant, Audit).
Trois défauts majeurs de confidentialité et d'intégrité existent néanmoins sur les trois lignes (LATEST, MAIN, RECETTE) :
- WDC-12 : le lecteur ECM liste un dossier au nom de la référence du courrier confidentiel, et l'application ECM (Plan de classement, onglet Description) donne son objet à tous les rôles.
- Nouveau, hors WebDAV : à chaque étape du circuit, tous les membres du rôle de l'étape reçoivent une activité dont la note cite l'objet du courrier, même ceux à qui la fiche est refusée. Le jeu de démonstration en contient déjà quatre exemples (courriers CONF et SEC) pour demo.agent2.
- WDC-13 : Assistant, Comptabilité, Signataire et Archiviste, en lecture seule sur les pièces de courrier (403 par la racine courrier), remplacent le fichier servi d'une pièce en écrivant sur son jumeau ECM (204), sans ligne au journal du courrier et hors liste blanche (.zip accepté). Bornes vérifiées : le rôle Audit est refusé des deux côtés, une pièce finalisée est protégée (423), une pièce confidentielle n'est pas atteignable par un non-destinataire.
Un quatrième défaut majeur est d'installation (D-17) : après une installation neuve selon le guide, sur LATEST comme sur MAIN, le compte admin n'a aucun rôle AITE. Les menus ECM et Courrier sont invisibles et WebDAV répond 403 au listage, alors que le test express du guide WebDAV utilise admin/admin et attend un listage. Un clic dans Paramètres › Utilisateurs suffit, mais aucun document ne le dit.
Défauts confirmés de moindre portée : AUTH-05 (mineur, trois lignes), WDC-10 (mineur), ECMDAV-27 (mineur ; sur MAIN seul le volet « Sans classement » existe, et MKCOL y crée lui-même l'homonyme), DOC-01 (mineur ; un compte portail liste même les références de ses propres courriers, et RECETTE répond 500 au lieu de 403), ECMDAV-26 et WDC-21 (info).
État du banc : aucune écriture ni authentification sur les serveurs partagés, aucun fichier des dépôts modifié (git status vide sur les trois arbres). Mes cinq instances sont arrêtées ; les bases privées dav_v1_latest, dav_v1_main, dav_v1_recette, dav_v1_fresh et dav_v1_fresh_main sont conservées. Sur ces seules bases privées, j'ai changé puis remis le mot de passe de admin et web.base.url (LATEST), et créé une clé d'API jetable pour admin (expire sous 24 h, fichier supprimé). Un incident de banc est à connaître : vers 07:08 UTC, PostgreSQL était saturé (101 connexions pour 100) et mon instance neuve a servi quelques 404 génériques ; ces lignes sont annotées dans la trace, écartées, et l'essai a été rejoué proprement.
Scripts et 68 fichiers de trace : /tmp/claude-0/s/497757247712/scratchpad/live/v-confidentialite/ (sous-dossier traces).

#### WDC-12 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Par le pont courrier vers ECM, la référence et l'objet d'un courrier confidentiel sont visibles d'un non-destinataire : dossier ECM créé sans restriction, nommé d'après la référence, avec l'objet en description.
- **Lignes essayées.** LATEST : oui (2 essais demo.agent2, plus demo.audit, demo.assist1, demo.agent3) ; MAIN : oui (2 essais) ; RECETTE : oui (2 essais) ; CLARKE : non testé
- **Observé.** Courrier CONF « V1-Licenciement ZORGLUB7391 de M. Dupont », responsable demo.agent1, sans service (COUR-2026-0297 sur LATEST, COUR-2026-0296 sur MAIN, COUR-2026-0012 sur RECETTE). Application, pour demo.agent2 : search → [], read → AccessError, pièces et jumeaux ECM invisibles. /webdav/aite_courrier : référence absente de la racine ; PROPFIND, GET et HEAD sur le courrier et ses pièces → 404 « Not Found », identique à une référence inexistante (pas d'oracle). /webdav/aite_ecm : PROPFIND Depth 1 de /Courrier/2026/ → 207 qui liste la collection portant la référence, avec ses dates ; PROPFIND du dossier → 207 sans aucun fichier ; GET, HEAD et PROPFIND des jumeaux par nom exact, référence seule ou titre seul → 404 ; le mot secret n'apparaît dans aucune réponse WebDAV. Application ECM : aite.ecm.folder lu par demo.agent2 rend description = objet complet ; le menu ECM › Plan de classement lui est visible, la fiche du dossier a un onglet Description, la recherche par description trouve le dossier. Même résultat pour demo.audit, demo.assist1 et demo.agent3. Les noms et le contenu des pièces restent protégés. Gravité maintenue : la part WebDAV seule ne donne que la référence et des dates ; c'est l'application ECM qui donne l'objet, à tous les rôles.
- **Effet pour l'utilisateur.** Un agent non destinataire voit dans le lecteur réseau ECM un dossier au nom de la référence du courrier confidentiel et lit son objet dans ECM › Plan de classement ; il ne peut ni lister ni ouvrir les pièces.

#### WDC-13 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Un rôle en lecture seule sur les pièces de courrier y ajoute une version en écrivant sur le jumeau ECM, hors liste blanche du courrier et sans ligne au journal d'audit du courrier.
- **Lignes essayées.** LATEST : oui (2 essais + compléments) ; MAIN : oui (2 essais + compléments) ; RECETTE : oui (2 essais, demo.assist1) ; CLARKE : non testé
- **Observé.** Droits relevés : aite.courrier.document en écriture pour Agent et Administrateur seulement ; aite.ecm.document en écriture pour Agent, Assistant, Comptabilité, Signataire, Archiviste. Pour demo.assist1, demo.compta, demo.signer et demo.archive : PUT /webdav/aite_courrier/<REF>/V1-Rapport.pdf → 403 ; PUT sur le jumeau /webdav/aite_ecm/Courrier/2026/<REF>/DOC-… - V1-Rapport.pdf → 204. La pièce de courrier reçoit alors une nouvelle version au nom de ce compte, et le GET par /webdav/aite_courrier en tant que demo.agent1 rend le nouveau contenu (sha256 identique). Aucune ligne « Ajout pièce jointe » au journal du courrier ; seule la ligne ECM « Ajout de version » existe. Liste blanche : PUT d'un .zip par la racine courrier → 409, le même .zip sur le jumeau → 204, et la pièce est ensuite servie en V1-Rapport.zip. Le même contournement passe par l'application (dépôt d'une version sur la fiche ECM). Bornes : demo.audit → 403 des deux côtés ; pièce finalisée → 423 par le jumeau, pour Assistant, Agent et Manager ; pièce d'un courrier confidentiel non atteignable par un non-destinataire (jumeau invisible, contenu servi inchangé). Les versions antérieures restent dans l'historique. Gravité maintenue : atteinte à l'intégrité et à la traçabilité côté courrier, sans destruction.
- **Effet pour l'utilisateur.** Une assistante, un comptable, un signataire ou un archiviste, qui ne peuvent que lire les pièces de courrier, remplacent le fichier servi d'une pièce non finalisée en l'enregistrant depuis le lecteur ECM, sans trace au journal du courrier.

#### WDC-10 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Sur /webdav/aite_courrier, LOCK, UNLOCK et PROPPATCH répondent en succès sur une pièce figée, pour un rôle en lecture seule et sur un chemin inexistant.
- **Lignes essayées.** LATEST : oui (2 essais) ; MAIN : oui (2 essais) ; RECETTE : oui pour 3 des 5 gestes (2 passages) ; CLARKE : non testé
- **Observé.** Résultats identiques sur LATEST et MAIN, aux deux essais. LOCK d'une pièce finalisée par un Agent → 200 avec jeton, puis PUT → 423 « Locked ». LOCK par demo.assist1 (lecture seule) → 200, puis PUT → 403 ; LOCK par demo.audit → 200, UNLOCK → 204. LOCK sur COUR-1900-9999/x.docx (inexistant) → 200 ; UNLOCK → 204 ; PROPPATCH → 207 avec statut interne « 200 OK », alors que le PROPFIND du même chemin → 404. Observation supplémentaire : deux LOCK « exclusifs » successifs sur la même pièce par deux comptes → 200 puis 200, et le PROPFIND ne montre aucun lockdiscovery ; le verrou est donc fictif. Aucune écriture produite (12 versions avant, 12 après). Pas d'oracle sur un courrier confidentiel : un non-destinataire reçoit les mêmes 200 et 207 que pour un chemin inexistant. Témoin ECM : LOCK d'un document figé → 423, PROPPATCH et LOCK sur un chemin inexistant → 404. RECETTE : LOCK inexistant 200, LOCK par Assistant 200, PROPPATCH inexistant 207.
- **Effet pour l'utilisateur.** Le client reçoit un verrou accordé sur une pièce qu'il ne pourra pas enregistrer (figée, en lecture seule ou inexistante) et ne découvre le refus qu'à l'enregistrement ; le verrou n'empêche pas non plus un second utilisateur d'ouvrir la même pièce en modification.

#### WDC-21 — CONFIRMÉ — gravité retenue : info

- **Prétention vérifiée.** Les corps d'erreur de /webdav/aite_courrier sont émis en text/html et reprennent sans échappement une donnée fournie par le client (l'extension du fichier).
- **Lignes essayées.** LATEST : oui (2 essais) ; MAIN : oui (2 essais) ; RECETTE : oui (2 passages) ; CLARKE : non testé
- **Observé.** PUT /webdav/aite_courrier/<REF>/x.%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3E par demo.agent1 → 409 (refus correct, aucune pièce créée), Content-Type « text/html; charset=utf-8 », corps « Format de fichier non autorisé (« <img src=x onerror=alert(1)> »)… » avec la balise telle quelle ; en-tête X-Content-Type-Options: nosniff présent, pas de CSP. Témoin ECM : même refus en 409 mais en text/plain. Borne vérifiée sur LATEST : les pages d'index HTML (GET d'un dossier) échappent un nom piégé, en « &lt;img » côté courrier et en « _ » côté ECM ; seul le corps d'erreur est concerné. Gravité maintenue à info : il faut un PUT authentifié en Basic, qu'un navigateur n'émet pas depuis un lien, et le corps ne revient qu'à l'émetteur.
- **Effet pour l'utilisateur.** Aucun effet visible pour un utilisateur ; seul un outil qui afficherait ce corps d'erreur comme une page web interpréterait la balise.

#### ECMDAV-26 — CONFIRMÉ — gravité retenue : info

- **Prétention vérifiée.** Un compte portail, ou un compte interne sans rôle ECM, est authentifié par /webdav/aite_ecm et reçoit 207 sur la racine en Depth 0 ; seuls les droits le bloquent ensuite (403).
- **Lignes essayées.** LATEST : oui (2 essais) ; MAIN : oui (2 essais) ; RECETTE : oui (2 essais, 500 au lieu de 403) ; CLARKE : non testé
- **Observé.** Comptes créés sur les instances privées : v1.portail (groupe Portail seul) et v1.interne (Utilisateur interne sans rôle AITE), plus admin, lui aussi sans rôle. Pour les trois, sur LATEST et MAIN : PROPFIND Depth 0 de /webdav/aite_ecm/ → 207 ; Depth 1 → 403 avec le texte de l'AccessError, qui cite les noms des groupes AITE ; GET / → 403 ; PROPFIND de « Sans classement » → 403 ; PUT → 403 ; MKCOL → 403 ; LOCK → 403. Aucun objet créé (0 document, 0 dossier). Aucune donnée exposée. Sur RECETTE : Depth 0 → 207, puis 500 sur Depth 1, GET, PUT et LOCK (AccessError non convertie, trace au journal), MKCOL → 403. Gravité maintenue à info.
- **Effet pour l'utilisateur.** Un compte portail ou sans rôle qui tente de connecter le lecteur ECM n'est pas rejeté à l'identification : il obtient une racine valide puis un refus d'accès au premier listage, sans voir aucune donnée.

#### ECMDAV-27 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Sur /webdav/aite_ecm : (1) DELETE d'un dossier révèle s'il est vide avant tout contrôle de droits ; (2) un dossier réel nommé « Sans classement » est masqué par le dossier virtuel ; (3) un dossier ne contenant que de la corbeille est archivable, et un document restauré y devient introuvable.
- **Lignes essayées.** LATEST : oui, les trois volets (2 essais) ; MAIN : volet 2 seulement (2 essais) — volets 1 et 3 sans objet, MAIN ne supprime pas les dossiers (DELETE → 404) ; RECETTE : non testé
- **Observé.** LATEST, volet 1 : demo.agent3 n'a aucun droit d'écriture sur les dossiers. DELETE d'un dossier réservé aux Managers contenant un document qu'il ne voit pas (l'application lui affiche document_count = 0) → 409 « Le dossier … n'est pas vide. » ; DELETE du même type de dossier vide → 403 ; DELETE du dossier ECM du courrier confidentiel → 409. Les dossiers restent actifs. L'écart 409 / 403 lui apprend qu'un dossier contient des documents cachés. LATEST, volet 2 : un dossier racine « Sans classement » se crée sans refus dans l'application ; le PROPFIND Depth 1 de la racine rend alors deux réponses de même href, le document rangé dans le dossier réel n'est jamais listé et son GET → 404, alors que l'application le montre ; MKCOL « Sans classement » → 405. LATEST, volet 3 : MKCOL 201, PUT 201, DELETE du dossier non vide 409, DELETE du document 204, DELETE du dossier 204 (archivé alors qu'il contient un document en corbeille) ; après restauration du document dans l'application : GET par l'ancien chemin → 404, par « Sans classement » → 404, dossier absent de la racine ; le document reste visible dans l'application. MAIN : DELETE d'un dossier → 404 dans tous les cas ; volet 2 confirmé et aggravé, car MKCOL « Sans classement » → 201 à chaque appel et crée de vrais dossiers homonymes (trois après deux essais, relevé SQL). Gravité relevée de info à mineur pour le volet 3, qui correspond à un geste courant : supprimer un dossier depuis l'Explorateur, puis restaurer un de ses documents.
- **Effet pour l'utilisateur.** Un document restauré de la corbeille n'apparaît plus dans le lecteur réseau si son dossier a été supprimé entre-temps depuis l'Explorateur, et un dossier nommé « Sans classement » n'y montre jamais son contenu.

#### DOC-01 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** La documentation annonce qu'un compte portail n'a pas accès et reçoit 401 ; le code l'authentifie (207 sur la racine en Depth 0) et ne le bloque que par les droits (403).
- **Lignes essayées.** LATEST : oui (2 essais) ; MAIN : oui (2 essais) ; RECETTE : oui (2 essais) ; CLARKE : non testé
- **Observé.** Compte v1.portail (groupe Portail seul, mot de passe valide), module aite_courrier_portal installé. Jamais de 401 sur aucune ligne. /webdav/aite_ecm/ : Depth 0 → 207, Depth 1 → 403 (500 sur RECETTE). /webdav/aite_courrier/ : Depth 0 → 207 ; Depth 1 → 207 qui liste la référence du courrier dont ce tiers est l'expéditeur (COUR-2026-0299 sur LATEST, COUR-2026-0298 sur MAIN, COUR-2026-0014 sur RECETTE) — point laissé ouvert par la lecture, désormais tranché. PROPFIND de ce courrier → 403, GET de sa pièce → 403, PUT → 403 (500 sur RECETTE pour ces trois gestes) ; LOCK → 200, verrou fictif (voir WDC-10). Le compte ne voit rien d'autre que ses propres références, que le portail lui montre déjà. La documentation est donc fausse à la lettre : README de aite_ecm_webdav (« Les utilisateurs portail n'ont pas accès »), tableaux de dépannage (« 401 persistant : compte portail »), et l'étape 5.5 du scénario de recette (« compte portail : refusé »). Gravité relevée de info à mineur : affirmation de sécurité inexacte et étape de recette qui ne peut pas se dérouler comme écrite.
- **Effet pour l'utilisateur.** Un tiers du portail qui connaît son mot de passe peut connecter le lecteur réseau courrier et y voir la liste des références de ses propres courriers, sans pouvoir en ouvrir les pièces ; le dépannage documenté (« 401 : compte portail ») oriente mal.

#### AUTH-05 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Une authentification WebDAV par mot de passe d'un administrateur système réécrit web.base.url avec l'adresse utilisée par le client (sauf web.base.url.freeze), ce qui déplace l'adresse WebDAV et les liens « Ouvrir dans Office » de tous les utilisateurs.
- **Lignes essayées.** LATEST : oui (2 essais) ; MAIN : oui (2 essais) ; RECETTE : oui (2 essais) ; CLARKE : non testé
- **Observé.** web.base.url posé à une valeur de référence, puis un seul PROPFIND Depth 0 en admin:admin avec l'en-tête Host bidon.invalid:<port> → 207 et web.base.url = http://bidon.invalid:<port>. La fiche d'un document .docx lue par demo.agent1 passe de la référence à webdav_url = http://bidon.invalid:<port>/webdav/aite_ecm/… et office_uri = ms-word:ofe|u|http://bidon.invalid:<port>/…. Même effet par /webdav/aite_courrier/ avec Host 127.0.0.1. Témoins inchangés : demo.admin par mot de passe (il n'est pas dans base.group_system), clé d'API de admin (LATEST), paramètre web.base.url.freeze posé. Sur LATEST, le cache de 300 s fait que seule la première requête avec ces identifiants réécrit ; une seconde, aussitôt après, laisse la valeur. Sur MAIN et RECETTE, chaque requête réécrit. Occurrence naturelle relevée : mes propres essais antérieurs en admin:admin avaient déjà déplacé web.base.url vers http://localhost:8400 (LATEST) et http://localhost:8402 (MAIN), auteur admin, horodaté à la seconde de la requête. C'est le mécanisme standard de connexion d'Odoo ; WebDAV en ajoute un canal. L'essai force l'en-tête Host : derrière un mandataire qui impose le nom public, la dérive ne se produit pas. Valeurs restaurées après essai. Gravité maintenue à mineur.
- **Effet pour l'utilisateur.** Après qu'un administrateur système a connecté le lecteur réseau avec son mot de passe par localhost, une adresse IP ou un nom interne, l'adresse WebDAV affichée et le bouton « Ouvrir dans Office » de tous les utilisateurs pointent vers cette adresse.

#### D-17 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Après installation, le compte administrateur n'a aucun rôle AITE : menus ECM et Courrier invisibles, WebDAV refusé (403), sans qu'aucun document d'installation ne le dise.
- **Lignes essayées.** LATEST : oui, installation neuve selon docs/DEPLOIEMENT.md §2 (3 essais, dont un entièrement propre et deux partiellement touchés par un incident de banc) ; MAIN : oui, installation neuve (2 essais propres) ; RECETTE : pas d'installation neuve — sur la copie de la base du banc, admin sans rôle reçoit 500 au listage
- **Observé.** Bases neuves installées avec la commande du guide (-i aite_ecm,aite_ecm_webdav,aite_ecm_office,aite_ecm_records,aite_ecm_sae,aite_ecm_nextcloud,aite_ecm_nextcloud_courrier,aite_courrier_portal --without-demo=all), code de sortie 0, 24 modules AITE installés. Seul compte actif : admin. has_group rend False pour les 8 groupes AITE, qui ont chacun 0 membre. Menus racine visibles pour admin : Discuss, Contacts, Employees, Apps, Settings ; Courrier et ECM existent mais lui sont cachés. PROPFIND en admin:admin : Depth 0 → 207 et Depth 1 → 403 sur /webdav/aite_ecm/ comme sur /webdav/aite_courrier/ ; le corps du 403 nomme les groupes requis. search_count sur aite.courrier, aite.ecm.document et aite.ecm.folder → Fault d'accès. Après ajout manuel du groupe « Administrateur AITE Courrier » : menus Courrier et ECM visibles, Depth 1 → 207 sur les deux racines. Résultat identique sur MAIN. Même constat sur les bases du banc (suite complète + jeu de démonstration) : admin sans rôle, 403. Documentation : aucune mention d'un rôle à attribuer dans addons/LISEZMOI_INSTALLATION.md, docs/DEPLOIEMENT.md, docs/GUIDE_INSTALLATION_MISE_A_JOUR.md ni docs/recette/GUIDE_TEST_WEBDAV.md, dont le test express utilise LOGIN=admin PASS=admin et attend un multistatus ; l'étape « ECM › Configuration › Jeu de données de test » est inatteignable par le menu pour admin. Incident de banc : PostgreSQL saturé a produit des 404 génériques dans la seconde moitié de l'essai 1 et au début de l'essai 2 ; lignes annotées et écartées. Gravité maintenue à majeur pour le premier contact : toute installation neuve est touchée et le test documenté échoue ; le contournement est un clic, mais il n'est écrit nulle part.
- **Effet pour l'utilisateur.** Juste après l'installation, l'administrateur ne voit ni l'application ECM ni l'application Courrier, et le test WebDAV du guide, joué avec admin, répond 403 au lieu de lister : il peut conclure à tort que WebDAV ne fonctionne pas.

#### Constats nouveaux du lot « confidentialité et droits »

- **(majeur ; LATEST, MAIN, RECETTE (confirmé par exécution sur les trois) ; CLARKE non testé) L'objet d'un courrier confidentiel est envoyé, par les activités du circuit, à tous les membres du rôle de l'étape, y compris ceux à qui la fiche est refusée (hors WebDAV)**
  - Observé : Au lancement du circuit du courrier CONF de l'essai, une activité est créée pour chaque membre du rôle de l'étape « Réception » (demo.agent1, demo.agent2, demo.agent3, demo.admin). Résumé : « Courrier COUR-2026-0297 — étape « Réception » » ; note : « Le courrier « V1-Licenciement ZORGLUB7391 de M. Dupont » attend votre traitement… ». demo.agent2 et demo.agent3, à qui l'application refuse la fiche (« top-secret records »), lisent cette activité : par XML-RPC (mail.activity.search_read rend la note), et dans le client web, où la cloche charge un groupe « Other activities » contenant l'activité et où l'écran des activités affiche résumé, référence et note. Le jeu de démonstration contient déjà le cas : demo.agent2 détient des activités sur COUR-2026-0094 (CONF), COUR-2026-0062 (CONF), COUR-2026-0034 (Secret) et COUR-2026-0030 (CONF), toutes illisibles pour lui dans l'application, chacune donnant référence et objet. La notification « activité assignée » ne contient que la référence et le résumé, pas l'objet. Origine lue dans le code : /home/user/wt/latest/addons/aite_courrier_core/models/aite_courrier.py, méthode _notify_step_assignees (lignes 301-328), qui programme l'activité pour tous les utilisateurs du rôle sans tenir compte de la confidentialité ; même méthode sur MAIN (ligne 301) et RECETTE (ligne 235).
  - Reproduction : 1) En demo.agent1, créer un courrier de confidentialité « Confidentiel », responsable demo.agent1, sans service, puis Lancer le circuit. 2) En demo.agent2, vérifier que la fiche est refusée. 3) En demo.agent2, ouvrir la cloche des activités › « Other activities », ou appeler mail.activity.search_read([('res_model','=','aite.courrier'),('res_id','=',<id>)], ['summary','note']) : la note contient l'objet du courrier.

- **(mineur ; MAIN uniquement (LATEST répond 405 « Un dossier « Sans classement » existe déjà ici. ») ; RECETTE non testé) MAIN : MKCOL crée un vrai dossier « Sans classement » à chaque appel (homonymes du dossier virtuel)**
  - Observé : Sur MAIN, MKCOL /webdav/aite_ecm/Sans classement en demo.admin → 201 aux deux essais, alors qu'un dossier réel de ce nom existait déjà. Relevé SQL après deux essais : trois dossiers racine actifs nommés « Sans classement » (ids 759, 760, 764). Le PROPFIND de la racine rend alors des réponses de même href, et le contenu de ces dossiers réels n'est jamais listé (voir ECMDAV-27, volet 2).
  - Reproduction : Sur une instance MAIN : curl -i -u <manager>:<mdp> -X MKCOL '<hôte>/webdav/aite_ecm/Sans%20classement' deux fois de suite → 201 puis 201 ; puis PROPFIND Depth 1 de la racine : plusieurs réponses de même href.

- **(mineur ; RECETTE uniquement (MAIN et LATEST convertissent l'AccessError en 403 avec un message explicite)) RECETTE : un compte sans rôle AITE ou un compte portail reçoit 500 « Internal Server Error » au lieu de 403**
  - Observé : Sur l'instance privée RECETTE, pour v1.portail, v1.interne et admin (sans rôle), aux deux essais. /webdav/aite_ecm/ : PROPFIND Depth 1, GET, PUT et LOCK → 500 avec un corps vide. /webdav/aite_courrier/ : PROPFIND d'un courrier, GET et PUT d'une pièce → 500 « Internal Server Error ». Le journal du serveur porte la trace « odoo.exceptions.AccessError: You are not allowed to access 'Courrier' ». Aucune donnée exposée ; le diagnostic devient en revanche impossible côté client, là où MAIN et LATEST nomment les groupes requis.
  - Reproduction : Sur une instance RECETTE, avec un compte interne sans rôle AITE (admin après installation, par exemple) : curl -i -u admin:<mdp> -X PROPFIND -H 'Depth: 1' '<hôte>/webdav/aite_ecm/' → 500.

- **(info ; LATEST, MAIN (2 essais chacun) ; RECETTE et CLARKE non testés) La détection de doublons révèle la référence d'un document ECM invisible dont le contenu est identique à un fichier déposé**
  - Observé : demo.agent3 dépose par PUT sur /webdav/aite_ecm un fichier de contenu identique à un document Confidentiel qu'il ne peut pas lire. Son propre document affiche alors duplicate_count = 1 et duplicate_ids pointant vers le document caché, et son fil reçoit le message « ⚠ Contenu identique détecté dans : DOC-2026-01514 », référence du document caché. La lecture de ce document lui reste refusée. Témoin : un contenu différent ne produit ni doublon ni message. Il faut déjà détenir le fichier exact : la fuite se limite à l'existence et à la référence. Origine lue : /home/user/wt/latest/addons/aite_ecm_document/models/aite_ecm_document.py, recherches en sudo aux lignes 245-255 et 441-446 ; le même dépôt par l'application passe par ce code.
  - Reproduction : 1) Un manager crée un document ECM Confidentiel avec un fichier F. 2) Un agent non habilité dépose F ailleurs : curl -u agent:<mdp> -T F '<hôte>/webdav/aite_ecm/<dossier ouvert>/sonde.txt' → 201. 3) Il lit le fil de son document : le message cite la référence du document confidentiel.

- **(info ; LATEST, MAIN (un passage chacun, dans les compléments de WDC-13) ; RECETTE non testé) Un non-destinataire peut déposer un document étranger dans le dossier ECM d'un courrier confidentiel**
  - Observé : demo.assist1, à qui le courrier confidentiel est refusé (PUT par /webdav/aite_courrier → 404), fait un PUT sur /webdav/aite_ecm/Courrier/2026/<REF>/ au nom du jumeau d'une pièce confidentielle → 201. Un nouveau document ECM de confidentialité Interne, sans lien avec le courrier, apparaît dans le dossier ECM du courrier confidentiel (DOC-2026-01511 sur LATEST, DOC-2026-01427 sur MAIN). La pièce confidentielle, ses versions et le contenu servi au destinataire sont inchangés. Le rôle Audit est refusé (403). Conséquence limitée : pollution du dossier, pas de lecture ni d'écrasement.
  - Reproduction : Avec un compte ayant le droit de créer des documents ECM mais non destinataire d'un courrier confidentiel <REF> : curl -i -u compte:<mdp> -T f.txt '<hôte>/webdav/aite_ecm/Courrier/<année>/<REF>/note.txt' → 201.

- **(info ; LATEST (un passage) ; autres lignes non testées) Le rôle Audit lit au journal d'audit la référence et les noms des pièces d'un courrier confidentiel qui lui est refusé (probablement voulu, à confirmer)**
  - Observé : demo.audit ne peut pas lire le courrier confidentiel de l'essai ni ses pièces (application et WebDAV : refus). Le journal d'audit, réservé aux rôles Audit et Administrateur, lui rend en revanche les lignes « Ajout pièce jointe » de ce courrier, avec la référence et le nom des deux pièces. Aucun contenu n'est exposé. C'est cohérent avec la fonction d'audit, mais cela contourne de fait le cloisonnement Confidentiel pour les noms de pièces.
  - Reproduction : En demo.audit : aite.courrier.audit.log.search_read([('res_ref','ilike','<début du nom de pièce>')], ['name','res_ref','detail']) sur un courrier confidentiel dont il n'est pas destinataire.

**Non fait dans ce lot**

- Ligne CLARKE : aucun essai (pas de base ni d'instance de banc pour cette ligne à mon poste) ; les verdicts ne valent pas pour elle.
- Clients réels absents du banc (Explorateur Windows, Word, LibreOffice) : le comportement de Word face au verrou fictif (WDC-10), le montage d'un lecteur par un compte portail (DOC-01, ECMDAV-26) et l'échec effectif de « Ouvrir dans Office » après dérive de web.base.url (AUTH-05) ne sont pas observés ; seuls les codes HTTP et les valeurs des champs le sont.
- WDC-13 : limite de taille (50 Mo côté courrier, 100 Mo côté ECM) non testée, volontairement, sur une machine partagée et chargée ; seule l'extension .zip a été essayée pour la liste blanche (xml et json non essayés).
- Contrôle « au-delà du lot » (documents ECM refusés par l'application) : joué deux fois sur LATEST et deux fois sur MAIN, pas sur RECETTE, où seul le jumeau du courrier confidentiel a été tenté (404).
- RECETTE : WDC-10 contrôlé pour 3 gestes sur 5 seulement ; ECMDAV-27 non testé ; D-17 sans installation neuve (constat sur la copie de la base du banc uniquement).
- Nouveaux constats « document étranger dans le dossier ECM d'un courrier confidentiel » et « journal d'audit lu par le rôle Audit » : un seul passage par ligne, sans rejeu dédié.
- Activités : le contenu des courriels réellement envoyés n'a pas été contrôlé ; seuls les messages enregistrés en base et l'écran des activités l'ont été.
- Observé en passant, non investigué : sur la copie de la base LATEST, deux dossiers racine homonymes « L3-rclone-sync » (objets d'un autre agent) donnent deux réponses de même href au PROPFIND de la racine ; l'origine de ce doublon n'a pas été recherchée.
- Les bases privées dav_v1_latest, dav_v1_main, dav_v1_recette, dav_v1_fresh et dav_v1_fresh_main n'ont pas été supprimées ; seules les instances sont arrêtées.

### 2.4 Installation, déploiement, outillage

Lot « installation, déploiement, outillage » : 11 prétentions vérifiées par exécution sur 20 bases privées (ports 8430-8449). 10 confirmées, 1 partielle (D15, faute de Windows et de Caddy), aucune réfutée ; 4 constats nouveaux.
État côté WebDAV : sur une base neuve de LATEST, les deux racines s'installent sans erreur et répondent comme attendu dès que le compte a un rôle AITE (OPTIONS 200 « DAV: 1, 2 », 401 sans identifiants, 207 au listage, harnais 0 échec). Ce qui ne tient pas, c'est le chemin documenté pour y arriver.
Écarts entre la documentation d'installation et ce qui se passe (base neuve LATEST, chaque point mesuré au moins deux fois sauf mention) :
1. LISEZMOI « un seul module suffit » (-i aite_ecm) : 17 modules ; /webdav/aite_courrier répond, /webdav/aite_ecm répond 404 tant qu'on n'installe pas aite_ecm_webdav.
2. Commande du GUIDE §4 (25 modules dont aite_courrier_sign_oca) : arrêt en erreur (code 255), rien d'installé, page de connexion en erreur 500 au redémarrage. La variante « sans signature » passe (24 modules). Aucune ligne du dépôt ne fournit sign_oca.
3. Étape manquante : aucun guide ne dit de donner un rôle AITE au compte. Avec admin/admin, le compte des exemples : ni Courrier ni ECM dans les menus ; lecteur réseau à 207 sur la racine seule, 403 dès le listage ; test_webdav.py documenté en échec (12 réussis, 2 échoués, code 1). Après ajout du rôle « Administrateur AITE Courrier » : 207 et 0 échec.
4. Résultat attendu « 34 réussis, 0 échoués » jamais obtenu : 44 réussis et 2 ignorés sur base neuve, 67 réussis et 1 ignoré avec le jeu de démonstration.
5. db_name : les guides annoncent 401 sur un serveur multi-base ; on obtient 404 partout (LATEST et MAIN), le symptôme que le dépannage attribue à « module non installé ». Une seule base visible suffit, même sans db_name.
6. Caddyfile d'exemple : /websocket vers 8072, port fermé hors mode multi-processus ; sans effet sur WebDAV.
7. Compteurs : « 28 » modules (29), « 25 autres » (26), « 302 tests » (333 calculés par le script, 263 tests réels) ; « 7 modules » pour les deux modules WebDAV (8 installés avec le dossier addons complet, vu sur une seule base).
8. Mise à jour « Toute la suite AITE » : 8 modules sur 24 ; sans conséquence visible de MAIN vers LATEST (vérifié).
9. Jeu de démonstration : la tâche planifiée ne termine jamais (constat du coordinateur confirmé sur LATEST et MAIN). Le script du README termine en 20 à 61 s mais laisse la tâche échouer toutes les 2 minutes ; seul le bouton « Tout générer maintenant » termine proprement.
Incident de banc à connaître : la limite de 100 connexions PostgreSQL a été atteinte à 06:53-06:54 et 07:07-07:09 (785 refus dans /var/log/postgresql/postgresql-16-main.log, surtout pour les rôles odoo_recette et odoo_main). Mes instances privées, jusqu'à dix à la fois, occupaient une part notable du quota ; je les ai ramenées à une ou deux à partir de 07:11. Un de mes essais a échoué pour cette raison et a été rejoué ; d'autres agents ont pu voir des erreurs passagères à ces minutes (relevé : /tmp/claude-0/s/497757247712/scratchpad/live/v-installation/traces/incident_connexions_postgresql.txt).
Serveurs partagés : aucune requête HTTP ; seulement la lecture de leurs journaux et un SELECT sur dav_recette. Aucun fichier des dépôts modifié (git status vide sur les quatre lignes). Toutes mes instances sont arrêtées ; mes 20 bases (dav_v4_*, t_v4_*, 829 Mo) sont laissées en place comme preuve.

#### D-06 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** « Un seul module suffit » (-i aite_ecm) n'installe ni aite_ecm_webdav ni huit autres modules de la suite : la racine /webdav/aite_ecm reste absente.
- **Lignes essayées.** LATEST : oui (base neuve, 2 séries de sondes) ; MAIN : oui (base neuve, 2 séries) ; RECETTE : oui (base neuve, 2 sondes) ; CLARKE : non testé (manifeste lu seulement)
- **Observé.** Commande du LISEZMOI à la lettre (odoo-bin -d <base> -i aite_ecm --stop-after-init) sur base neuve : code 0, 0 ligne ERROR, « 53 modules loaded ». Sur les trois lignes, 17 modules aite_* installés : aite_courrier, _base, _capture, _core, _ecm, _ged, _ocr, _reponse, _validation, _webdav, _workflow, aite_ecm, aite_ecm_api, _document, _dossier, _share, _workflow. Non installés : aite_ecm_webdav, aite_ecm_office, aite_ecm_records, aite_ecm_sae, aite_ecm_nextcloud, aite_ecm_nextcloud_courrier, aite_courrier_portal, aite_ecm_demo (et aite_courrier_sign_oca sur LATEST), plus les 3 modules Enterprise. Serveur relancé : OPTIONS /webdav/aite_ecm et /webdav/aite_ecm/ -> 404, PROPFIND -> 404 ; OPTIONS /webdav/aite_courrier -> 200 avec « DAV: 1, 2 », PROPFIND anonyme -> 401. Nuance qui ne réfute pas : la phrase du LISEZMOI (LATEST l.37-38) promet « la suite Courrier et la Fondation ECM », ce que les 17 modules fournissent ; aite_ecm_webdav est cité plus bas dans le tableau « Bureautique et interopérabilité », sans qu'il soit écrit qu'il faut l'installer à part.
- **Effet pour l'utilisateur.** Celui qui installe « le seul module » a le lecteur réseau des courriers mais pas celui de l'ECM : l'adresse /webdav/aite_ecm répond 404 tant qu'il n'ajoute pas aite_ecm_webdav.

#### D-17 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Après installation, le compte administrateur n'a aucun rôle AITE : menus Courrier et ECM invisibles, WebDAV refusé (403), sans qu'aucun document d'installation ne le dise.
- **Lignes essayées.** LATEST : oui (3 bases neuves : -i aite_ecm, tutoriel à 2 modules, guide à 24 modules ; 2 essais chacune) ; MAIN : oui (2 bases : -i aite_ecm, DEPLOIEMENT §2 à 24 modules ; 2 essais) ; RECETTE : oui (1 base, 2 sondes : 500 au lieu de 403)
- **Observé.** Sur chaque base neuve, admin (uid 2) : has_group faux pour les 8 groupes aite_courrier_base.group_*, les 8 groupes ont 0 membre, base.group_system vrai. search_count sur aite.courrier, aite.ecm.document, aite.ecm.folder -> erreur d'accès. Applications chargées par le client web (ir.ui.menu.load_menus) : Discuss, Contacts, Employees, Apps, Settings ; ni Courrier ni ECM, donc l'entrée « ECM › Configuration › Jeu de données de test » du README est inatteignable. WebDAV avec admin:admin sur les deux racines (LATEST et MAIN) : OPTIONS 200, PROPFIND anonyme 401, PROPFIND Depth 0 -> 207 (la racine seule), PROPFIND Depth 1 -> 403 avec le corps « Vous n'êtes pas autorisé à accéder aux enregistrements 'Dossier de classement ECM' (aite.ecm.folder) … groupes suivants : AITE Courrier/Administrateur AITE Courrier … ». Commande documentée test_webdav.py --login admin --password admin : « 12 réussis, 2 échoués, 2 ignorés », code 1 (2 bases LATEST, 1 base MAIN). Après ajout du groupe « Administrateur AITE Courrier » : 207 sur les deux racines (ECM : 9 à 10 réponses dont « Sans classement »), applications Courrier et ECM visibles, harnais sans échec sur LATEST. Recherche dans LISEZMOI, GUIDE_INSTALLATION, DEPLOIEMENT, TUTORIEL_WEBDAV_HTTPS, DEPLOIEMENT_WEBDAV_WINDOWS, GUIDE_TEST_WEBDAV : aucune consigne d'attribuer un rôle (seul SCENARIO_WEBDAV, étape 0.3, parle de comptes « rôle Agent ») ; aucun tableau de dépannage n'a de ligne « 403 au listage ».
- **Effet pour l'utilisateur.** Après une installation réussie, l'administrateur ne voit ni Courrier ni ECM dans Odoo et son lecteur réseau se connecte mais refuse d'afficher son contenu, jusqu'à ce qu'il se donne lui-même un rôle AITE, ce qu'aucun guide ne lui dit.

#### D-02 — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** sign_oca et le paquet de livraison décrits par le guide sont absents du dépôt : la commande d'installation du guide ne peut pas aboutir depuis un checkout.
- **Lignes essayées.** LATEST : oui (2 bases neuves, commande puis redémarrage puis reprise) ; MAIN, RECETTE, CLARKE : sans objet pour l'exécution (aite_courrier_sign_oca n'y existe pas), contrôle statique fait sur les 4 lignes
- **Observé.** Commande du guide §4 à la lettre (25 modules dont aite_courrier_sign_oca, --load-language=fr_FR --without-demo=all --stop-after-init) : code de sortie 255. Journal : « 1 modules loaded », WARNING « Transient module states were reset », ERROR « Failed to load registry », CRITICAL « Failed to initialize database », puis odoo.exceptions.UserError: Vous essayez d'installer le module "aite_courrier_sign_oca" qui dépend du module "sign_oca". Mais ce dernier n'est pas disponible sur votre système. État de la base : 0 module installé, module base à l'état uninstalled, 29 modules aite_* uninstalled, sign_oca inconnu ; comptes et langue fr_FR créés. Étape suivante du guide (redémarrage du service) : GET /web/login -> 500 (ValueError: External ID not found in the system: web.login), /web -> 303, /webdav/aite_ecm et /webdav/aite_courrier -> 404 (2 bases, 2 essais). La même commande sans aite_courrier_sign_oca (variante « Sans signature » du guide), rejouée sur la base non recréée : code 0, 0 ERROR, 60 modules dont 24 aite_* (2 bases). Statique : aucune des 4 lignes ne suit de dossier oca/, enterprise/ ou sign_oca, ni d'archive .zip ; sign_oca n'existe nulle part sur le banc. Le guide décrit lui-même le symptôme en §7 (« sign_oca introuvable à l'installation ») mais suppose un paquet aite-suite-18.0-<commit>.zip que le dépôt ne contient pas et ne sait pas produire.
- **Effet pour l'utilisateur.** En suivant le guide avec le seul dépôt, l'installation s'arrête sur une erreur, rien n'est installé et la page de connexion d'Odoo affiche « 500 Internal Server Error » jusqu'à ce qu'on relance la commande sans le module de signature.

#### D-07 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** La commande de mise à jour « Toute la suite AITE » de docs/DEPLOIEMENT.md ne met à niveau que 8 modules sur 24, et les compteurs du document sont périmés sur LATEST.
- **Lignes essayées.** LATEST : oui (base installée avec le code MAIN puis code LATEST, 2 essais) ; MAIN : oui (commande de MAIN : 1 essai ; « -u aite_ecm » du LISEZMOI de MAIN : 1 essai) ; RECETTE : non testé
- **Observé.** Base installée avec le code MAIN par la commande de DEPLOIEMENT.md §2 : 60 modules dont 24 aite_*. Code LATEST puis commande l.90 : code 0, 8 modules rechargés (aite_courrier_portal, aite_ecm, aite_ecm_nextcloud, aite_ecm_nextcloud_courrier, aite_ecm_office, aite_ecm_records, aite_ecm_sae, aite_ecm_webdav), 16 non rechargés. Versions restées en base derrière le disque : aite_courrier_base 18.0.1.0.1 contre 18.0.1.2.1, aite_courrier_webdav 18.0.1.0.1 contre 18.0.1.1.1, aite_ecm_document 18.0.2.0.1 contre 18.0.2.0.2 (identique au second essai). Avec « -u aite_courrier_base » : 24 sur 24, aucun retard. Code MAIN et même commande : 8 modules ; « -u aite_ecm » du LISEZMOI de MAIN : 1 seul module. Compteurs LATEST : ls addons | grep -c aite_ rend 29 (document : 28) ; « Les 25 autres » sont 26. Impact réel mesuré de MAIN vers LATEST : la base mise à niveau à moitié fonctionne avec le code LATEST — Paramètres s'ouvre et s'enregistre, PROPFIND 207 sur les deux racines, harnais « 44 réussis, 0 échoués », 0 ERROR au journal, aucun champ stocké sans colonne (4262 champs examinés) ; seule différence de données avec la mise à niveau complète : l'identifiant technique aite_courrier_base.model_res_config_settings. Les trois modules en retard n'ont changé qu'en Python entre les deux lignes.
- **Effet pour l'utilisateur.** Aujourd'hui l'exploitant ne voit rien de cassé, seulement trois numéros de version restés anciens dans la liste des applications ; le jour où un module de base livrera une vue, un droit ou une donnée modifiés, cette commande ne les appliquera pas.

#### D-10 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** docs/recette/uat_interfaces.py : faux échec dès la deuxième exécution sur une même base, option --db documentée mais inexistante, racine courrier non contrôlée, document réel réécrit.
- **Lignes essayées.** LATEST : oui (3 exécutions) ; MAIN : oui (3 exécutions) ; CLARKE : version corrigée du script jouée 2 fois sur l'instance LATEST ; RECETTE : non testé
- **Observé.** Instance privée LATEST (copie de la base de démonstration), compte demo.archive. Option --db, montrée en tête du script (l.13-14) : « error: unrecognized arguments: --db dav_v4_uat », code 2. Exécution 1 : 6 contrôles, 0 échec, « DOC-2026-01202 - L3-rapport.docx » réenregistré (5010 -> 31 octets), code 0. Exécutions 2 et 3 : « ÉCHEC Enregistrement depuis le lecteur réseau (PUT) — Anomaly: le contenu n'a pas changé après l'enregistrement », « 6 contrôle(s), 1 en échec », code 1. En base, le document 1202 reçoit bien une nouvelle version à chaque exécution (v3, v4, v5, 31 octets, même empreinte) : le serveur a enregistré, c'est le contrôle qui se trompe (contenu constant envoyé l.154, différence exigée l.162-163). Les 6 contrôles ne visent que /webdav/aite_ecm. MAIN (copie privée) : exécution 1 correcte (« DOC-2026-01410 - L3-note.txt », 89 -> 31 octets), exécutions 2 et 3 en échec identique, code 1. Contre-épreuve : la version CLARKE du script, 2 fois sur la même instance LATEST : 12 contrôles, 0 échec.
- **Effet pour l'utilisateur.** Le testeur qui relance la recette automatique lit « ÉCHEC Enregistrement depuis le lecteur réseau » alors que le serveur a bien enregistré, et un vrai document de sa base a été remplacé par 31 octets factices.

#### D-05 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Les totaux de tests déclarés sont gonflés de 2 pseudo-entrées par classe, et le chiffre 302 est périmé sur LATEST (333 calculés).
- **Lignes essayées.** LATEST : oui (ma campagne sur base neuve + journal du coordinateur, mêmes chiffres) ; MAIN : oui (idem) ; CLARKE : calcul sur le journal du coordinateur seulement (322) ; RECETTE : non testé
- **Observé.** Campagne rejouée sur base neuve t_v4_latest avec la commande et le calcul de run_tests.sh : « Total : 333 test(s) — 0 en échec », alors qu'Odoo écrit dans le même journal « 0 failed, 0 error(s) of 263 tests ». 35 classes, 263 méthodes, 263 + 2 x 35 = 333, concordance module par module (aite_courrier : 1 méthode comptée 3 ; aite_courrier_base 38 ; aite_ecm_webdav 24). MAIN (t_v4_main) : 303 pour 237 méthodes et 33 classes. Cause dans Odoo : odoo/tests/suite.py ajoute une entrée setUpClass et une entrée tearDownClass par classe aux statistiques. Documents de LATEST : PLAN_DE_TEST l.7 « 302 tests, 25 modules » ; tableau par module de somme 302 (aite_courrier_base 23 au lieu de 38, aite_ecm_webdav 9 au lieu de 24, aite_courrier_portal 14 au lieu de 15) ; fiches commerciale et avant-vente « 302 » ; run_tests.sh l.69 donne AITE_MIN_TESTS=302 en exemple. MAIN : 302 déclaré, 303 mesuré. Le chiffre « 349 avec la signature » n'est pas vérifiable ici (sign_oca absent).
- **Effet pour l'utilisateur.** Aucun effet sur le fonctionnement : les chiffres de tests de la documentation sont faux (302 annoncés, 333 calculés par le script, 263 tests réels sur LATEST) et le plancher donné en exemple laisserait passer une campagne amputée.

#### DOC-03 — CONFIRMÉ — gravité retenue : info

- **Prétention vérifiée.** Serveur multi-base sans db_name : la documentation annonce 401, Odoo conduit à 404 ; les replis de _resolve_db ne sont jamais atteints, et s'ils le sont (modules chargés par --load) la requête authentifiée plante.
- **Lignes essayées.** LATEST : oui (2 processus, 2 essais chacun, plus la variante --load) ; MAIN : oui (2 processus, 2 essais chacun) ; CLARKE : non testé ; RECETTE : non testé
- **Observé.** Instance privée sans -d ni --db-filter (26 bases visibles du rôle odoo_latest ; /web/login redirige vers le sélecteur de base) : OPTIONS /webdav/aite_ecm, /webdav/aite_ecm/, /webdav/aite_courrier, /webdav/aite_courrier/ -> 404 ; PROPFIND anonyme -> 404 ; PROPFIND avec demo.admin, Depth 0 et 1 -> 404 ; 0 ERROR au journal ; jamais de 401. Même résultat sur MAIN (10 bases visibles), avec --db-filter couvrant deux bases et avec -d listant deux bases. Variante --load=base,web,aite_ecm_webdav,aite_courrier_webdav avec -d deux bases : OPTIONS 200, PROPFIND anonyme 401, PROPFIND avec identifiants valides -> 500 sur les deux racines, « TypeError: 'NoneType' object is not callable » dans request.update_env, appelé à aite_ecm_webdav/controllers/webdav.py l.106 et aite_courrier_webdav/controllers/webdav.py l.108 (8 occurrences pour 8 requêtes).
- **Effet pour l'utilisateur.** Sur un serveur à plusieurs bases sans db_name, le lecteur réseau répond 404 et non 401 : l'exploitant qui consulte le tableau de dépannage croit que le module n'est pas installé.

#### D03 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Symptôme db_name : les guides annoncent 401, le routage d'Odoo conduit à 404 ; « toujours indispensable » est inexact quand une seule base est visible.
- **Lignes essayées.** LATEST : oui (5 configurations, 2 essais chacune ; 2 d'entre elles rejouées dans un second processus) ; MAIN : oui (sans base désignée et --db-filter d'une base) ; CLARKE, RECETTE : non testé
- **Observé.** LATEST, instance privée, rôle odoo_latest. Sans -d ni --db-filter : 404 sur OPTIONS et PROPFIND, avec ou sans identifiants (les guides annoncent 200 puis 401). --db-filter exact d'une seule base, sans -d : OPTIONS 200 « DAV: 1, 2 », PROPFIND anonyme 401 (Basic realm « AITE ECM » et « AITE Courrier WebDAV »), PROPFIND demo.admin 207 (23 réponses ECM, 111 courrier). -d d'une seule base : 200, 401, 207. --db-filter de deux bases ou -d de deux bases : 404 partout. MAIN : 404 sans base désignée ; 200, 401, 207 avec --db-filter d'une base. Le 404 est le symptôme que DEPLOIEMENT_WEBDAV_WINDOWS (l.151 et §5), GUIDE_TEST_WEBDAV (§4) et le tutoriel attribuent à « module non installé ou Odoo non redémarré ».
- **Effet pour l'utilisateur.** L'exploitant d'un serveur à plusieurs bases qui oublie db_name voit « 404 » et non le « 401 » décrit : il cherche du côté de l'installation du module au lieu de corriger odoo.conf.

#### D05 — CONFIRMÉ — gravité retenue : mineur

- **Prétention vérifiée.** Le critère de recette du harnais « 34 réussis, 0 échoués » est inatteignable avec la commande documentée.
- **Lignes essayées.** LATEST : oui (copie de la base de démonstration : 2 essais ; 2 bases neuves : 2 essais avec rôle, 1 sans rôle chacune) ; MAIN : sans objet (ses documents n'annoncent pas 34 ; harnais de MAIN joué, voir constats nouveaux) ; RECETTE, CLARKE : non testé
- **Observé.** Commande du tutoriel §7 sur instance privée LATEST avec les deux racines et le jeu de démonstration (demo.admin) : « Résultat : 67 réussis, 0 échoués, 1 ignorés », code 0, deux fois. Variantes : --root ecm -> 33 réussis, 1 ignoré ; --root courrier -> 34 réussis ; --root ecm --strict -> 34 ; deux racines --strict -> 68. Sur base neuve installée selon le tutoriel §1 puis selon le guide §4, compte doté d'un rôle : « 44 réussis, 0 échoués, 2 ignorés » (cycle de vie courrier ignoré faute de courrier enregistré, ce que le tutoriel signale). Avec le compte admin/admin des exemples, sans rôle : « 12 réussis, 2 échoués, 2 ignorés », code 1. Le « 34 » n'apparaît qu'en limitant le harnais à une racine, ce que la commande documentée ne fait pas. La variante « 36 avec --collection » du lecteur n'a pas été jouée.
- **Effet pour l'utilisateur.** Le testeur qui suit le tutoriel n'obtient jamais la ligne attendue « 34 réussis, 0 échoués » : il lit 67 réussis (44 sur base neuve), ce qui est un succès mais ne correspond pas au critère écrit.

#### D15 — PARTIEL — gravité retenue : mineur

- **Prétention vérifiée.** Le Caddyfile d'exemple renvoie /websocket vers le port 8072, qu'un Odoo sous Windows n'ouvre pas.
- **Lignes essayées.** LATEST : oui (instance privée Linux, mode mono-processus puis --workers=2, 2 essais chacun) ; Windows et Caddy : non reproductibles ici ; MAIN, RECETTE : non testé
- **Observé.** Statique : docs/exemples/Caddyfile l.25-27 envoie le chemin /websocket vers 127.0.0.1:8072 ; dans Odoo 18 (odoo/tools/config.py l.339-344 et 526-529) l'option --workers n'existe que sous POSIX, et seul le mode multi-processus lance le serveur du port 8072. Mesuré : en mode par défaut, le seul possible sous Windows, le port HTTP principal accepte la poignée de main WebSocket sur /websocket (101) et le port dédié refuse la connexion (ConnectionRefused), deux fois. Contre-épreuve avec --workers=2 : le port dédié répond 101 et le port principal répond 500 (« Couldn't bind the websocket. Is the connection opened on the evented port »), deux fois. Le Caddyfile est donc juste pour un Linux multi-processus et faux pour le poste Windows visé par le tutoriel. Non observé : le 502 côté navigateur à travers Caddy, faute de Caddy et de Windows sur le banc. Aucune requête /webdav/ ne passe par cette règle.
- **Effet pour l'utilisateur.** Sans effet sur le lecteur réseau ; derrière le Caddy d'exemple sur un Odoo Windows, les fonctions temps réel du client web (discussion, notifications) ne se connecteraient pas — déduit de la mesure, non vu à l'écran.

#### COORD-DEMO-CRON — CONFIRMÉ — gravité retenue : majeur

- **Prétention vérifiée.** Constat du coordinateur : le générateur du jeu de démonstration (aite_ecm_demo) n'aboutit jamais quand c'est sa tâche planifiée qui le déroule ; il veut désactiver sa propre tâche, Odoo refuse, le dernier lot est annulé et rejoué sans fin.
- **Lignes essayées.** LATEST : oui (2 bases neuves laissées à la tâche planifiée, dont une observée 12 minutes puis jusqu'à 23 minutes) ; MAIN : oui (1 base neuve, mêmes durées) ; RECETTE, CLARKE : non exécuté (models/aite_ecm_document.py identique sur les 4 lignes, même empreinte)
- **Observé.** Base neuve, 25 modules dont aite_ecm_demo, serveur avec --max-cron-threads=1. LATEST dav_v4_demo : premier lot 06:46:09-06:46:49 (« phase courriers 123/150 »), second passage 06:46:50-06:47:10 : le journal écrit « Génération terminée » puis ERROR « Job 'AITE ECM : génération du jeu de données de test' (27) server action #234 failed », psycopg2.errors.LockNotAvailable dans ir_cron._try_lock, UserError « Record cannot be modified right now: This cron task is currently being executed and may not be modified », levée par cron.sudo().write({'active': False}) à models/aite_ecm_document.py l.30. La base ne bouge plus : 123 courriers sur 150, 159 documents ECM (349 une fois terminé), paramètre aite_ecm_demo.seeded absent, tâche active. En 12 minutes : 8 démarrages, 1 lot utile, 7 fois « Génération terminée » suivies de 7 échecs ; 13 échecs en 23 minutes, soit un rejeu du dernier lot (environ 20 s de travail annulé) toutes les 2 minutes. MAIN dav_v4_demom : même scénario, bloqué à 120 courriers et 155 documents, 13 échecs en 23 minutes. Troisième base LATEST (dav_v4_demo3) : bloquée à 122 sur 150. Le chiffre du blocage dépend de la vitesse du premier lot (109 sur la base partagée). Odoo ne désactive la tâche d'office qu'après 5 échecs et 7 jours. Le README annonce au contraire que la tâche « se désactive » et qu'un profil léger « est complet en 5 à 10 minutes ». Autres voies : le script du README et de DEPLOIEMENT §3 (odoo-bin shell < scripts/seed_demo.py) aboutit — 150 courriers, 349 documents, « Terminé. », code 0, en 20 s sur base bloquée (LATEST), 21 s (MAIN), 61 s depuis zéro (LATEST) ; le bouton « Tout générer maintenant » aboutit en 18 s et désactive la tâche (1 base).
- **Effet pour l'utilisateur.** Celui qui installe le jeu de démonstration et laisse faire la tâche de fond garde un jeu incomplet (environ 120 courriers sur 150, 159 documents sur 349) et un journal serveur qui reçoit une erreur toutes les deux minutes ; cela ne touche que les bases de démonstration ou de test, pas la production ni WebDAV.

#### Constats nouveaux du lot « installation »

- **(mineur ; LATEST : oui (2 bases) ; MAIN : oui (1 base) ; RECETTE et CLARKE : même fichier, non exécuté) Après génération complète par le script du README, la tâche planifiée du générateur reste active et échoue toutes les deux minutes, sans fin**
  - Observé : Le script seed_demo.py termine le jeu mais ne désactive pas la tâche. Au passage suivant, _aite_demo_seed_batch constate que tout est fait et tente cron.sudo().write({'active': False}) (models/aite_ecm_document.py l.23) depuis la tâche elle-même : même refus d'Odoo (« Record cannot be modified right now: This cron task is currently being executed »). LATEST dav_v4_demo : script fini à 06:59:23, échecs à 06:59:37, 07:01:37, 07:03:37, 07:05:36, 07:07:36, 07:09:37. LATEST dav_v4_demo2 (script joué avant tout démarrage du service) : échecs à 07:07:47 et 07:09:47, tâche toujours active. MAIN dav_v4_demom : script fini à 07:05:36, échecs à 07:06:36, 07:08:36, 07:10:37. Seule voie propre mesurée : le bouton « Tout générer maintenant » de l'assistant, après lequel la tâche est inactive et aucun échec n'apparaît en 4 minutes (1 base, 1 essai). Cet assistant est rangé sous ECM › Configuration, application que le compte admin sans rôle ne voit pas.
  - Reproduction : Base neuve, 25 modules dont aite_ecm_demo ; odoo-bin shell -d BASE < addons/aite_ecm_demo/scripts/seed_demo.py ; démarrer le service avec les tâches planifiées ; lire le journal : « Job 'AITE ECM : génération du jeu de données de test' … server action … failed » toutes les 2 minutes ; SQL : la tâche aite_ecm_demo.ir_cron_seed reste active et son failure_count monte.

- **(mineur ; MAIN : oui ; LATEST : non (67 réussis, 0 échoué ; HEAD corrigé) ; RECETTE, CLARKE : non testé) Sur MAIN, le harnais test_webdav.py livré échoue d'emblée contre les serveurs de MAIN (code de sortie 1)**
  - Observé : Harnais de MAIN contre une instance privée MAIN. Base neuve (24 modules, admin doté d'un rôle), 3 exécutions : « 40 réussis, 2 échoués, 3 ignorés », code 1. Copie de la base de démonstration (demo.admin), 2 exécutions : « 61 réussis, 3 échoués, 2 ignorés », code 1. Deux causes, revérifiées à la main avec curl, 2 essais chacune. (a) HEAD répond 200 avec « Content-Length: 0 » alors que GET rend 69 octets sur la racine ECM et 914 octets sur un fichier existant de la racine courrier : défaut du serveur de MAIN, corrigé sur LATEST où HEAD annonce « Content-Length: 69 ». (b) Contrôle « l'ancien nom ne répond plus -> 404 » : après MOVE (201), l'ancien chemin répond encore 200, parce que l'ECM retrouve le document par la référence en tête du nom. C'est identique sur LATEST, dont le harnais a remplacé ce contrôle par « l'ancien nom a disparu du listage » : ici c'est l'attente du harnais de MAIN qui est fausse, pas le serveur. Effet du HEAD à taille nulle sur l'Explorateur ou Office : non mesuré.
  - Reproduction : Instance MAIN avec les deux modules WebDAV et un compte doté d'un rôle : python docs/recette/test_webdav.py --url http://HOTE:PORT --login LOGIN --password MDP --no-color, lire la ligne « Résultat : ». À la main : déposer un PDF par PUT sous /webdav/aite_ecm/Sans%20classement/, relever par PROPFIND le nom listé (« DOC-AAAA-NNNNN - nom.pdf »), puis curl -I sur ce nom (Content-Length: 0) et curl sur ce nom (69 octets).

- **(mineur ; RECETTE : oui (aite_courrier_webdav 18.0.1.0.0) ; MAIN et LATEST : non (403 avec message explicite)) Sur RECETTE, un compte interne sans rôle AITE reçoit 500 (et non 403) en listant la racine courrier**
  - Observé : Base neuve RECETTE installée par -i aite_ecm, compte admin/admin sans rôle : PROPFIND Depth 0 sur /webdav/aite_courrier/ -> 207 ; PROPFIND Depth 1 -> 500, deux fois de suite sur le même serveur. Journal : ERROR « aite_courrier_webdav.controllers.webdav: WebDAV : erreur inattendue sur PROPFIND », puis odoo.exceptions.AccessError « You are not allowed to access 'Courrier' (aite.courrier) records » levée dans models/aite_courrier_webdav.py l.100 (_accessible_courriers) et non convertie en 403 par le contrôleur. Une seule base, un seul processus serveur.
  - Reproduction : Base neuve RECETTE installée par -i aite_ecm, service démarré : curl -s -o /dev/null -w '%{http_code}' -u admin:admin -X PROPFIND -H 'Depth: 1' http://HOTE:PORT/webdav/aite_courrier/ rend 500 (403 sur MAIN et LATEST).

- **(info ; LATEST : oui (2 bases neuves) ; autres lignes : non testé) Le harnais laisse un document archivé par exécution dans l'ECM, alors que le tutoriel écrit qu'il « nettoie derrière lui »**
  - Observé : Après les exécutions complètes de test_webdav.py sur bases neuves : dav_v4_tuto (2 exécutions complètes) -> 0 document ECM actif, 2 documents archivés nommés « recette-webdav-renomme », 4 pièces jointes ; dav_v4_guide (1 exécution complète) -> 1 document archivé, 2 pièces jointes ; base témoin sans harnais -> 0. Rien n'apparaît au lecteur réseau ni dans les listes par défaut : la suppression par WebDAV archive au lieu de détruire, comportement que GUIDE_TEST_WEBDAV §5 décrit pour les dossiers mais pas pour les documents.
  - Reproduction : Après une exécution du harnais sur une base neuve : select name, active from aite_ecm_document; une ligne « recette-webdav-renomme » inactive par exécution complète.

**Non fait dans ce lot**

- D-02 : la contre-épreuve « commande du guide avec sign_oca présent » n'a pas été faite. Le module OCA n'existe pas sur le banc et je n'ai pas téléchargé ni exécuté de code tiers. Le total « 349 tests avec la signature » reste donc invérifié.
- D15 : ni Windows ni Caddy sur le banc. Le port fermé est mesuré sur Linux en mode mono-processus ; l'erreur côté navigateur à travers Caddy est déduite, pas observée.
- D-17 et parcours « à la lettre » : seules les réponses HTTP sont mesurées. Le comportement du client Windows (net use, Explorateur, Office) face au 207 puis 403 n'a pas été observé, ni les étapes HTTPS, certificat et registre Windows du tutoriel (§3 à §5).
- Tâche planifiée du générateur : non exécutée sur RECETTE ni sur CLARKE (fichier identique, même empreinte). Le bouton « Tout générer maintenant » n'a été joué qu'une fois, sur une seule base LATEST.
- CLARKE : aucune instance lancée. DOC-03, D-06, D-07 et D-17 n'y sont pas testés ; pour D-10, seule la version CLARKE du script a été jouée, contre une instance LATEST ; pour D-05, le total 322 vient du journal du coordinateur.
- D-05 : une seule campagne à moi par ligne (LATEST 333, MAIN 303) ; la seconde exécution concordante est celle du coordinateur, relue avec mon script de comptage.
- D05 : la variante « --root ecm --strict --collection … = 36 réussis » annoncée par le lecteur n'a pas été jouée.
- D-07 : la journalisation des refus (docs/recette/verif_audit_refus.py) n'a pas été jouée sur la base mise à niveau à moitié, faute de courrier en cours sur cette base ; RECETTE non testé.
- Constat « 7 modules annoncés, 8 installés » pour -i aite_courrier_webdav,aite_ecm_webdav (pont aite_courrier_ecm installé d'office) : vu sur une seule base, non rejoué, donc non porté en constat.
- Constat RECETTE « 500 au lieu de 403 » : deux sondes sur un seul serveur et une seule base, pas de seconde base ; la racine ECM de RECETTE n'a pas été mesurée (aite_ecm_webdav non installé sur cette base).
- Incident de banc : la limite de 100 connexions PostgreSQL a été atteinte à 06:53-06:54 et 07:07-07:09, mes instances privées y contribuant. Je n'ai pas cherché quels essais des autres agents ont pu en souffrir ; les journaux des trois serveurs partagés n'en portent aucune trace.
- Nettoyage : mes 20 bases dav_v4_* et t_v4_* (829 Mo) et le répertoire /home/user/odoo-data/v4upg sont laissés en place comme preuve ; toutes mes instances sont arrêtées.


## 3. Campagnes d'essais réels

Nature des fiches : *défaut*, *restriction voulue*, *non-conformité sans impact connu*, *limite du banc*.

### 3.1 Campagnes du dépôt rejouées (test_webdav.py, campagne_webdav.sh)

Périmètre exécuté. Les deux campagnes ont été rejouées, scripts non modifiés, sur trois instances privées clonées de dav_main, dav_latest et dav_recette (ports 8300, 8302, 8304 : les scripts créent des objets sans préfixe et font plus de 2 authentifications erronées), deux passages chacune, puis confirmées sur les serveurs partagés 8171, 8172, 8173 avec des copies préfixées « L1- » (racine ECM, 1 seul essai erroné par serveur). Mêmes codes HTTP sur clone et sur serveur partagé pour chaque contrôle. CLARKE : pas de serveur et aucun des deux scripts dans son arbre ; aite_ecm_webdav y est identique à MAIN, aite_courrier_webdav identique hors tests. Rien n'y a été exécuté.
test_webdav.py (version LATEST, 68 contrôles) : MAIN 65 PASS / 2 FAIL / 1 SKIP (strict 66/2/0), code 1 ; LATEST 67/0/1 (strict 68/0/0), code 0 ; RECETTE 43/1/2 sur la base clonée (aucun courrier : cycle de vie courrier ignoré), puis 65/2/1 (strict 66/2/0) après création d'un courrier L1, code 1. Version MAIN du script contre MAIN : 61/3/2 (strict 63/3/0), code 1.
campagne_webdav.sh (32 contrôles, ECM) : MAIN 20/32 aux deux passages, code 1 ; LATEST 31/32 puis 30/32, code 1 ; RECETTE 32/32 aux deux passages, code 0.
Écarts, cause par cause. (i) Défauts de MAIN : HEAD annonce Content-Length 0 sur les deux racines (les 2 FAIL de test_webdav) ; côté ECM un fichier déposé sous « Dossier/nom.docx » n'existe que sous « DOC-… - nom.docx » : GET, HEAD, LOCK, MOVE, DELETE au chemin du client répondent 404 et chaque nouveau PUT crée un doublon (11 des 12 échecs de la campagne ; test_webdav ne le voit pas car il relit le nom publié). (ii) Attentes rendues caduques par un changement voulu : SC-11.20 au 2e passage sur LATEST (MKCOL d'un dossier existant → 405, commit 648a3f3) ; « l'ancien nom ne répond plus → 404 » de la version MAIN du script côté ECM (remplacée dans LATEST par « a disparu du listage »). (iii) Défaut de script : le PUT « .exe » de test_webdav part sans Content-Type ; RECETTE répond 415 (2 FAIL) alors qu'avec un Content-Type binaire elle répond bien 409.
Points tranchés, ECM. GET au chemin du PUT : MAIN 404, LATEST 200, RECETTE 200. MOVE puis GET/DELETE au nouveau chemin : MAIN 404, LATEST et RECETTE 201/200/204. PUT sur un existant : MAIN 201 et doublon, LATEST et RECETTE 204 sans doublon. HEAD : MAIN 0 au lieu de 29, LATEST et RECETTE exact. PUT en x-www-form-urlencoded : MAIN et LATEST 201/204 avec un fichier VIDE (y compris par-dessus un document existant), RECETTE 415. Verrou : 423 pour le collègue sur LATEST et RECETTE ; sur MAIN seulement au nom publié.
Points tranchés, courrier (instances privées, 2 passages) : GET au même chemin, MOVE, versions corrects sur les trois lignes ; HEAD faux sur MAIN ; PUT formulaire enregistré vide sur MAIN et LATEST, 415 sur RECETTE ; verrou consultatif partout (PUT du collègue → 204, contenu remplacé ; limite documentée).
Défauts trouvés hors des scripts, rejoués 2 à 3 fois : LATEST et RECETTE fusionnent « rapport.docx » et « rapport.pdf » en un seul document (le PDF devient la v2 du Word). MAIN et RECETTE gardent un document actif sans version après un format refusé, créent un dossier homonyme à chaque MKCOL d'un nom existant (rclone en crée un par dépôt), ne savent ni renommer ni supprimer un dossier, et répondent 404 au LOCK d'un nom libre (davfs2 n'y crée aucun fichier). Sur LATEST, le cache d'authentification fait que test_webdav.py se bloque lui-même (12 réussis, 2 échoués, code 1) après 6 passages suivis de 5 minutes d'attente.
Bilan par ligne : sur 8 défauts produit relevés côté ECM, MAIN en porte 7, RECETTE 5, LATEST 2 (plus le blocage d'authentification). Aucune ligne ne cumule tous les correctifs : le 415 de RECETTE (cd2cfc8) manque à LATEST, et les correctifs de LATEST (6f6e4a6, 157bdf0, 648a3f3) manquent à RECETTE.
Clients réellement essayés : curl, rclone 1.60.1, cadaver 0.24, davfs2 1.7.0, python-requests, httpx/webdav4, urllib. Aucun client Windows ni Office : les effets cités pour Word et l'Explorateur viennent des commentaires du code et ne sont pas vérifiés.
État laissé : mes 4 instances privées sont arrêtées (pids 2880, 3115, 3199, 5447 ; bases dav_l1_* laissées en place). Sur les serveurs partagés, tous mes objets « L1- » sont à la corbeille ou archivés (0 actif, 0 réservation), aucune donnée de démonstration modifiée, 1 authentification erronée volontaire par serveur. Aucun fichier des dépôts modifié.

Contrôles : 189 OK, 45 KO, 12 PARTIEL, 4 NON TESTABLE (total 250).

#### campagnes L1-D01 — bloquant — défaut

**MAIN, ECM : un fichier déposé n'est pas retrouvable sous le nom choisi par le client (404) et chaque réenregistrement crée un doublon**

- **Lignes touchées.** MAIN (CLARKE : même code, non exécuté). Corrigé sur LATEST (157bdf0) et sur RECETTE (cd2cfc8)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après un PUT de « Dossier/nom.docx » (201), GET, HEAD, LOCK, MOVE et DELETE au même chemin répondent 404 : le fichier n'existe que sous « DOC-AAAA-NNNNN - nom.docx ». Un second PUT au même chemin renvoie 201 et crée un 2e document (4 doublons actifs par passage de campagne_webdav.sh, 8 après deux passages), et un collègue contourne ainsi la réservation (201 au lieu de 423). Client réel essayé : rclone 1.60.1 termine chaque dépôt par « Failed to copyto: object not found », code 4, alors que le fichier est enregistré. Seul un client qui relit le listage et réutilise le nom publié fonctionne ; c'est ce que fait test_webdav.py, qui passe donc 65/68 sans voir le défaut, alors que 11 des 12 échecs de campagne_webdav.sh en découlent.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:115-123 — _document_by_filename ne connaît que le nom publié exact, puis la référence en tête du nom (ref = filename.split(' - ', 1)[0]). Le nom « nom.docx » envoyé par le client ne correspond à aucun des deux. LATEST ajoute un repli par titre (même fichier, l.163-168) ; RECETTE un repli par titre puis par nom de fichier de la dernière version (l.129-137).
- **Reproduction.**

```
P=8171; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm
printf 'contenu v1 de vingt-neuf octet' > v1.docx
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u $A -T v1.docx $E/L1-repro/L1-doc.docx   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u $A $E/L1-repro/L1-doc.docx   # MAIN 404 ; LATEST et RECETTE 200
curl -s -o /dev/null -w '%{http_code}\n' -u $A -T v1.docx $E/L1-repro/L1-doc.docx   # MAIN 201 (2e document) ; LATEST et RECETTE 204
curl -s -X PROPFIND -H 'Depth: 1' -u $A $E/L1-repro/ | grep -o '<D:displayname>DOC-[^<]*'   # MAIN : deux lignes « DOC-… - L1-doc.docx »
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-rclone-repro   # 201
rclone copyto v1.docx ":webdav,url='$E',vendor=other,user=demo.admin,pass=$(rclone obscure <mot de passe>):L1-rclone-repro/L1-a.docx" --retries 1; echo $?   # MAIN : Failed to copy: object not found, code 4
Toutes ces commandes : bash /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/repro.sh 8171 dav_main
```

#### campagnes L1-D02 — majeur — défaut

**MAIN, deux racines : HEAD annonce Content-Length: 0**

- **Lignes touchées.** MAIN (CLARKE : même code, non exécuté). Corrigé sur LATEST (7d6cae4) et sur RECETTE (cd2cfc8)
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** HEAD renvoie 200 avec Content-Length: 0 pour un fichier de 29 à 33 octets, alors que PROPFIND getcontentlength est exact. Non-conformité HTTP : HEAD doit porter les mêmes en-têtes que GET. Client visé d'après le commentaire du correctif de LATEST (controllers/webdav.py:226-229) : Word, qui interroge la taille avant de charger et ouvrirait une fenêtre sans document. Cet effet n'est PAS vérifié ici (aucun client Office sur le banc), et la gravité « majeur » repose sur lui. Aucun effet constaté avec curl, rclone, cadaver ni davfs2. C'est la cause des 2 FAIL de test_webdav.py sur MAIN.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:211-214 et /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:212-215 — _handle_head appelle _handle_get puis set_data(b'') sur la réponse ; werkzeug recalcule alors Content-Length à 0.
- **Reproduction.**

```
(après les commandes de L1-D01)
P=8171; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm
NOM=$(curl -s -X PROPFIND -H 'Depth: 1' -u $A $E/L1-repro/ | grep -o '<D:displayname>DOC-[^<]*' | head -1 | sed 's/<D:displayname>//')
curl -s -I -u $A "$E/L1-repro/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$NOM")" | grep -i '^content-length'   # MAIN : Content-Length: 0 (réel 30) ; LATEST et RECETTE : 30
Côté courrier, sur une instance privée : bash /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/sonde_courrier.sh http://localhost:<port> main c1   # ligne C1 : Content-Length « 0 » (réel 33)
```

#### campagnes L1-D03 — majeur — défaut

**MAIN et LATEST, deux racines : un PUT envoyé avec un Content-Type de formulaire est accepté (201/204) et enregistré VIDE**

- **Lignes touchées.** MAIN et LATEST (CLARKE : même code que MAIN, non exécuté). RECETTE refuse en 415 (commit cd2cfc8, absent de MAIN et de LATEST)
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Le client reçoit un succès et le fichier fait 0 octet. Sur un document existant, la version courante servie devient vide (ECM : nouvelle version de 0 o, GET 0 o au lieu de 40 ; courrier : GET 0 o au lieu de 45) ; les versions antérieures restent dans l'historique. Clients concernés, mesurés par mandataire : curl --data-binary ou -d sans -H et Python urllib par défaut (application/x-www-form-urlencoded), ainsi que tout envoi multipart/form-data. Clients NON concernés : curl -T, python-requests, httpx/webdav4, cadaver 0.24, davfs2 1.7.0 (aucun Content-Type) et rclone 1.60.1 (type MIME réel), tous à 40 o intacts. Explorateur Windows et Office non essayés. C'est le contrôle SC-11.13 de la campagne, en échec sur MAIN et LATEST, et c'est ainsi que test_webdav.py envoie son « .exe ».
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:240-241 et /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:242-243 (MAIN : l.216-217 et l.232-233) — _handle_put lit request.httprequest.get_data(). Pour un type formulaire, le répartiteur d'Odoo a déjà consommé le flux (/home/user/odoo18/odoo/http.py:2356 appelle get_http_params, l.1914-1926, qui lit httprequest.form et httprequest.files) ; get_data() renvoie donc b'' et put_file enregistre ce contenu vide (côté courrier : models/aite_courrier_webdav.py:234, content or b''). RECETTE : _request_body (/home/user/AITE-COURRIER/addons/aite_ecm_webdav/controllers/webdav.py:96-115) lève 415 quand le corps est vide alors que Content-Length est positif.
- **Reproduction.**

```
P=8172; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm   # ou P=8171
printf 'contenu v1 de vingt-neuf octet' > v1.docx
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro   # 201
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -u $A --data-binary @v1.docx $E/L1-repro/L1-form.docx   # MAIN et LATEST 201 ; RECETTE 415
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_latest -Atc "select d.name||' '||v.version||'='||v.file_size||' o' from aite_ecm_document d join aite_ecm_document_version v on v.document_id=d.id where d.name='L1-form' and d.active order by v.id"   # L1-form v1=0 o
Côté courrier, sur une instance privée : bash /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/sonde_courrier.sh http://localhost:<port> latest c1   # ligne C2
```

#### campagnes L1-D04 — majeur — défaut

**LATEST et RECETTE, ECM : deux fichiers de même radical et d'extensions différentes sont fusionnés en un seul document**

- **Lignes touchées.** LATEST et RECETTE. MAIN non concerné (2 documents), mais aucun n'y est lisible au nom du client (L1-D01)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Déposer « rapport.docx » puis « rapport.pdf » dans le même dossier : le 2e PUT répond 204 au lieu de 201 et le PDF devient la version 2 du document Word. Le listage ne montre plus qu'un fichier (« DOC-… - rapport.pdf ») et GET rapport.docx renvoie 200 avec Content-Type application/pdf et le contenu du PDF. Le défaut est côté serveur, donc indépendant du client (rejoué avec curl -T) : export PDF rangé à côté du Word, copie d'un dossier contenant a.docx et a.pdf. Le Word reste récupérable comme v1 dans l'historique. Aucune des deux campagnes ne couvre ce cas.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:163-168 — repli « le titre seul » : title = filename.rsplit('.', 1)[0], puis docs.filtered(lambda d: d.name == title), sans comparer l'extension (introduit par 157bdf0). /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:129-133 — même repli (sanitize(d.name)[:80] == stem), introduit par cd2cfc8.
- **Reproduction.**

```
P=8172; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm   # ou P=8173
printf 'contenu v1 de vingt-neuf octet' > v1.docx; printf '%%PDF-1.4 contenu pdf' > r.pdf
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u $A -T v1.docx $E/L1-repro/L1-rapport.docx   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u $A -T r.pdf $E/L1-repro/L1-rapport.pdf   # LATEST et RECETTE 204 (attendu 201) ; MAIN 201
curl -s -D - -o /dev/null -u $A $E/L1-repro/L1-rapport.docx | grep -i '^content-type'   # LATEST et RECETTE : application/pdf
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_latest -Atc "select d.reference||' ['||(select string_agg(v.version||'='||v.file_size||' o', ' ' order by v.id) from aite_ecm_document_version v where v.document_id=d.id)||']' from aite_ecm_document d where d.name='L1-rapport' and d.active"   # un seul document : [v1=30 o v2=20 o]
```

#### campagnes L1-D05 — mineur — défaut

**MAIN et RECETTE, ECM : un dépôt refusé pour format interdit (409) laisse un document actif sans version**

- **Lignes touchées.** MAIN et RECETTE (CLARKE : même code que MAIN, non exécuté). Corrigé sur LATEST (6f6e4a6)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Chaque refus crée dans la GED un document vide : titre et référence DOC-… consommée, 0 version. Il est absent du listage WebDAV mais lisible dans l'application (lecture XML-RPC en demo.admin après mes passages sur les instances privées : 6 sur MAIN, 2 sur RECETTE, 0 sur LATEST). test_webdav.py affiche pourtant PASS sur « le format refusé n'a rien laissé » parce qu'il ne regarde que le listage. Sur RECETTE le résidu n'apparaît que si le corps est lisible (Content-Type binaire) ; avec l'envoi du script elle répond 415 avant toute création.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:239-240 et /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:255-256 — put_file crée le document (create(vals)) puis appelle add_version, sans savepoint. L'erreur de validation est convertie en réponse 409 par le contrôleur : la requête se termine normalement et la transaction est validée avec le document déjà créé. LATEST encadre les deux opérations par un savepoint (mention « Corrigé en 18.0.2.0.2 » dans /home/user/wt/latest/docs/recette/GUIDE_TEST_WEBDAV.md, l.136-139).
- **Reproduction.**

```
P=8171; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm   # ou P=8173 avec dav_recette
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro   # 201
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -u $A -H 'Content-Type: application/octet-stream' --data-binary MZ $E/L1-repro/L1-interdit.exe   # 409
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_main -Atc "select d.reference||'|'||d.active||'|'||(select count(*) from aite_ecm_document_version v where v.document_id=d.id) from aite_ecm_document d where d.name='L1-interdit' and d.active"   # MAIN et RECETTE : une ligne DOC-…|true|0 ; LATEST : aucune
```

#### campagnes L1-D06 — majeur — défaut

**MAIN et RECETTE, ECM : MKCOL sur un nom déjà pris répond 201 et crée un dossier homonyme**

- **Lignes touchées.** MAIN et RECETTE (CLARKE : même code que MAIN, non exécuté). Corrigé sur LATEST (648a3f3 : 405)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Deux dossiers actifs de même nom sous le même parent, puis trois, et ainsi de suite. Client réel : rclone 1.60.1 envoie MKCOL sur le dossier parent avant chaque dépôt et compte sur un 405 quand il existe. Sur MAIN et RECETTE chaque dépôt crée donc un dossier homonyme (3 dossiers après MKCOL + 2 dépôts), les fichiers se répartissent entre eux de façon variable d'un essai à l'autre, et le listage du chemin n'en montre qu'une partie (RECETTE, instance privée : seul L1-b.docx listé alors que rclone a rendu code 0 deux fois). C'est aussi ce qui rend trompeur le « 32/32 deux fois » de campagne_webdav.sh sur RECETTE : le 2e passage réussit SC-11.20 en créant un 2e « UAT-campagne ».
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:299-310 et /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:315-326 — mkcol crée le dossier sans chercher un frère de même nom. LATEST (même fichier, l.400-415) lève WebdavNotAllowed, d'où 405. L'ordre dans lequel un chemin choisit parmi des dossiers homonymes n'a pas été recherché.
- **Reproduction.**

```
P=8173; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm   # ou P=8171 avec dav_main
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro   # 201
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro/L1-double   # 201
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro/L1-double   # MAIN et RECETTE 201 ; LATEST 405
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_recette -Atc "select count(*) from aite_ecm_folder where active and name->>'en_US'='L1-double'"   # 2 ; LATEST 1
printf 'contenu v1 de vingt-neuf octet' > v1.docx; curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-rclone-repro   # 201
for n in a b; do rclone copyto v1.docx ":webdav,url='$E',vendor=other,user=demo.admin,pass=$(rclone obscure <mot de passe>):L1-rclone-repro/L1-$n.docx" --retries 1; done
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_recette -Atc "select count(*) from aite_ecm_folder where active and name->>'en_US'='L1-rclone-repro'"   # 3 ; LATEST 1
```

#### campagnes L1-D07 — mineur — défaut

**MAIN et RECETTE, ECM : impossible de renommer, déplacer ou supprimer un dossier par WebDAV (404)**

- **Lignes touchées.** MAIN et RECETTE (CLARKE : même code que MAIN, non exécuté). Présent seulement sur LATEST (648a3f3)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** MOVE et DELETE sur une collection répondent 404 : un dossier créé par WebDAV ne peut plus être renommé ni retiré que depuis l'application. Avec test_webdav.py --strict sur un vrai dossier, cela donne 2 FAIL et le dossier « recette-webdav-dossier » reste actif. D'après le titre du commit 648a3f3, le cas visé est l'Explorateur Windows (création d'un dossier puis renommage) ; non essayé ici.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:267-275 et /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:283-291 — delete et move ne passent que par _resolve_file (un document) ; aucune branche pour un dossier. LATEST ajoute _folder_target (l.114), _move_folder (l.420-462) et _delete_folder (l.464-484, archivage).
- **Reproduction.**

```
(après les commandes de L1-D06)
P=8173; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm   # ou P=8171
curl -s -o /dev/null -w '%{http_code}\n' -X MOVE -u $A -H "Destination: $E/L1-repro/L1-renomme" $E/L1-repro/L1-double   # MAIN et RECETTE 404 ; LATEST 201
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro/L1-vide   # 201
curl -s -o /dev/null -w '%{http_code}\n' -X DELETE -u $A $E/L1-repro/L1-vide   # MAIN et RECETTE 404 ; LATEST 204
Ou, sur une instance privée : python3 /home/user/wt/latest/docs/recette/test_webdav.py --url http://localhost:<port> --login demo.admin --password <mot de passe> --root ecm --strict --collection <dossier existant>
```

#### campagnes L1-D08 — majeur — défaut

**MAIN et RECETTE, ECM : LOCK sur un nom encore libre répond 404 — davfs2 ne peut créer aucun fichier**

- **Lignes touchées.** MAIN et RECETTE (CLARKE : même code que MAIN, non exécuté). Corrigé sur LATEST (157bdf0 : 201)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Les clients qui verrouillent le nom avant de créer le fichier échouent. Mesuré avec davfs2 1.7.0 (montage Linux) : cp dans le montage rend « cannot create regular file …: No such file or directory » ; le serveur ne reçoit qu'un LOCK (404), aucun PUT, et aucun document n'est créé (2 essais par ligne). Sur LATEST le même geste donne LOCK 201, UNLOCK 204, PUT 201 et un document de 40 o. D'après le commentaire de LATEST (models/aite_ecm_webdav.py:313-320), l'Explorateur Windows crée ses fichiers de la même façon ; non vérifié ici. Aucune des deux campagnes ne couvre ce cas (elles ne verrouillent qu'un fichier existant) : RECETTE passe 32/32 avec ce défaut.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:247-249 et /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:263-265 — lock appelle _resolve_file(path), qui lève WebdavNotFound pour un nom libre. LATEST intercepte ce cas (l.322-325 : except WebdavNotFound → _lock_free_name, d'où 201).
- **Reproduction.**

```
P=8173; A=demo.admin:<mot de passe>; E=http://localhost:$P/webdav/aite_ecm   # ou P=8171
curl -s -o /dev/null -w '%{http_code}\n' -X MKCOL -u $A $E/L1-repro   # 201
curl -s -o /dev/null -w '%{http_code}\n' -X LOCK -u $A -H 'Timeout: Second-600' $E/L1-repro/L1-libre.docx   # MAIN et RECETTE 404 ; LATEST 201
Avec davfs2, sur une instance privée : mkdir -p mnt; printf 'demo.admin\n<mot de passe>\n' | mount.davfs $E/L1-repro/ $PWD/mnt -o rw; cp v1.docx mnt/L1-x.docx; umount $PWD/mnt   # MAIN et RECETTE : cp: cannot create regular file
```

#### campagnes L1-D09 — mineur — défaut

**LATEST : le cache d'authentification WebDAV empêche la remise à zéro du compteur d'échecs d'Odoo — test_webdav.py finit par se bloquer lui-même**

- **Lignes touchées.** LATEST uniquement. MAIN : témoin non affecté. RECETTE : pas de cache dans le code, non essayé
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Mesuré deux fois sur une instance privée : 6 passages enchaînés de test_webdav.py (2 essais « identifiants erronés » chacun) restent à 67/0/1, code 0. Au passage suivant, plus de 5 minutes après (cache expiré), demo.admin reçoit 401 et le script tombe à 12 réussis, 2 échoués, 2 ignorés, code 1. Il y retombe à chaque relance, même 75 s plus tard, parce qu'il recommence toujours par un essai erroné qui réarme le blocage de 60 s ; seule une requête valide isolée débloque. Sur MAIN, 7 passages enchaînés ne donnent aucun 401. Conséquence pour de vrais utilisateurs, déduite du code et NON mesurée : derrière une même adresse IP (NAT, mandataire), les réussites servies par le cache ne remettent plus le compteur à zéro ; après 10 échecs cumulés depuis la dernière vraie connexion, tout nouvel essai erroné bloque 60 s les utilisateurs dont l'entrée de cache a expiré.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129 — un succès trouvé en cache (_recall ; TTL = 300 s, l.33) court-circuite request.session.authenticate (l.108). /home/user/odoo18/odoo/addons/base/models/res_users.py:1354-1420 — _assert_can_auth ne remet le compteur par adresse IP à zéro (l.1420) que lors d'une vraie connexion réussie et l'incrémente à chaque échec (l.1417). Seuil base.login_cooldown_after = 10 et durée 60 s dans les bases du banc. Cache introduit par le commit 0dfde56.
- **Reproduction.**

```
À faire sur une instance PRIVÉE (rafale d'échecs d'authentification) :
bash /tmp/claude-0/s/497757247712/scratchpad/env/clone.sh latest <base> <port>
for i in 1 2 3 4 5 6; do python3 /home/user/wt/latest/docs/recette/test_webdav.py --url http://localhost:<port> --login demo.admin --password <mot de passe> --timeout 60 --no-color | grep '^Résultat'; done   # 6 fois 67 réussis, 0 échoués
sleep 320
python3 /home/user/wt/latest/docs/recette/test_webdav.py --url http://localhost:<port> --login demo.admin --password <mot de passe> --timeout 60 --no-color; echo $?   # 12 réussis, 2 échoués, 2 ignorés ; code 1
Script complet de l'essai : /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/cooldown.sh
```

#### campagnes L1-D10 — mineur — défaut

**Script test_webdav.py : le PUT « .exe » part sans Content-Type (2 FAIL à tort sur RECETTE) et quatre contrôles sont aveugles**

- **Lignes touchées.** Script de la ligne LATEST (dernier commit 648a3f3), quel que soit le serveur visé ; la version MAIN du script a le même envoi sans Content-Type
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** (1) Le PUT du format interdit est le seul envoyé sans Content-Type ; urllib y met application/x-www-form-urlencoded. RECETTE répond 415, d'où 1 FAIL par racine qui n'est pas un défaut de RECETTE : avec Content-Type: application/octet-stream elle répond 409. Sur MAIN et LATEST le 409 est obtenu sur un corps arrivé vide. (2) « le format refusé n'a rien laissé » ne regarde que le listage : PASS sur MAIN alors qu'un document sans version reste en base (L1-D05). (3) Le script ne relit jamais au chemin du PUT (resolve_name relit le listage) : MAIN passe 65/68 malgré L1-D01. (4) LOCK n'est essayé que sur un fichier existant : L1-D08 est invisible. (5) En --strict sur un vrai dossier, si MOVE ou DELETE du dossier échouent, « recette-webdav-dossier » reste actif.
- **Cause.** /home/user/wt/latest/docs/recette/test_webdav.py:453 — dav.call('PUT', '%s/%s.exe' …) sans en-tête Content-Type, alors que les autres PUT en portent un (l.363, l.398) ; l.458 — contrôle de résidu fondé sur le listage de la collection ; l.338 — resolve_name. Version MAIN : /home/user/wt/main/docs/recette/test_webdav.py:435.
- **Reproduction.**

```
Sur une instance privée RECETTE : python3 /home/user/wt/latest/docs/recette/test_webdav.py --url http://localhost:<port> --login demo.admin --password <mot de passe> --root ecm   # FAIL « PUT d'une extension interdite → 409 » : statut 415
Puis, même serveur : curl -s -o /dev/null -w '%{http_code}\n' -X PUT -u demo.admin:<mot de passe> -H 'Content-Type: application/octet-stream' --data-binary MZ http://localhost:<port>/webdav/aite_ecm/<dossier>/L1-interdit.exe   # 409
```

#### campagnes L1-D11 — mineur — défaut

**Script campagne_webdav.sh : non rejouable à l'identique — SC-11.20 échoue au 2e passage sur LATEST et réussit sur RECETTE en créant un doublon**

- **Lignes touchées.** Script de la ligne RECETTE, joué sur MAIN, LATEST et RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Le script crée « Juridique et contrats/UAT-campagne » par MKCOL et ne le retire jamais. Au 2e passage LATEST répond 405 (dossier existant : comportement voulu, commit 648a3f3), d'où 30/32 au lieu de 31/32. RECETTE répond 201 et crée un 2e dossier homonyme : le « 32/32 deux fois » n'est idempotent qu'en apparence. MAIN fait de même et ajoute à chaque passage 4 documents en double et 1 « forme-uat » vide. L'attente « 201 » de SC-11.20 est caduque dès que le dossier existe. Le script fait aussi 1 authentification erronée par passage (SC-11.4) et écrit dans deux dossiers de démonstration.
- **Cause.** /home/user/AITE-COURRIER/docs/uat/scripts/campagne_webdav.sh:79 — SC-11.20 attend toujours 201 et aucun ménage du dossier n'est prévu ; l.48 — SC-11.4 ; l.68 — SC-11.13.
- **Reproduction.**

```
Sur une instance privée de chaque ligne, deux fois de suite : BASE_URL=http://localhost:<port> bash /home/user/AITE-COURRIER/docs/uat/scripts/campagne_webdav.sh; echo $?   # LATEST : 31 réussis puis 30 ; RECETTE : 32 puis 32 ; MAIN : 20 puis 20
Puis : PGPASSWORD=odoo psql -h localhost -U odoo -d <base> -Atc "select id from aite_ecm_folder where active and name->>'en_US'='UAT-campagne'"   # RECETTE et MAIN : 2 lignes ; LATEST : 1
```

#### campagnes L1-D12 — info — non-conformité sans impact connu

**ECM, trois lignes : après MOVE, l'ancien nom publié répond encore 200**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après renommage, « DOC-… - ancien.docx » reste servi parce que la référence en tête du nom suffit à retrouver le document ; la RFC 4918 veut qu'une source déplacée n'existe plus. Le repli est voulu (commentaire du code : fichier réenregistré sous un autre nom par Office). Aucun des clients essayés (curl, rclone, cadaver, davfs2) n'en souffre ; un client qui vérifierait la disparition de la source après un renommage conclurait à un échec, mais je n'en ai identifié aucun. Conséquence sur les scripts : la version MAIN de test_webdav.py attend 404 et échoue (3e FAIL sur MAIN) ; la version LATEST a remplacé l'attente par « l'ancien nom a disparu du listage » (commit 648a3f3).
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:120-123 ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:157-162 ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:138-139 — repli par référence dans _document_by_filename. Attente du script MAIN : /home/user/wt/main/docs/recette/test_webdav.py:413.
- **Reproduction.**

```
python3 /home/user/wt/main/docs/recette/test_webdav.py --url http://localhost:<port privé MAIN> --login demo.admin --password <mot de passe> --root ecm   # FAIL « l'ancien nom ne répond plus → 404 » : statut 200
Ou : bash /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/points.sh http://localhost:<port> <ligne> <tag> <base>   # ligne P2 : « GET ancien nom publié → 200 »
```

#### campagnes L1-D13 — mineur — restriction voulue

**Courrier, trois lignes : LOCK purement consultatif — l'écriture d'un collègue n'est pas bloquée**

- **Lignes touchées.** MAIN, LATEST, RECETTE (CLARKE : même code que MAIN, non exécuté)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** LOCK répond 200 avec un jeton à chacun, titulaire puis collègue, et le PUT du collègue pendant le verrou répond 204 : c'est son contenu qui est servi ensuite. Deux personnes qui ouvrent la même pièce de courrier s'écrasent donc sans avertissement ; les versions antérieures restent dans l'historique. Limite annoncée par le code et par GUIDE_TEST_WEBDAV.md (l.134-135) : la protection prévue est le verrou applicatif is_locked (423 au PUT), que je n'ai pas essayé. Aucune des deux campagnes ne teste l'écriture d'un collègue côté courrier.
- **Cause.** /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:256-269, /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:266-279, /home/user/AITE-COURRIER/addons/aite_courrier_webdav/controllers/webdav.py:284-297 — _handle_lock émet un jeton aléatoire sans rien enregistrer (commentaire : « Verrou consultatif : on émet un jeton sans le persister ») ; _handle_unlock répond 204 sans condition.
- **Reproduction.**

```
Sur une instance privée (écrit dans un courrier existant) : bash /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/sonde_courrier.sh http://localhost:<port> <ligne> c1   # ligne C3 : « PUT du collègue demo.agent1 pendant le verrou → 204 ; contenu servi ensuite : v3 (écrasé par le collègue) »
```

#### campagnes L1-D14 — info — non-conformité sans impact connu

**ECM, trois lignes : UNLOCK acquitté 204 sans Lock-Token, et 204 aussi pour un collègue alors que la réservation reste**

- **Lignes touchées.** MAIN (au nom publié), LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** La RFC 4918 demande l'en-tête Lock-Token à l'UNLOCK et un refus pour qui ne détient pas le verrou. Ici le titulaire déverrouille sans jeton (204, réservation levée) et le collègue reçoit 204 sans que rien ne change : la réservation reste au nom du titulaire et son écriture reste refusée en 423. Le verrou repose sur l'utilisateur authentifié (réservation ECM de 48 h), pas sur le jeton. Aucun client gêné identifié ; campagne_webdav.sh s'appuie d'ailleurs sur l'UNLOCK sans jeton (SC-11.18).
- **Cause.** non recherchée en détail : services unlock à /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:351, /home/user/wt/main/…/aite_ecm_webdav.py:261, /home/user/AITE-COURRIER/…/aite_ecm_webdav.py:277 ; le jeton émis au LOCK est un identifiant aléatoire qui n'est ni conservé ni comparé.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/points.sh http://localhost:<port> <ligne> <tag> <base>   # lignes P6 : « UNLOCK par le collègue → 204 ; SQL : réservé par uid 17 » puis « UNLOCK par demo.admin (sans Lock-Token) → 204 »
```

#### campagnes L1-D15 — info — restriction voulue

**Refus voulus, identiques sur les trois lignes : COPY, MKCOL hors plan de classement, fichiers temporaires, formats**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** COPY → 403 ; MKCOL → 403 côté courrier et dans « Sans classement » ; fichiers « ~$… » et « .tmp » → 403 ; extension interdite ou nom sans extension → 409 avec un message lisible. Ce sont des refus propres, attendus par les deux campagnes (SC-11.14, SC-11.15, SC-11.24, contrôles COPY et MKCOL de test_webdav.py). L'effet du refus des fichiers « ~$ » sur Office, qui en crée un à côté du document ouvert, n'est pas vérifié ici.
- **Cause.** non recherchée (choix de conception, attendus tels quels par les deux scripts)
- **Reproduction.**

```
BASE_URL=http://localhost:<port privé> bash /home/user/AITE-COURRIER/docs/uat/scripts/campagne_webdav.sh   # SC-11.14, SC-11.15, SC-11.24 : 403
```

#### campagnes L1-D16 — info — limite du banc

**Limites du banc rencontrées : RECETTE clonée sans courrier, pas de serveur CLARKE, pas de client Windows ni Office, listage davfs2 inopérant**

- **Lignes touchées.** RECETTE (courrier), CLARKE, toutes lignes pour les clients
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** (1) La base dav_recette ne contenait aucun courrier au moment du clonage : la phase 3 côté courrier de test_webdav.py y est ignorée (43/1/2) ; il a fallu créer un courrier L1 sur l'instance privée pour la jouer. (2) CLARKE n'a ni serveur ni scripts de campagne : aucune exécution. (3) Aucun client Windows ou Office : les effets annoncés pour Word (HEAD) et l'Explorateur (LOCK d'un nom libre, renommage de dossier) ne sont pas vérifiés. (4) Le listage d'un montage davfs2 échoue dans ce bac à sable (« Invalid argument ») y compris contre un serveur WebDAV de référence (rclone serve webdav) : seule la création de fichier par davfs2 a pu être mesurée.
- **Cause.** non recherchée
- **Reproduction.**

```
mkdir -p srv mnt; cp v1.docx srv/; rclone serve webdav $PWD/srv --addr 127.0.0.1:<port privé> & printf '\n\n' | mount.davfs http://127.0.0.1:<port privé>/ $PWD/mnt -o rw; ls -la mnt   # ls: reading directory: Invalid argument
```

**Non fait dans cette campagne**

- CLARKE : aucune exécution. Pas de serveur, pas d'option clarke dans clone.sh, et ni docs/recette/test_webdav.py ni docs/uat/scripts/campagne_webdav.sh n'existent dans /home/user/wt/clarke. Seule une comparaison de code a été faite (modules WebDAV identiques à MAIN hors tests). Les 34 tests réseau ajoutés par CLARKE n'ont pas été lancés : hors de ma mission.
- Scripts NON modifiés sur les serveurs partagés 8171-8173 : non joués, parce qu'ils créent des objets sans préfixe dans des dossiers de démonstration et font plus de 2 authentifications erronées par serveur. Ils ont été joués sur des clones privés ; les serveurs partagés ont reçu des copies préfixées L1- (diffs : /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/campagne_webdav_L1.diff et /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/test_webdav_L1.diff).
- Racine courrier de test_webdav.py et sondes courrier (C1 à C4) sur les serveurs partagés : non jouées, car elles écriraient dans un courrier de démonstration ou d'un autre poste. Résultats courrier issus des seules instances privées (2 passages).
- Contrôle « PROPFIND avec identifiants erronés » de test_webdav.py et SC-11.4 au 2e passage : non rejoués sur les serveurs partagés (1 seul essai erroné volontaire par serveur).
- Version MAIN de test_webdav.py contre LATEST et RECETTE : non jouée (seule la combinaison demandée, script MAIN contre MAIN, l'a été).
- Mode --strict de test_webdav.py sur un vrai dossier (MKCOL, MOVE et DELETE de dossier) : 1 passage par ligne sur clone et 1 sur serveur partagé, pas 2 sur clone.
- Aucun client Windows ni Office (Explorateur, Word, Excel) : les effets cités pour Word (HEAD à 0) et pour l'Explorateur (LOCK d'un nom libre, renommage de dossier, fichiers ~$) viennent des commentaires du code et des titres de commits, pas d'une mesure.
- davfs2 : listage d'un montage non testable dans ce bac à sable (même échec contre un serveur de référence) ; création de fichier par davfs2 non essayée côté courrier ; cadaver essayé seulement en dépôt sur LATEST.
- Verrou applicatif du courrier (is_locked, 423 au PUT), présenté par le code comme la vraie protection en écriture : non essayé.
- Résidu observé mais non analysé : après test_webdav.py côté courrier sur MAIN et LATEST, les documents ECM miroirs des pièces de courrier (dont celui du .exe refusé, sans version) restent à la corbeille de l'ECM dans le dossier du courrier.
- Ordre dans lequel un chemin choisit parmi des dossiers homonymes (répartition variable des fichiers après L1-D06) : non recherché.
- L1-D09 : conséquence pour de vrais utilisateurs derrière une même adresse IP non mesurée (déduite du code) ; comportement avec plusieurs processus serveur non essayé ; RECETTE non essayée (pas de cache dans son code).
- Erreurs vues dans le journal du serveur partagé MAIN pendant mon passage (UnicodeEncodeError latin-1 sur HEAD/GET d'une pièce de courrier dont le nom contient un tiret long) : provoquées par les requêtes d'un autre poste, non rejouées par moi.
- Grands fichiers (limite de 100 Mo), Depth: infinity, accès concurrents et noms accentués : hors des deux campagnes, non essayés.
- Bases privées dav_l1_main, dav_l1_latest, dav_l1_recette, dav_l1_cooldown : laissées en place, non supprimées. Les 4 instances correspondantes sont arrêtées (pids 2880, 3115, 3199, 5447 ; trace : /tmp/claude-0/s/497757247712/scratchpad/live/campagnes/arret_instances.txt).

### 3.2 Conformité litmus

Périmètre : litmus 0.13 sur /webdav/aite_ecm des trois lignes (MAIN 8171, LATEST 8172, RECETTE 8173) et tentative sur /webdav/aite_courrier. Chaque passage litmus et chaque scénario manuel a été rejoué au moins deux fois, résultats identiques test par test.
ECM, litmus tel quel — réussis / échoués / sautés (avertissements) :
- MAIN et RECETTE (identiques test par test) : basic 8/6/2 (2), copymove 5/5/3 (0), props 7/5/18 (0), locks 8/5/28 (1), http 4/0/0 (0) ; total 32 réussis, 21 échoués, 51 sautés sur 104.
- LATEST : basic 11/3/2 (3), copymove 5/5/3 (0), props 7/5/18 (0), locks 18/12/11 (12 lignes d'avertissement sur 4 tests), http 4/0/0 (0) ; total 45 réussis, 25 échoués, 34 sautés sur 104.
Ces chiffres sont dominés par un faux négatif : litmus dépose des fichiers sans extension, que le produit refuse volontairement (409 « Format non autorisé ») ; 13 des 21 échecs et les 51 sauts (MAIN, RECETTE), 14 des 25 échecs et les 34 sauts (LATEST) en découlent. La liste des formats ECM est une constante de code, pas un paramètre système : pas d'instance privée possible, code non modifié.
Sur LATEST, la commande unique « litmus -k » ne dépasse pas basic (copymove, props, locks, http : 1 réussi / 1 échoué chacun, begin en 405) car le dossier litmus/ non vide ne peut pas être supprimé (409 voulu) ; les chiffres LATEST viennent de passages suite par suite après vidage.
Complément : litmus rejoué derrière un proxy de renommage à moi (ajoute « .txt », serveur intact ; http non rejoué) — réussis/échoués/sautés : LATEST basic 14/2/0, copymove 7/6/0, props 20/10/0, locks 19/13/9 (20/14/7 avec demo.agent1 en seconde session) ; RECETTE 11/5/0, 7/6/0, 20/10/0, 16/10/15 (15/13/13) ; MAIN 8/6/2, 7/6/0, 9/5/16, 8/5/28.
Classement des 31 échecs LATEST derrière le proxy : 17 restrictions voulues ou artefacts (COPY 403 x5 et 1 cascade, propriétés mortes non conservées x8, seconde session du même compte x3), 13 non-conformités sans impact connu, 1 défaut. MAIN : 22 échecs dont 13 relèvent de défauts ; RECETTE : 31 dont 5.
Dix défauts retenus. ECM : D01 (bloquant, MAIN seul) fichier introuvable sous le nom du client après dépôt, doublons ; D02 (MAIN, RECETTE) MKCOL sur dossier existant crée un doublon ; D03 (trois lignes) MOVE sur destination existante ignore Overwrite : deux documents homonymes, la lecture rend l'ancien contenu, l'enregistrement par fichier temporaire puis renommage est cassé alors que le README le dit géré ; D04 (MAIN, RECETTE) dossiers ni renommables ni supprimables (404) ; D05 (RECETTE) l'ancien nom reste un alias après renommage, un PUT dessus écrit dans le document renommé ; D06 (trois lignes) parent absent : 404 au lieu de 409 ; D09 (MAIN, RECETTE) LOCK sur nom libre : 404 ; D10 (trois lignes) délai de verrou annoncé non appliqué.
LATEST corrige D01, D02, D04 et D09 ; il lui reste D03, D06 et D10 côté ECM.
Courrier : litmus ne peut pas s'initialiser (MKCOL 403, restriction documentée) : 6 passages, chaque suite 1 réussi (init) / 1 échoué (begin). L'équivalent de basic rejoué à la main passe sur les trois lignes (PUT, GET, PROPFIND, DELETE, refus de MKCOL), avec deux défauts présents partout : D07, un fichier dont le nom contient un caractère hors latin-1 (œ, apostrophe typographique, €) se dépose (201) mais ne peut plus être lu (GET et HEAD : connexion coupée, UnicodeEncodeError côté serveur) ; D08, MOVE sur un nom existant donne deux pièces de même nom. RECETTE refuse en plus les .txt (liste de formats plus courte).
Client réel rclone 1.60.1 (accès direct) : mkdir imbriqué et copie d'arborescence échouent sur les trois lignes ; sur MAIN chaque fichier copié est déclaré en erreur ; sur MAIN et RECETTE chaque copie recrée le dossier ; sur LATEST chaque copie redépose tout (2 versions après 2 copies identiques) parce que le nom publié diffère du nom déposé.
Non vérifié avec Windows, Office, Finder ni davfs2 : les effets annoncés sur ces clients sont déduits des traces. CLARKE : pas de serveur, lecture de code seulement.
État laissé : mes 6 proxys sont arrêtés, ports 8311-8316 libres ; aucune instance Odoo privée lancée ; aucun paramètre, module, fichier de dépôt ni objet d'autrui touché ; aucune écriture SQL ; 0 essai d'authentification erroné. Restent sur chaque base partagée un dossier racine L2-litmus (MAIN 105 dossiers / 147 documents, LATEST 90 / 115, RECETTE 107 / 144) et un courrier d'essai L2 sans pièce.

Contrôles : 34 PARTIEL, 4 NON TESTABLE, 4 KO, 3 OK (total 45).

#### litmus D01 — bloquant — défaut

**ECM : un fichier déposé est introuvable sous le nom que le client vient d'utiliser ; chaque nouvel enregistrement crée un doublon**

- **Lignes touchées.** MAIN (CLARKE : même code à la lecture, non testé). Corrigé sur LATEST et RECETTE.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après un dépôt réussi (201), lire, verrouiller, renommer ou supprimer par le même nom échoue en 404. litmus : put_get, put_get_utf8_segment (GET 404), move (404), propset et propget (404), lock_excl (404), fail_cond_put_unlocked (201, doublon). Client réel rclone 1.60.1 : « top.txt: Failed to copy: object not found », sortie 4, alors que le document existe ; relancer la copie crée un second document « top » ; rclone cat échoue. Explorateur, Finder et davfs2 relisent aussi le nom qu'ils viennent d'écrire (non rejoué avec eux).
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:115-123 — _document_by_filename ne reconnaît que le nom publié « RÉFÉRENCE - Titre.ext » ou la référence en tête du nom ; le nom du client n'est jamais retrouvé, donc put_file crée un nouveau document à chaque PUT.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D01 8171 <suffixe neuf> — exécute : curl -u demo.admin:<mot de passe> -X MKCOL http://localhost:8171/webdav/aite_ecm/L2-litmus/L2-repro-<suffixe>/ ; curl -u demo.admin:<mot de passe> -T v1.txt .../res.txt (201) ; curl -u demo.admin:<mot de passe> .../res.txt (404) ; curl -u demo.admin:<mot de passe> -T v2.txt .../res.txt (201) ; PROPFIND Depth: 1 : deux « DOC-... - res.txt ».
```

#### litmus D02 — majeur — défaut

**ECM : MKCOL sur un dossier existant répond 201 et crée un dossier homonyme en double**

- **Lignes touchées.** MAIN, RECETTE (CLARKE : même code à la lecture). Corrigé sur LATEST (405).
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** rclone émet MKCOL sur le dossier de destination à chaque copie et attend 405 s'il existe : chaque exécution crée un nouveau dossier de même nom (2 dossiers « arbre » en base après 2 copies). Sur RECETTE les dépôts suivants vont dans le nouveau dossier et le contenu du premier disparaît des listes WebDAV ; sur MAIN le doublon reste vide. Ces doublons ne peuvent pas être supprimés par WebDAV (D04). litmus : mkcol_again en échec.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:299-310 et /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:315 — mkcol crée le dossier sans vérifier qu'un dossier de ce nom existe déjà sous le parent (contrôle ajouté sur LATEST, /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:400-415).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D02 8171 <suffixe neuf> (ou 8173) — exécute deux fois : curl -u demo.admin:<mot de passe> -X MKCOL http://localhost:8171/webdav/aite_ecm/L2-litmus/L2-repro-<suffixe>/d/ (201 puis 201 ; LATEST : 201 puis 405) ; PROPFIND Depth: 1 : deux entrées d/.
```

#### litmus D03 — majeur — défaut

**ECM : MOVE sur une destination existante ignore Overwrite, laisse deux documents homonymes et la lecture rend l'ancien contenu**

- **Lignes touchées.** LATEST, RECETTE ; MAIN aussi lorsque la source est désignée par son nom publié (seul nom utilisable sur MAIN).
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Tout client qui enregistre en écrivant un fichier temporaire puis en le renommant sur l'original : la nouvelle version part dans un second document de même titre, l'original reste à l'ancienne version et c'est lui que rend la lecture par nom (GET rapport.txt = « version 1 »). Le README affirme pourtant que ce schéma est reconnu, « sans document fantôme » (README lignes 247-249 sur LATEST, 177-179 sur MAIN et RECETTE). Overwrite: F n'est pas respecté non plus (201 au lieu de 412) : litmus copymove/move en échec. Clients concernés par déduction (non rejoués) : applications à enregistrement atomique sur un montage davfs2 ou Finder ; rclone n'est pas concerné (il supprime la destination avant de déplacer).
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:372-398 — move renomme le titre sans chercher si un document répond déjà au nom de destination ; /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:255-260 — l'en-tête Overwrite n'est jamais lu et la réponse est toujours 201. Même logique sur RECETTE (/home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:290) et MAIN (/home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:274). La recherche par titre rend ensuite le premier des homonymes.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D03 8172 <suffixe neuf> (ou 8173) — exécute, B=http://localhost:8172/webdav/aite_ecm/L2-litmus/L2-repro-<suffixe> : curl -u demo.admin:<mot de passe> -T v1.txt B/rapport.txt (201) ; curl -u demo.admin:<mot de passe> -T v2.txt B/rapport-tmp.txt (201) ; curl -u demo.admin:<mot de passe> -X MOVE -H 'Destination: B/rapport.txt' -H 'Overwrite: T' B/rapport-tmp.txt (201) ; curl -u demo.admin:<mot de passe> B/rapport.txt (« version 1 ») ; PROPFIND Depth: 1 : deux « DOC-... - rapport.txt ». Via litmus : test 9 de copymove derrière le proxy.
```

#### litmus D04 — majeur — défaut

**ECM : un dossier ne peut être ni renommé, ni déplacé, ni supprimé par WebDAV (404)**

- **Lignes touchées.** MAIN, RECETTE (CLARKE : même code à la lecture). Corrigé sur LATEST.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Le README promet qu'on « renomme, déplace et supprime comme sur un disque » (ligne 22). Or MOVE et DELETE d'un dossier répondent 404. L'Explorateur Windows et le Finder créent un dossier sous un nom provisoire puis le renomment aussitôt (MKCOL puis MOVE, rappelé par le commentaire du code LATEST ligne 421-425) : le dossier resterait sous son nom provisoire, impossible à retirer (non rejoué sur ces clients). litmus : delete_coll et delete_fragment en échec.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:267-274 — delete et move ne résolvent que des documents (_resolve_file) ; idem /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:283 et 290. LATEST ajoute _move_folder (lignes 420-462) et _delete_folder (lignes 464-484).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D04 8171 <suffixe neuf> (ou 8173) — exécute : curl -u demo.admin:<mot de passe> -X MKCOL .../L2-repro-<suffixe>/f1/ (201) ; curl -u demo.admin:<mot de passe> -X MOVE -H 'Destination: .../L2-repro-<suffixe>/f3/' .../L2-repro-<suffixe>/f1/ (404) ; curl -u demo.admin:<mot de passe> -X DELETE .../L2-repro-<suffixe>/f1/ (404).
```

#### litmus D05 — majeur — défaut

**ECM : après un renommage, l'ancien nom reste un alias ; un dépôt sous l'ancien nom écrit dans le document renommé**

- **Lignes touchées.** RECETTE seulement (MAIN : non applicable, LATEST : correct).
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Quelqu'un renomme note.txt en note-sauvegarde.txt pour garder l'ancien, puis dépose un nouveau note.txt : le serveur répond 204 et range le nouveau contenu comme nouvelle version de « note-sauvegarde » ; les deux noms rendent « version 2 », aucun document « note » n'est créé. Écriture silencieuse dans le mauvais document (l'ancienne version reste dans l'historique).
- **Cause.** /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:134-137 — troisième clé de _document_by_filename (lignes 109-140) : le nom réel du fichier de la dernière version ; un renommage change le titre mais pas ce nom de fichier, qui continue donc de désigner le document.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D05 8173 <suffixe neuf> — exécute : PUT note.txt (201) ; MOVE note.txt vers note-sauvegarde.txt (201) ; GET note.txt (200, attendu 404) ; PUT note.txt avec v2.txt (204, attendu 201) ; GET note-sauvegarde.txt (« version 2 ») ; PROPFIND Depth: 1 : un seul document.
```

#### litmus D06 — mineur — défaut

**ECM : parent absent signalé par 404 au lieu de 409 (MKCOL, PUT, MOVE)**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** rclone 1.60.1 attend 409 pour créer les dossiers parents : « rclone mkdir a/b/c » échoue (« Failed to mkdir: 404 NOT FOUND ») et une copie d'arborescence laisse de côté les fichiers situés deux niveaux sous un dossier nouveau (« Update mkParentDir failed: 404 NOT FOUND », sortie 1). Explorateur, Finder et davfs2 créent les dossiers un niveau à la fois et ne sont pas concernés. rclone n'est pas cité comme client par le README ECM. litmus : avertissements put_no_parent et mkcol_no_parent.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:95-109 — _folder_by_segments lève WebdavNotFound (ligne 109) pour un segment intermédiaire absent, et mkcol, put_file, move le laissent remonter tel quel (idem MAIN ligne 85, RECETTE ligne 79). Seul le déplacement de dossier de LATEST rend 409.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D06 8172 <suffixe neuf> — exécute : curl -u demo.admin:<mot de passe> -X MKCOL .../L2-repro-<suffixe>/a/b/ (404) ; curl -u demo.admin:<mot de passe> -T v1.txt .../L2-repro-<suffixe>/absent/x.txt (404) ; RCLONE_CONFIG=/tmp/claude-0/s/497757247712/scratchpad/live/litmus/rclone/rclone.conf rclone mkdir l2latest:L2-litmus/L2-repro-<suffixe>/n1/n2/n3 --retries 1 --low-level-retries 1 (échec).
```

#### litmus D07 — majeur — défaut

**Courrier : un fichier dont le nom contient un caractère hors latin-1 se dépose mais ne peut plus être lu (GET et HEAD sans réponse)**

- **Lignes touchées.** MAIN, LATEST, RECETTE (CLARKE : même ligne de code, non testé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Noms contenant œ, une apostrophe typographique, le signe €, ou toute écriture non latine : PUT 201 et PROPFIND 207, mais GET et HEAD coupent la connexion (curl : code 000, sortie 52 « Empty reply from server »). La pièce apparaît dans le lecteur réseau mais ne s'ouvre ni ne se copie, quel que soit le client. Les accents présents en latin-1 (é, è, à, ç) fonctionnent. L'ECM n'est pas touché (res-€.txt : GET 200). Le journal d'accès inscrit 200 alors que rien n'est envoyé.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:204 (MAIN : ligne 206 ; RECETTE : ligne 205 ; CLARKE : ligne 206) — l'en-tête Content-Disposition reçoit le nom brut ; le serveur HTTP encode les en-têtes en latin-1 et lève « UnicodeEncodeError: 'latin-1' codec can't encode character » au moment d'écrire la réponse.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D07 8172 <suffixe neuf> — exécute dans le courrier d'essai : curl -u demo.admin:<mot de passe> -T x.pdf 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0294/L2-<suffixe>-%C5%93uvre.pdf' (201) ; curl -sS -u demo.admin:<mot de passe> sur la même URL (000, curl 52) ; PROPFIND Depth: 0 (207) ; DELETE (204).
```

#### litmus D08 — majeur — défaut

**Courrier : MOVE sur un nom existant ignore Overwrite et laisse deux pièces de même nom dans le courrier**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** MOVE avec Overwrite: F sur un nom déjà pris répond 201 au lieu de 412 ; PROPFIND liste ensuite deux fois la même adresse, GET rend l'ancienne pièce et la nouvelle devient inaccessible par WebDAV tant que la première n'est pas supprimée. Même conséquence que D03 pour un client qui enregistre par fichier temporaire puis renommage (déduit, non rejoué avec un tel client).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:271-290 (MAIN : même ligne ; RECETTE : ligne 276) — move_resource renomme la pièce sans vérifier qu'une pièce porte déjà ce nom ; le contrôleur (/home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:255) ne lit pas Overwrite.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D08 8172 <suffixe neuf> — exécute, C=http://localhost:8172/webdav/aite_courrier/COUR-2026-0294 : PUT C/L2-<suffixe>-m1.pdf (201) ; PUT C/L2-<suffixe>-m2.pdf (201) ; curl -u demo.admin:<mot de passe> -X MOVE -H 'Destination: C/L2-<suffixe>-m2.pdf' -H 'Overwrite: F' C/L2-<suffixe>-m1.pdf (201) ; PROPFIND Depth: 1 : deux fois m2.pdf ; GET m2.pdf : contenu de l'ancien m2 ; deux DELETE pour nettoyer.
```

#### litmus D09 — majeur — défaut

**ECM : LOCK sur un nom encore libre refusé en 404**

- **Lignes touchées.** MAIN, RECETTE (CLARKE : même code à la lecture). Corrigé sur LATEST (201).
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** La RFC 4918 demande de créer une ressource vide verrouillée. Le code LATEST justifie sa correction ainsi : l'Explorateur Windows verrouille le nom avant de déposer le contenu, et refuser ce verrou revient à refuser toute création depuis le lecteur réseau. Je n'ai pas pu le rejouer sur un vrai Windows : la gravité repose sur cette explication des développeurs. litmus : unmapped_lock en échec, et lock_excl, lock_shared en cascade dans le passage brut.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:247-249 et /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:263 — lock appelle _resolve_file, qui lève 404 si aucun document ne porte ce nom. Correction LATEST : /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:310-349 (_lock_free_name).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D09 8171 <suffixe neuf> (ou 8173) — exécute : curl -u demo.admin:<mot de passe> -X LOCK -H 'Timeout: Second-600' -H 'Content-Type: application/xml' -H 'Depth: 0' --data '<lockinfo exclusif, write>' http://localhost:8171/webdav/aite_ecm/L2-litmus/L2-repro-<suffixe>/nouveau.txt (404 ; LATEST : 201).
```

#### litmus D10 — mineur — défaut

**ECM : le délai de verrou annoncé au client n'est pas celui appliqué**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** La réponse à LOCK recopie le délai demandé (Second-5, Second-3600) mais la réservation dure le délai de réservation ECM : 8 s après un verrou annoncé pour 5 s, un autre compte reçoit encore 423 « Réservé par ... ». D'après le code la durée réelle vient du paramètre aite_ecm.checkout_hours (48 h par défaut, non attendue sur le banc). Si un client quitte sans UNLOCK (plantage, coupure), les collègues restent bloqués bien au-delà du délai affiché, jusqu'à libération manuelle. Choix de modèle (réservation), mais l'annonce est fausse.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:270 (MAIN : ligne 244 ; RECETTE : ligne 252) — le Timeout de la requête est renvoyé tel quel ; /home/user/wt/latest/addons/aite_ecm_document/models/aite_ecm_document.py:515-541 — l'échéance est fixée à maintenant + aite_ecm.checkout_hours.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/repro.sh D10 8172 <suffixe neuf> (ou 8173) — exécute : PUT lk.txt par demo.admin (201) ; LOCK avec Timeout: Second-5 (réponse <D:timeout>Second-5</D:timeout>) ; sleep 8 ; PUT lk.txt par demo.agent1 (423) ; UNLOCK par demo.admin ; PUT par demo.agent1 (204). Sur MAIN, passer par le nom publié : bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_locks_ecm.sh main 8171 <suffixe neuf> (LK12, LK12b).
```

#### litmus R01 — info — restriction voulue

**ECM : dépôt refusé pour tout fichier sans extension admise (409) — cause principale des échecs et des sauts de litmus**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Aucun pour un usage bureautique ; fausse les suites de conformité : litmus nomme ses fichiers res, copysrc, prop, lockme, foo.0. En découlent 13 des 21 échecs et les 51 sauts sur MAIN et RECETTE, 14 des 25 échecs et les 34 sauts sur LATEST. Les fichiers temporaires (~$, .~lock, ._, .tmp) sont refusés en 403 par le même principe.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_document/models/aite_ecm_document.py:25-30 (ALLOWED_EXTENSIONS, constante de classe) et 400-408 (contrôle dans add_version) ; non réglable par ir.config_parameter, d'où l'absence d'instance privée.
- **Reproduction.**

```
cd <répertoire vide> && litmus -k http://localhost:8172/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe> — test 3 put_get : PUT .../litmus/res -> 409.
```

#### litmus R02 — info — restriction voulue

**COPY refusé (403) sur les deux points d'accès**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** litmus : copy_simple, copy_overwrite, copy_coll, move_coll et locks/copy en échec, copy_shallow en cascade, avertissement copy_nodestcoll (403 au lieu de 409). Une copie côté serveur (par exemple rclone copy d'un dossier distant vers un autre du même serveur) échoue ; les clients qui copient par lecture puis écriture ne sont pas concernés. Documenté pour le courrier ; l'ECM n'annonce pas COPY dans Allow.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:262-263 et /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:263 — réponse 403 fixe (choix de conception).
- **Reproduction.**

```
cd <répertoire vide> && TESTS=copymove litmus -k http://localhost:8312/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe>, après avoir lancé /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/rename_proxy.py --listen 8312 --upstream http://localhost:8172 --log <fichier>.
```

#### litmus R03 — info — restriction voulue

**PROPPATCH acquitté mais aucune propriété n'est conservée**

- **Lignes touchées.** MAIN (non mesurable, D01), LATEST, RECETTE ; courrier : 3 lignes
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** litmus props derrière le proxy : 8 propget en échec (« No value given for property ») et 11 lignes d'avertissement. Aucun client n'est bloqué ; les dates que l'Explorateur Windows pose par PROPPATCH après un dépôt ne sont pas gardées (déduit, non rejoué). Documenté pour le courrier (docs/WEBDAV.md).
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:195-202 — _handle_proppatch répond 207 sans rien stocker (MAIN ligne 183, RECETTE ligne 182).
- **Reproduction.**

```
cd <répertoire vide> && TESTS=props litmus -k http://localhost:8312/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe> (proxy de renommage lancé comme en R02).
```

#### litmus R04 — info — restriction voulue

**ECM LATEST : un dossier non vide ne se supprime pas (409) et un dossier ne s'écrase pas (412 même avec Overwrite: T)**

- **Lignes touchées.** LATEST
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Protège contre la suppression en masse. Effet mesuré : la commande unique « litmus -k » ne peut pas recréer son dossier entre deux suites (DELETE litmus/ -> 409 « Le dossier « litmus » n'est pas vide. », puis MKCOL -> 405) : copymove, props, locks et http s'arrêtent à begin (1 réussi / 1 échoué chacun). Un client qui compte sur la suppression récursive de la RFC échouerait de même (non rejoué).
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:464-484 (_delete_folder) et 420-462 (_move_folder : « on ne fusionne jamais »), décrit dans le README LATEST.
- **Reproduction.**

```
cd <répertoire vide> && litmus -k http://localhost:8172/webdav/aite_ecm/L2-litmus/ demo.admin <mot de passe>, le dossier L2-litmus/litmus/ contenant déjà un sous-dossier.
```

#### litmus R05 — info — restriction voulue

**Courrier : MKCOL interdit, MOVE limité au même courrier, courrier non supprimable, verrou seulement consultatif**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** litmus ne peut pas créer son dossier de travail : aucune des 5 suites ne s'exécute. Le verrou ne protège pas : pendant un LOCK de demo.admin, PUT de demo.agent1 -> 204 et LOCK de demo.agent1 -> 200 ; deux personnes peuvent donc enregistrer la même pièce sans avertissement (chaque dépôt reste une version). Comportements décrits dans docs/WEBDAV.md.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:251-253 (MKCOL -> 403) et 266-279 (jeton de verrou non conservé, toujours 200).
- **Reproduction.**

```
cd <répertoire vide> && litmus -k http://localhost:8172/webdav/aite_courrier/ demo.admin <mot de passe> ; à la main : bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_basic_courrier_ext.sh latest 8172 <suffixe neuf> pdf.
```

#### litmus R06 — mineur — restriction voulue

**ECM : le nom publié (« RÉFÉRENCE - Titre.ext ») diffère du nom déposé**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après le dépôt de top.txt, la liste montre « DOC-2026-01567 - top.txt ». Un client qui compare la liste à ses fichiers ne s'y retrouve pas : sur LATEST chaque « rclone copy » redépose tous les fichiers comme nouveaux (PUT 204, 2 versions après 2 copies identiques) et « rclone cat top.txt » ne rend rien. Dans un lecteur monté, le fichier change de nom à l'actualisation (déduit). Schéma de nommage documenté dans le README.
- **Cause.** Choix de conception documenté (README du module aite_ecm_webdav) ; LATEST et RECETTE acceptent en plus le nom du client en lecture et en écriture, mais la liste ne publie que le nom à référence.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/rclone_check.sh latest <suffixe neuf> (étapes R4 à R8).
```

#### litmus R07 — info — restriction voulue

**ECM : le verrou est une réservation par utilisateur, les jetons ne comptent pas**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Une seconde session du même compte, sans jeton, peut modifier ou supprimer le fichier verrouillé (litmus notowner_modify : DELETE -> 204, 3 échecs sur LATEST, 2 sur RECETTE). Avec un autre compte la protection joue : PUT et LOCK -> 423, DELETE et MOVE -> 403. Le même utilisateur sur deux postes n'est donc pas protégé contre lui-même.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:310-335 (lock = réservation ECM) ; l'en-tête If n'est lu par aucun contrôleur.
- **Reproduction.**

```
cd <répertoire vide> && TESTS=locks litmus -k http://localhost:8312/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe> (proxy comme en R02) ; avec un second compte : ajouter au proxy --second-user demo.agent1:<mot de passe>.
```

#### litmus N01 — info — non-conformité sans impact connu

**ECM : MKCOL accepté avec un corps (201 au lieu de 415) et sur un nom déjà porté par un document (201 au lieu de 405)**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Aucun client courant n'envoie de corps avec MKCOL. Le second cas crée un dossier portant le nom d'un fichier ; sur LATEST un DELETE de ce nom archive alors le dossier et laisse le document. litmus : mkcol_with_body (3 lignes) et mkcol_over_plain (LATEST, RECETTE) en échec.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:251-253 — le corps n'est pas regardé ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:400-415 — mkcol ne compare qu'aux dossiers frères, pas aux documents.
- **Reproduction.**

```
cd <répertoire vide> && TESTS=basic litmus -k http://localhost:8312/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe> (proxy comme en R02) : tests 6 et 14.
```

#### litmus N02 — info — non-conformité sans impact connu

**PROPFIND : le corps de la requête est ignoré (XML mal formé -> 207 au lieu de 400)**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucun connu : les clients reçoivent toujours le même jeu de propriétés. litmus : propfind_invalid et propfind_invalid2 en échec sur les 3 lignes ; même réponse 207 sur le courrier.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:190-193 — _handle_propfind ne lit que l'en-tête Depth (MAIN ligne 178, RECETTE ligne 177).
- **Reproduction.**

```
cd <répertoire vide> && TESTS=props litmus -k http://localhost:8172/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe> : tests 2 et 3.
```

#### litmus N03 — info — non-conformité sans impact connu

**ECM : jetons de verrou décoratifs (nouveau jeton au rafraîchissement, UNLOCK accepté avec n'importe quel jeton, verrou partagé rendu exclusif, lockdiscovery incomplet, 403 au lieu de 423)**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** litmus : refresh x2 et indirect_refresh (« No activelock for <jeton> returned in LOCK refresh response »), notowner_lock x2 (UNLOCK jeton « foobar » -> 204), lock_shared. À la main : UNLOCK du propriétaire avec un faux jeton libère le verrou ; celui d'un autre compte répond 204 sans rien libérer. Aucun blocage observé ; un client qui contrôle le jeton rendu au rafraîchissement comme le fait litmus signalerait une erreur (non rejoué avec davfs2). L'auteur du verrou n'est pas publié dans lockdiscovery.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:265-284 — jeton tiré au hasard à chaque LOCK (ligne 269), jamais conservé ni comparé ; lockdiscovery sans jeton, owner ni timeout (lignes 165-168) ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:351-360 (unlock).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_locks_ecm.sh latest 8172 <suffixe neuf> (LK2, LK7, LK10, LK11, LK14).
```

#### litmus N04 — mineur — non-conformité sans impact connu

**ECM : conditions de requête ignorées (If, If-Match, If-None-Match) ; pas de GET conditionnel**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** PUT avec If-None-Match: * sur un fichier existant -> 204 et PUT avec If-Match faux -> 204 (contenu remplacé) ; GET avec l'etag courant -> 200 au lieu de 304. litmus : cond_put_corrupt_token, fail_complex_cond_put, fail_cond_put_unlocked, fail_cond_put (204). La garde contre l'écrasement d'une modification concurrente qu'un client fonde sur ces en-têtes ne joue pas ; l'ancien contenu reste dans l'historique des versions et la réservation protège entre comptes.
- **Cause.** Aucun contrôleur ne lit If, If-Match, If-None-Match ni Overwrite ; seul Depth est lu (/home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:191 ; MAIN ligne 179 ; RECETTE ligne 178).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_cond_ecm.sh latest 8172 <suffixe neuf> (C1 à C4).
```

#### litmus N05 — info — non-conformité sans impact connu

**DELETE exécuté malgré un fragment (#ment) dans la cible**

- **Lignes touchées.** ECM : LATEST (dossiers et documents), RECETTE (documents) ; courrier : MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucun client réel n'envoie de fragment. litmus : avertissement delete_fragment sur LATEST (« unsafe »). Sur MAIN et RECETTE le même test échoue pour une autre raison (D04).
- **Cause.** non recherchée (le journal d'accès montre « DELETE .../L2-b-frag.pdf#ment » -> 204 : le fragment est écarté avant la résolution du chemin).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_fragment.sh latest 8172 <suffixe neuf> (utilise curl --request-target, car curl retire sinon le fragment).
```

#### litmus N06 — info — non-conformité sans impact connu

**ECM LATEST : LOCK sur un nom libre ou sur un dossier répond 201 sans rien protéger**

- **Lignes touchées.** LATEST
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après LOCK de demo.admin sur nouveau.txt (201), PUT de demo.agent1 sur ce nom -> 201 ; après LOCK d'un dossier (201), DELETE d'un fichier du dossier par une autre session -> 204 (litmus test 34 notowner_modify). Aucun client connu ne compte sur ces deux verrous pour se protéger d'autrui.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:337-349 — _lock_free_name contrôle seulement le dossier d'accueil et ne retient rien.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_locks_ecm.sh latest 8172 <suffixe neuf> (LK15, LK15b, LK16).
```

#### litmus N07 — info — non-conformité sans impact connu

**ECM : MOVE répond toujours 201 et ne tient pas compte de l'hôte de Destination**

- **Lignes touchées.** LATEST, RECETTE (MAIN : non mesurable par le nom du client)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** MOVE avec Destination sur http://example.invalid/... -> 201 et renommage local (un refus est attendu). Sans effet connu ; ce comportement tolère un proxy inverse qui ne réécrit pas Destination.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:176-180 — _dest_to_subpath ne garde que le chemin de Destination ; lignes 255-260 : réponse 201 fixe.
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_move_ecm.sh latest 8172 <suffixe neuf> (M3, M7).
```

#### litmus N08 — info — non-conformité sans impact connu

**Courrier MAIN : HEAD rend Content-Length: 0**

- **Lignes touchées.** MAIN (LATEST et RECETTE rendent 41)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Aucun connu : les clients lisent la taille dans PROPFIND.
- **Cause.** /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:212-214 — set_data(b'') recalcule Content-Length à 0 ; corrigé sur LATEST (lignes 210-223).
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/man_basic_courrier_ext.sh main 8171 <suffixe neuf> pdf (ligne HEAD).
```

#### litmus B01 — info — limite du banc

**litmus n'a qu'un compte : ses tests « notowner » opposent deux sessions du même utilisateur**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Les tests notowner_modify et notowner_lock mesurent un cas que le modèle de réservation par utilisateur ne distingue pas. Complété par un proxy à moi qui change le compte de la seconde session (demo.agent1) : LATEST 20 réussis / 14 échoués / 7 sautés, RECETTE 15 / 13 / 13, MAIN 8 / 5 / 28. Ce proxy et le renommage en « .txt » sont de mon outillage : les chiffres « derrière le proxy » ne sont pas ceux de litmus seul.
- **Cause.** Outil de mesure (litmus prend un seul couple identifiant / mot de passe).
- **Reproduction.**

```
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/litmus/scripts/rename_proxy.py --listen 8315 --upstream http://localhost:8172 --log <fichier> --second-user demo.agent1:<mot de passe>, puis TESTS=locks litmus -k http://localhost:8315/webdav/aite_ecm/L2-litmus/<dossier neuf>/ demo.admin <mot de passe>.
```

#### litmus B02 — info — limite du banc

**Second passage manuel lancé en parallèle : résultats MAIN et RECETTE invalidés par mes propres scripts, refaits**

- **Lignes touchées.** MAIN, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucun sur le produit. Mes scripts partageaient leurs fichiers temporaires ; lancés en parallèle sur trois lignes, plusieurs envois n'ont jamais atteint MAIN et RECETTE (code 000 dans les traces suffixées b, et c_pdf pour le courrier MAIN). Ces passages sont écartés ; le second passage valide porte les suffixes c (ECM) et d (courrier) et concorde requête par requête avec le premier.
- **Cause.** Erreur de mon outillage (variable de nom de fichier mal délimitée), corrigée par un répertoire temporaire propre à chaque exécution.
- **Reproduction.**

```
n/a (ne concerne pas le produit).
```

**Non fait dans cette campagne**

- Suite http non rejouée derrière le proxy de renommage : elle ne dépose aucun fichier et passe déjà 4/4 en direct sur les trois lignes.
- Aucune instance privée (clone.sh) n'a été montée : la liste des formats ECM est une constante de code, pas un paramètre système ; côté courrier un paramètre aite_courrier.allowed_extensions existe dans le code de MAIN et LATEST, mais litmus bute d'abord sur MKCOL 403, donc l'assouplir n'aurait rien débloqué.
- Aucun essai avec l'Explorateur Windows, Office ou le Finder (absents du banc) ni avec davfs2 (des montages davfs2 d'un autre agent étaient actifs sur les trois serveurs, je n'y ai pas touché) : les effets annoncés sur ces clients pour D03, D04, D08, D09, D10, R03 et R06 sont déduits des traces de protocole et, pour D04 et D09, des commentaires du code LATEST. Seul rclone 1.60.1 a été exécuté pour de vrai.
- rclone : seuls mkdir, copy, lsf et cat ont été joués ; sync, purge, moveto et la copie côté serveur ne l'ont pas été.
- CLARKE : pas de serveur, donc aucune mesure ; seulement une lecture de code qui laisse attendre D01, D02, D04, D07 et D09.
- Durée réelle de la réservation ECM (48 h par défaut d'après le code) non attendue : j'ai seulement constaté qu'un verrou annoncé pour 5 s tient encore après 8 s.
- litmus sur le courrier : un seul passage par cible et par ligne (6 passages) ; le refus de MKCOL qui l'arrête a en revanche été reconstaté à la main au moins 3 fois par ligne.
- D10 n'est pas rejouable sur MAIN avec scripts/repro.sh (le nom du client ne s'y résout pas, D01) : sur MAIN il a été constaté par le nom publié avec scripts/man_locks_ecm.sh.
- Non couverts : gros fichiers, PROPFIND Depth: infinity sur une grande arborescence, clés d'API, échecs d'authentification (0 essai volontairement erroné).
- Mes objets d'essai n'ont pas été supprimés : dossier racine L2-litmus sur chaque base (MAIN 105 dossiers / 147 documents, LATEST 90 / 115 dont 32 dossiers archivés par les tests, RECETTE 107 / 144), avec des dossiers homonymes en double sur MAIN et RECETTE que WebDAV ne permet pas de retirer, et un courrier d'essai par base sans pièce (MAIN COUR-2026-0293, LATEST COUR-2026-0294, RECETTE COUR-2026-0001). Inventaire : /tmp/claude-0/s/497757247712/scratchpad/live/litmus/traces/91_inventaire_objets_L2.txt

### 3.3 Clients réels (davfs2, rclone, cadaver, LibreOffice)

Périmètre : essais réels du 27/12/2026 avec davfs2 1.7.0, rclone 1.60.1, cadaver 0.24 et LibreOffice 24.2.7 (headless, à travers davfs2), complétés par des rejeux curl, sur LATEST (8172), MAIN (8171) et RECETTE (8173), compte demo.admin. CLARKE non exécutée (pas de serveur ; son code aite_ecm_webdav est identique à celui de MAIN).
Bilan : 174 contrôles, dont 101 OK, 60 KO, 11 PARTIEL, 2 NON TESTABLE ; 17 fiches : 13 défauts, 2 restrictions voulues, 1 non-conformité sans impact connu, 1 limite du banc.
LATEST / ECM est la seule ligne où un lecteur davfs2 monté avec ses réglages par défaut (verrous) fonctionne : montage, ls -R (232 dossiers, 140 fichiers, 6,2 s), lecture, mkdir, cp docx/pdf/txt, écrasement (v2), renommage, déplacement, dossiers (créer, renommer, supprimer), rm (corbeille), fichier de 25 Mo : conformes, empreintes identiques.
MAIN et RECETTE / ECM : avec ces mêmes réglages aucun fichier ne peut être créé (LOCK d'un nom libre : 404). Avec use_locks 0 le scénario de base passe, mais renommer un dossier échoue (EIO), un format refusé laisse un document vide, MAIN crée un doublon à chaque recopie, et chaque requête coûte 0,34 à 0,51 s contre 0,03 s sur LATEST (ls -R : 3 min 45 s pour 521 dossiers sur MAIN).
Sur les 3 lignes, trois écarts entre ce que le client croit avoir fait et ce que la GED enregistre : (1) alias de nom : une copie « REF - titre - Copie » devient une version de l'original et sa suppression envoie l'original à la corbeille ; un PDF exporté à côté d'un Word devient une version du Word (constaté avec LibreOffice sur LATEST) ; (2) « déplacer et remplacer » répond 201 sans rien remplacer et crée un document fantôme, à l'inverse de ce qu'annonce le README ; (3) un enregistrement par suppression puis réécriture envoie l'original à la corbeille (ECM) ou détruit et recrée la pièce (courrier : 2 versions ramenées à 1).
LATEST : avec davfs2 les enregistrements par fichier temporaire puis renommage échouent (sed -i, rsync par défaut : EIO), car le LOCK d'un nom libre répond 201 sans créer de ressource ; cp et vim fonctionnent.
rclone / ECM : sur LATEST copy, moveto, deletefile, rmdir sont conformes (empreintes identiques), mais la 2e passe de sync renvoie les 5 fichiers puis supprime les 5 documents (destination vide, rc=0, rejoué 2 fois) et 4 transferts sur 5 créent deux dossiers homonymes. Sur MAIN rclone annonce un échec alors que le dépôt a eu lieu, et recommence : 9 documents pour 3 fichiers, 30 pour 5 après deux sync, 44 dossiers. Sur RECETTE chaque MKCOL crée un dossier homonyme (5 « L3-rclone »).
cadaver / ECM : tout passe sur LATEST ; sur RECETTE aussi sauf rmcol (404) ; sur MAIN toute opération par le nom que le client vient de déposer répond 404 (get, propget, lock, move, delete).
Point courrier : lecture, écriture (v1 puis v2), renommage et suppression fonctionnent sur les 3 lignes avec les 3 clients ; création de dossier, copie et dépôt à la racine sont refusés (403, voulu).
Mais toute pièce dont le nom contient un caractère hors latin-1 (tiret cadratin, euro) est illisible sur les 3 lignes et par tous les clients (connexion coupée) : 55 pièces de démonstration sur 130 (42 %) sur LATEST, 55 sur 126 (44 %) sur MAIN. rclone, réglages par défaut, relance sans conclure (84 GET en 2 min 55 s avant que je l'interrompe). La même pièce se lit par le point ECM.
LibreOffice par URL WebDAV : NON TESTABLE (l'image du banc a retiré ses fournisseurs http/WebDAV). À travers davfs2 sur LATEST : ouverture et export PDF réussis côté client mais versés sur le document Word ; enregistrement sur un document existant : 1 échec sur 2 ; enregistrement sous un nouveau nom : conforme.
Formats refusés et noms temporaires : refus voulus (403/409), mais davfs2 rend cp=0 et range le fichier dans lost+found sans message.
Limites du banc : davfs2 exige buf_size 256 sur ce noyau et son démon plante (libneon) quand on liste lost+found.
Nettoyage : 6 montages démontés, aucun processus restant, aucune instance privée démarrée (rien à arrêter). Laissés en place : mes objets L3- (dont, sur MAIN, 44 dossiers et 39 documents issus de rclone), un bloc « poste L3 » dans /etc/davfs2/secrets, les répertoires /mnt/l3-*, le paquet rsync installé par apt.
Traces : /tmp/claude-0/s/497757247712/scratchpad/live/clients/tr/ ; scripts rejouables : /tmp/claude-0/s/497757247712/scratchpad/live/clients/.

Contrôles : 101 OK, 60 KO, 11 PARTIEL, 2 NON TESTABLE (total 174).

#### clients DEF-01 — majeur — défaut

**ECM : un nom qui commence par la référence, ou qui porte le même titre, désigne le document existant quelle que soit l'extension — copie, export PDF et suppression frappent l'original**

- **Lignes touchées.** LATEST, MAIN, RECETTE pour le repli par référence ; LATEST et RECETTE seulement pour le repli par titre. CLARKE : code identique à MAIN, non exécutée.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Copier un document dans son dossier (« REF - titre - Copie ») ne crée pas de second document : une version est ajoutée à l'original, et supprimer « la copie » envoie l'original à la corbeille. Exporter un PDF à côté d'un Word (constaté avec LibreOffice sur LATEST) verse le PDF comme nouvelle version du Word : le .docx disparaît du lecteur et son ancien nom renvoie du PDF. Sur LATEST et RECETTE, déposer rapport.docx puis rapport.pdf ne donne qu'un document ; avec rclone le Word finit à la corbeille, rc=0. Rien n'est détruit (versions et corbeille), mais aucun client n'est averti.
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py, _document_by_filename : LATEST l.157-162 (repli par référence) et l.163-168 (repli par titre) ; MAIN l.121-123 ; RECETTE l.129-133 (titre) et l.138-139 (référence). Les replis ignorent l'extension et le reste du nom ; put_file ajoute alors une version au document trouvé (LATEST l.287, MAIN l.231, RECETTE l.247) et delete l'envoie à la corbeille (LATEST l.368, MAIN l.270, RECETTE l.286). Le repli est voulu (commentaire : fichier réenregistré sous un autre nom par Office), ses effets ne sont pas bornés.
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh latest N (cas R1) puis /tmp/claude-0/s/497757247712/scratchpad/live/clients/repro2.sh latest N (cas R7, R8), N = suffixe neuf ; idem avec main ou recette. À la main : curl -u demo.admin:<mot de passe> -X MKCOL http://localhost:8172/webdav/aite_ecm/L3-x/ ; curl -u demo.admin:<mot de passe> -T a.txt http://localhost:8172/webdav/aite_ecm/L3-x/L3-a.txt ; lire la référence REF attribuée (PROPFIND Depth: 1) ; curl -u demo.admin:<mot de passe> -T b.txt 'http://localhost:8172/webdav/aite_ecm/L3-x/REF%20-%20L3-a%20-%20Copie.txt' (204 au lieu de 201) ; curl -u demo.admin:<mot de passe> -X DELETE sur la même URL (204 : l'original est à la corbeille).
```

#### clients DEF-02 — majeur — défaut

**ECM : MOVE sur un document existant répond 201 sans le remplacer et crée un document fantôme**

- **Lignes touchées.** LATEST, MAIN, RECETTE. CLARKE : code identique à MAIN, non exécutée.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** « Déplacer et remplacer » (mv, glisser-déposer avec remplacement, enregistrement par temporaire puis renommage) réussit côté client (mv rc=0, 201), mais la cible garde son ancien contenu et un second document « REF2 - REF1 - titre » apparaît dans le dossier. Le README annonce l'inverse : « Le service reconnaît ce schéma : la version est créée sur le bon document, sans document fantôme » (README.md l.246-248 sur LATEST, l.176-178 sur MAIN et RECETTE).
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py, move : LATEST l.372-398, MAIN l.274-297, RECETTE l.290-313. Aucune prise en compte d'une destination déjà occupée ni de l'en-tête Overwrite : le document source est simplement retitré avec le nom de destination, référence comprise.
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh latest N (cas R2). À la main, après dépôt de L3-b.txt (REF1) et de L3-b-travail.txt (REF2) dans L3-x : curl -u demo.admin:<mot de passe> -X MOVE -H 'Destination: http://localhost:8172/webdav/aite_ecm/L3-x/REF1%20-%20L3-b.txt' -H 'Overwrite: T' 'http://localhost:8172/webdav/aite_ecm/L3-x/REF2%20-%20L3-b-travail.txt' (201), puis GET de la destination : ancien contenu. Avec davfs2 : mv du fichier de travail sur le nom publié de la cible.
```

#### clients DEF-03 — majeur — défaut

**Enregistrement par suppression puis réécriture : l'original part à la corbeille (ECM) ou la pièce est détruite et recréée (courrier)**

- **Lignes touchées.** LATEST, MAIN, RECETTE (les deux points d'accès). CLARKE non exécutée.
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Courrier, davfs2 avec ses réglages par défaut : sed -i rend 0 et le contenu est juste, mais la pièce a été supprimée définitivement puis recréée ; une pièce à 2 versions n'en a plus qu'une et change d'identifiant (LATEST #472 → #556 → #558 ; MAIN #532 → #533 → #534 ; RECETTE #69 → #70 → #71). ECM, davfs2 avec use_locks 0 (seul réglage qui permette d'écrire sur MAIN et RECETTE, voir DEF-07) : l'original et son historique partent à la corbeille, un nouveau document reçoit une nouvelle référence et un titre pollué « REF - titre ». Touche tout outil qui enregistre par fichier temporaire puis renommage.
- **Cause.** Courrier : addons/aite_courrier_webdav/models/aite_courrier_webdav.py, delete → unlink() (LATEST et MAIN l.264, RECETTE l.269) ; le LOCK y est consultatif (200 sans rien créer), ce qui conduit davfs2 à émettre DELETE puis PUT. ECM : delete → action_trash (LATEST l.362-368, MAIN l.267-270, RECETTE l.283-286) ; le PUT suivant ne retrouve plus le document et put_file en crée un dont le titre est le nom complet, préfixe de référence compris (LATEST l.294-302, MAIN l.234-240, RECETTE l.250-256).
- **Reproduction.**

```
Courrier : /tmp/claude-0/s/497757247712/scratchpad/live/clients/davfs_courrier_tmprename.sh latest COUR-2026-0296 (ou main COUR-2026-0294, recette COUR-2026-0002), après montage : mount -t davfs http://localhost:8172/webdav/aite_courrier /mnt/l3-courrier-latest -o conf=/tmp/claude-0/s/497757247712/scratchpad/live/clients/davfs2-latest.conf. ECM : /tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh latest N (cas R3) : curl -X DELETE puis curl -T du même nom publié.
```

#### clients DEF-04 — majeur — défaut

**ECM : une synchronisation rejouée renvoie tout, puis rclone supprime tous les documents (rc=0)**

- **Lignes touchées.** LATEST (2 fois sur 2) et RECETTE (4 documents sur 5). Sur MAIN l'effet est différent : voir DEF-06.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** rclone sync lancé une seconde fois sur une source inchangée : 5 fichiers renvoyés (5 versions identiques) puis 5 documents supprimés ; la destination est vide, les 5 documents sont à la corbeille et rclone rend 0. rsync --inplace : chaque passe ajoute une version identique à chaque document. Une sauvegarde ou une migration planifiée vide donc le dossier à la deuxième exécution.
- **Cause.** Le serveur publie « RÉFÉRENCE - Titre.ext » à la place du nom déposé (DEF-16) ; le client ne reconnaît pas ses fichiers, les renvoie (PUT 204 par le repli par titre, LATEST aite_ecm_webdav.py l.163-168, version ajoutée l.287 sans comparaison de contenu), puis supprime les noms publiés qu'il croit étrangers à la source.
- **Reproduction.**

```
cd /tmp/claude-0/s/497757247712/scratchpad/live/clients ; . ./rc_env.sh latest ; rclone sync -v src/arbre l3ecm:L3-sync-N ; rclone sync -v src/arbre l3ecm:L3-sync-N ; rclone lsl l3ecm:L3-sync-N (vide). Ou : ./rclone_run.sh latest L3-rcloneN sync-seul.
```

#### clients DEF-05 — majeur — défaut

**ECM : dossiers homonymes créés par MKCOL**

- **Lignes touchées.** MAIN et RECETTE : systématique. LATEST : seulement quand deux MKCOL arrivent en même temps (4 transferts rclone sur 5).
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** MAIN et RECETTE : tout MKCOL sur un dossier existant répond 201 et crée un dossier de même nom ; rclone en émet un avant chaque dépôt, d'où 11 dossiers « L3-rclone » sur MAIN et 5 sur RECETTE, des documents éparpillés et des listes incohérentes (2 fichiers sur 3 visibles, « Duplicate directory found »). LATEST : MKCOL sur un dossier existant rend 405, mais deux MKCOL simultanés rendent tous deux 201 ; les deux dossiers homonymes sont listés ensemble (L3-rclone-sync, L3-rclone2-sync, L3-paire-rclone, L3-paire2-rclone).
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py, mkcol : MAIN l.299-310 et RECETTE l.315-326 créent sans vérifier l'existant ; LATEST l.400-415 vérifie par _sibling (l.133) mais sans contrainte d'unicité en base ni verrou, d'où la course.
- **Reproduction.**

```
cd /tmp/claude-0/s/497757247712/scratchpad/live/clients ; . ./rc_env.sh latest ; rclone copy -v src/paire l3ecm:L3-paireN-rclone ; puis PROPFIND Depth: 1 de http://localhost:8172/webdav/aite_ecm/ : le dossier est listé deux fois. MAIN ou RECETTE : ./rclone_run.sh main L3-rcloneN.
```

#### clients DEF-06 — majeur — défaut

**ECM / MAIN : après un dépôt, le nom que le client vient d'écrire est introuvable (404) — échecs en chaîne et doublons**

- **Lignes touchées.** MAIN. CLARKE : code identique à MAIN, non exécutée. Absent de LATEST et de RECETTE.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** cadaver : après put, les commandes get, propget, lock, move et delete sur le même nom répondent 404. rclone : « Failed to copy: object not found », rc=4, alors que le fichier est bien déposé ; ses 3 tentatives créent 3 documents par fichier (9 documents pour 3 fichiers ; 30 pour 5 après deux sync). davfs2 sans verrous et curl : redéposer un fichier crée un doublon au lieu d'une version.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py l.115-123 : _document_by_filename n'a que la correspondance exacte et le repli par référence ; le repli par titre existe sur LATEST (l.163-168) et RECETTE (l.129-133).
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/cadaver_ecm.sh main ; /tmp/claude-0/s/497757247712/scratchpad/live/clients/rclone_run.sh main L3-rcloneN ; /tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh main N (cas R5 : deux curl -T du même fichier vers http://localhost:8171/webdav/aite_ecm/L3-repro-N/L3-idem.txt rendent 201 et 201).
```

#### clients DEF-07 — majeur — défaut

**ECM / MAIN et RECETTE : LOCK sur un nom libre → 404, davfs2 par défaut ne peut créer aucun fichier**

- **Lignes touchées.** MAIN, RECETTE. CLARKE : code identique à MAIN, non exécutée. Corrigé sur LATEST (voir DEF-08).
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Le montage Linux documenté par le README (§4.3, mount -t davfs) se fait, la lecture et mkdir fonctionnent, mais tout cp d'un nouveau fichier échoue : « cannot create regular file : No such file or directory ». Contournement : use_locks 0 dans la configuration davfs2, qui expose alors à DEF-03.
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py, lock : MAIN l.247-259, RECETTE l.263-275, qui passent par _resolve_file (MAIN l.197, RECETTE l.213) et lèvent « introuvable » pour un nom libre, alors que davfs2 verrouille le nom avant de créer le fichier.
- **Reproduction.**

```
mount -t davfs http://localhost:8171/webdav/aite_ecm /mnt/l3-main -o conf=/tmp/claude-0/s/497757247712/scratchpad/live/clients/davfs2-main.conf ; mkdir /mnt/l3-main/L3-y ; cp /tmp/claude-0/s/497757247712/scratchpad/live/clients/src/L3-note.txt /mnt/l3-main/L3-y/. Au curl : /tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh main N (cas R4 : LOCK → 404).
```

#### clients DEF-08 — majeur — défaut

**ECM / LATEST : LOCK sur un nom libre répond 201 sans créer de ressource — les enregistrements par temporaire puis renommage échouent avec davfs2**

- **Lignes touchées.** LATEST.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Avec davfs2 (verrous par défaut) : sed -i (« cannot rename : Input/output error », rc=4), rsync sans --inplace (rc=23, 5 fichiers sur 5), enregistrement GLib de type .goutputstream (simulé) échouent ; rien n'est modifié dans la GED. cp, écrasement direct et vim fonctionnent. Écart à la RFC 4918 §7.3 (un LOCK réussi sur une URL libre doit créer une ressource vide verrouillée) avec effet réel pour davfs2 ; non observé avec rclone ni cadaver.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py, lock l.310-335 et _lock_free_name l.338-349 : le dossier est contrôlé, « rien n'est créé ici » (docstring). davfs2 croit la ressource créée et émet ensuite MOVE, HEAD ou DELETE sur ce nom : 404.
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh latest N (cas R4 : LOCK 201, HEAD 404, MOVE 404). Avec davfs2 : mount -t davfs http://localhost:8172/webdav/aite_ecm /mnt/l3-latest -o conf=/tmp/claude-0/s/497757247712/scratchpad/live/clients/davfs2-latest.conf ; sed -i 's/^/x/' sur un .txt publié du lecteur.
```

#### clients DEF-09 — mineur — défaut

**ECM / MAIN et RECETTE : renommer, déplacer ou supprimer un dossier répond 404**

- **Lignes touchées.** MAIN, RECETTE. CLARKE : code identique à MAIN, non exécutée. Pris en charge sur LATEST.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** On peut créer un dossier depuis le lecteur mais ni le renommer ni le supprimer : davfs2 mv → « Input/output error », cadaver rmcol → 404 même sur un dossier vide, rclone rmdir et purge → 404. Le code 404 est trompeur : le dossier existe. Fonction absente de ces lignes (leur README ne la promet pas), ajoutée sur LATEST.
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py : move (MAIN l.274, RECETTE l.290) et delete (MAIN l.267, RECETTE l.283) ne traitent que des fichiers via _resolve_file (MAIN l.197, RECETTE l.213). LATEST ajoute _move_folder (l.420-462) et _delete_folder (l.464-484).
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/cadaver_ecm.sh main (rmcol → 404) ; ou /tmp/claude-0/s/497757247712/scratchpad/live/clients/davfs_scenario2.sh main L3-essaiN nolock (étapes S10 et S11 : mv d'un dossier → EIO).
```

#### clients DEF-10 — mineur — défaut

**ECM / MAIN et RECETTE : un dépôt refusé (409) laisse un document vide dans la GED**

- **Lignes touchées.** MAIN, RECETTE. CLARKE : code identique à MAIN, non exécutée. Corrigé sur LATEST.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Chaque fichier de format non admis déposé dans le lecteur (script, fichier sans extension, et par extension tout fichier système non admis qu'un gestionnaire de fichiers y écrirait) crée un document actif sans aucune version, invisible par WebDAV mais présent dans la GED (MAIN #1719, #1720, #1652, #1660 ; RECETTE #384, #385, #511, #518).
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py, put_file : MAIN l.234-240 et RECETTE l.250-256 créent le document puis appellent add_version sans point de sauvegarde ; l'erreur de format est convertie en 409 et la transaction, validée, garde le document. LATEST enveloppe création et première version dans un savepoint (l.294-302).
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/repro.sh main N (cas R6) : curl -u demo.admin:<mot de passe> -T /tmp/claude-0/s/497757247712/scratchpad/live/clients/src/L3-script.sh http://localhost:8171/webdav/aite_ecm/L3-repro-N/L3-refus.sh (409), puis /tmp/claude-0/s/497757247712/scratchpad/live/clients/etat.py main L3-repro-N : document « L3-refus », versions=0.
```

#### clients DEF-11 — majeur — défaut

**Courrier : toute pièce dont le nom contient un caractère hors latin-1 (tiret cadratin, euro) est illisible — connexion coupée sur GET et HEAD**

- **Lignes touchées.** LATEST, MAIN, RECETTE (2 essais chacune). CLARKE : même ligne de code, non exécutée.
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** La pièce est listée mais ne peut être ni ouverte ni copiée, quel que soit le client : curl « (52) Empty reply from server », davfs2 « Input/output error », cadaver « connection was closed by server » (fichier de 0 octet), rclone « EOF » (et, réglages par défaut, relances sans conclure : 84 GET en 2 min 55 s avant interruption). Données de démonstration : 55 pièces sur 130 (42 %) sur LATEST, 55 sur 126 (44 %) sur MAIN, toutes à cause du tiret cadratin ; 0 sur RECETTE (pas de pièce de démonstration concernée). Le serveur journalise 200. La même pièce se lit par le point ECM (vérifié sur un document).
- **Cause.** addons/aite_courrier_webdav/controllers/webdav.py : en-tête ('Content-Disposition', 'attachment; filename=%s') construit avec le nom brut — LATEST l.204, MAIN l.206, RECETTE l.205, CLARKE l.206. werkzeug encode les en-têtes en latin-1 : UnicodeEncodeError dans send_header, la réponse n'est jamais envoyée.
- **Reproduction.**

```
curl -sS -u demo.admin:<mot de passe> -o /dev/null -w '%{http_code}' 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0296/L3-Devis%20%E2%80%94%20pi%C3%A8ce%20avec%20tiret%20cadratin.pdf' → curl: (52) Empty reply from server. Même essai sur 8171 avec COUR-2026-0294 et sur 8173 avec COUR-2026-0002.
```

#### clients DEF-12 — mineur — défaut

**MAIN et RECETTE : mot de passe revérifié à chaque requête, environ 0,4 s par requête**

- **Lignes touchées.** MAIN, RECETTE. CLARKE : même code que MAIN, non exécutée. Corrigé sur LATEST (cache).
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** PROPFIND de la racine : 0,34 à 0,51 s sur MAIN et RECETTE contre 0,025 à 0,029 s sur LATEST (hors première requête : 0,43 s). ls -R par davfs2 : 3 min 2 s pour 393 dossiers et 3 min 45 s pour 521 sur MAIN, 57,8 s pour 143 sur RECETTE, contre 6,2 s pour 232 sur LATEST. Chaque cp davfs2 enchaîne plusieurs requêtes, donc plusieurs secondes.
- **Cause.** request.session.authenticate appelé à chaque requête : MAIN addons/aite_ecm_webdav/controllers/webdav.py l.95 et addons/aite_courrier_webdav/controllers/webdav.py l.103 ; RECETTE l.83 et l.102. LATEST passe par aite_courrier_base/tools/webdav_auth.py (ecm l.103, courrier l.105).
- **Reproduction.**

```
for p in 8172 8171 8173 ; do curl -s -o /dev/null -w '%{http_code} %{time_total}s' -u demo.admin:<mot de passe> -X PROPFIND -H 'Depth: 1' http://localhost:$p/webdav/aite_ecm/ ; echo ; done (répéter 3 fois).
```

#### clients DEF-13 — mineur — restriction voulue

**Formats refusés, noms temporaires, dépôt à la racine du point courrier : refus silencieux pour un utilisateur davfs2**

- **Lignes touchées.** LATEST, MAIN, RECETTE.
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Le serveur refuse comme prévu (ECM : 409 pour .sh et fichier sans extension, 403 pour .tmp et ~$ ; courrier : 409 pour .sh, 403 à la racine). Mais davfs2 envoie en différé : cp rend 0, le fichier disparaît du dossier et se retrouve dans lost+found sans message. L'utilisateur croit avoir déposé. rclone et cadaver affichent l'erreur.
- **Cause.** Côté serveur, refus voulus (put_file des deux modules ; README : fichiers temporaires « ignorés »). Le silence vient de l'envoi différé de davfs2 (delay_upload), qui ne peut plus signaler l'erreur à la commande déjà terminée.
- **Reproduction.**

```
Montage davfs2 LATEST (voir DEF-08), puis : cp /tmp/claude-0/s/497757247712/scratchpad/live/clients/src/L3-script.sh /mnt/l3-latest/L3-essais/ ; echo $? ; sync ; sleep 8 ; ls /mnt/l3-latest/lost+found/ (sans -la : voir DEF-17).
```

#### clients DEF-14 — mineur — non-conformité sans impact connu

**Verrous sans jeton : lockdiscovery sans locktoken, UNLOCK accepté sans jeton, réservation qui survit à la session**

- **Lignes touchées.** ECM : LATEST et RECETTE (sur MAIN, lock par le nom déposé → 404, DEF-06). Courrier : LATEST, MAIN, RECETTE.
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** cadaver : discover affiche « no locks found » alors que le document est réservé ; unlock depuis une autre session réclame un jeton que le serveur n'a jamais publié, puis réussit sans lui. Un lock posé par une session fermée laisse le document réservé (expiration 2 jours) jusqu'à un UNLOCK du même utilisateur. Courrier : LOCK consultatif (200, rien de persisté). Aucune perte constatée ; gêne pour cadaver seulement, davfs2 et rclone ne sont pas gênés.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py, unlock l.351-360 : libère la réservation sans contrôle de jeton. Construction de la réponse lockdiscovery dans controllers/webdav.py : ligne non relevée.
- **Reproduction.**

```
/tmp/claude-0/s/497757247712/scratchpad/live/clients/cadaver_ecm.sh latest (session 1 : lock ; session 2 : discover, unlock) ; /tmp/claude-0/s/497757247712/scratchpad/live/clients/cadaver_cour.sh latest COUR-2026-0296.
```

#### clients DEF-15 — mineur — défaut

**ECM / LATEST : deux PUT simultanés visant le même document → HTTP 500**

- **Lignes touchées.** LATEST (2 fois sur 2). Non essayé sur MAIN ni RECETTE.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** rclone, qui transfère en parallèle, reçoit un 500 quand deux fichiers aboutissent au même document (L3-memo.docx et L3-memo.pdf, voir DEF-01) ; il relance et annonce un succès. Sans DEF-01 les deux dépôts ne viseraient pas le même document ; non observé sur les autres transferts parallèles.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py l.50 (savepoint) et l.60-62 (except Exception → Response 500) : l'erreur PostgreSQL « could not serialize access due to concurrent update » est interceptée par le contrôleur avant le mécanisme de reprise d'Odoo.
- **Reproduction.**

```
cd /tmp/claude-0/s/497757247712/scratchpad/live/clients ; . ./rc_env.sh latest ; rclone copy -v src/paire l3ecm:L3-paireN-rclone ; chercher « PUT … 500 » et « SerializationFailure » dans /tmp/claude-0/s/497757247712/scratchpad/env/server_latest.log.
```

#### clients DEF-16 — info — restriction voulue

**ECM : le fichier déposé est republié sous « RÉFÉRENCE - Titre.ext »**

- **Lignes touchées.** LATEST, MAIN, RECETTE.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Choix de conception documenté. Effets constatés sur les clients : le nom écrit disparaît du dossier après l'envoi (davfs2 : un mv lancé juste après le cp échoue, « No such file or directory ») ; rclone check signale 3 différences pour 2 fichiers ; les outils de synchronisation ne reconnaissent pas leurs fichiers (DEF-04). Les caractères ? : * guillemet < > | deviennent « _ », le titre publié est tronqué à 80 caractères, l'extension passe en minuscules.
- **Cause.** addons/aite_ecm_webdav/models/aite_ecm_webdav.py, _document_filename (nom publié construit à partir de la référence et du titre) ; comportement décrit par le README (titre = nom du fichier sans extension, la référence ne change jamais).
- **Reproduction.**

```
Montage davfs2 LATEST (voir DEF-08), puis : cp /tmp/claude-0/s/497757247712/scratchpad/live/clients/src/L3-note.txt /mnt/l3-latest/L3-essais/L3-n.txt ; sync ; sleep 8 ; ls /mnt/l3-latest/L3-essais/ (le fichier s'appelle « DOC-… - L3-n.txt »).
```

#### clients DEF-17 — info — limite du banc

**Limites du banc : davfs2 (buf_size, plantage sur lost+found) et LibreOffice sans accès distant**

- **Lignes touchées.** sans objet (poste d'essai)
- **Point d'entrée.** n/a
- **Effet pour l'utilisateur.** (1) davfs2 1.7.0 sur noyau 6.18 : ls rend EINVAL avec le buf_size par défaut (16) ; tous les montages ont été faits avec buf_size 256, dir_refresh 5 et delay_upload 1, valeurs non standard. (2) ls -la sur lost+found fait planter le démon mount.davfs (segfault dans libneon), 2 fois sur 2. (3) LibreOffice : fournisseurs de contenu http/WebDAV retirés de l'image ; l'ouverture par URL n'a pas pu être essayée et la protection n'a pas été contournée. Aucun de ces trois points ne vient des serveurs testés.
- **Cause.** non recherchée (clients et image du banc) ; pour LibreOffice : /usr/lib/libreoffice/share/registry/no-remote-content-providers.xcd.
- **Reproduction.**

```
mount -t davfs http://localhost:8172/webdav/aite_ecm /mnt/l3-latest -o conf=/tmp/claude-0/s/497757247712/scratchpad/live/clients/davfs2-latest.conf ; déposer un .sh (refusé) ; ls -la /mnt/l3-latest/lost+found/ ; dmesg | tail (segfault mount.davfs).
```

**Non fait dans cette campagne**

- LibreOffice : ouverture d'un .docx par URL WebDAV et conversion en PDF — non testable sur ce banc (fournisseurs http/WebDAV retirés de l'image, non contourné). Seul le passage par le montage davfs2 a été essayé, en mode headless (--convert-to) ; aucune session interactive (Fichier > Enregistrer avec fichier de verrou réel).
- LibreOffice à travers davfs2 : essais faits sur LATEST seulement ; l'échec du premier enregistrement sur un document existant (1 sur 2) n'a pas été expliqué.
- CLARKE : aucune requête exécutée (pas de serveur). Les mentions CLARKE reposent sur la seule comparaison de code : aite_ecm_webdav identique à MAIN, même ligne Content-Disposition dans aite_courrier_webdav.
- GNOME Fichiers / gio (davs://), cité par le README §4.3 : non essayé, gvfs n'est pas installé sur le poste et ce client ne faisait pas partie de la mission. Explorateur Windows, Word, Finder macOS : hors de ce poste.
- davfs2 sur MAIN et RECETTE : la suppression de dossier (rmdir, rm -r) n'a pas été exercée valablement par davfs2 (le script visait le nom renommé, qui n'existait pas puisque le renommage avait échoué) ; le 404 sur suppression de dossier est établi par cadaver (rmcol) et rclone (rmdir, purge).
- rclone deletefile sur MAIN et RECETTE : non exécuté valablement (nom de fichier vide après l'échec des étapes précédentes du script).
- cadaver sur MAIN : opérations par le nom publié (« DOC-… - nom ») non essayées avec cadaver ; le script emploie le nom que le client vient de déposer. Ces opérations par nom publié ont été vérifiées avec davfs2 sans verrous.
- rclone copy avec réglages par défaut sur la pièce au tiret cadratin : interrompu par moi après 84 GET (2 min 55 s) pour ne pas remplir le journal partagé de traces d'erreur ; la durée totale avant abandon par rclone n'a pas été mesurée.
- Dossier contenant un .docx et un .pdf de même nom : essais par clients réels (davfs2, rclone, LibreOffice) faits sur LATEST seulement ; MAIN et RECETTE couverts par les rejeux curl R7 et R8. Le 500 sur PUT simultanés n'a pas été recherché sur MAIN ni RECETTE.
- Course entre deux MKCOL sur LATEST : constatée 4 fois sur 5 avec rclone, non isolée par deux requêtes curl simultanées.
- Tous les essais ont été faits avec demo.admin (tous les groupes AITE) : droits par dossier, comptes restreints, documents réservés par un autre utilisateur, HTTPS et rafales d'échecs d'authentification n'ont pas été essayés.
- Aucune instance privée n'a été démarrée (rien à arrêter, aucune base dav_l3_*). Aucun nettoyage des objets créés : dossiers, documents et pièces préfixés L3- laissés sur les trois serveurs, y compris les doublons produits par rclone (MAIN : 44 dossiers et 39 documents ; RECETTE : 5 dossiers « L3-rclone » et 4 « L3-rclone-sync »), les documents vides de MAIN et RECETTE, et mes trois courriers (LATEST COUR-2026-0296, MAIN COUR-2026-0294, RECETTE COUR-2026-0002).
- Modifications du poste laissées en place : bloc « poste L3 » ajouté à /etc/davfs2/secrets, répertoires /mnt/l3-* créés, paquet rsync installé par apt. Aucun fichier des dépôts de code modifié, aucune écriture SQL.

### 3.4 Séquences Windows, Office et macOS émulées

Portée et limite : ce sont des ÉMULATIONS (requêtes http.client aux en-têtes exacts des clients, puis curl), pas des essais sur poste. Les séquences viennent du protocole, des documents du dépôt et de résumés de moteur de recherche ; les pages de référence (sabre.io, un forum) n'ont pas pu être ouvertes (hôtes hors du réseau autorisé de la session). Tout ce qui dépend de la réaction d'un vrai Windows, Office ou Mac est classé « limite du banc ».
Volume : 2 631 requêtes valides en 39 jeux (LATEST 955, MAIN 835, RECETTE 841), aucun 5xx, aucun 401 inattendu, aucun mot de passe erroné envoyé. Chaque défaut a été rejoué au moins deux fois par le script, puis une troisième fois au curl (repro.sh) sur les trois lignes.
LATEST : W2, W4, Word en écriture directe et « Enregistrer sous » OK ; W1, W3, W5, O2, M1 et dépôt courrier PARTIEL ; KO pour l'enregistrement par fichier temporaire, la concurrence côté courrier et les noms accentués en forme décomposée.
MAIN : KO sur W3, W4, W5, « Enregistrer sous » et M1. Première requête fautive du copier-coller : LOCK → 404 juste après le PUT (#0069), le nom donné par le client n'étant pas retrouvé. HEAD annonce 0 octet ; 19 entrées sur 19 de la racine ECM sans date.
RECETTE : le dépôt et Word en écriture directe passent, mais W4 est KO (LOCK sur nom libre 404, dossiers ni renommables ni supprimables), les collections ne sont pas datées (20 sur 20), des documents fantômes restent après un refus, et un défaut lui est propre : l'ancien nom d'un fichier renommé absorbe un nouveau fichier.
Apport mesuré des 54 commits (LATEST contre MAIN) : verrou sur nom libre, nom du client retrouvé, renommage, déplacement et suppression de dossiers, MKCOL en double refusé (405), collections datées, HEAD à la bonne taille, plus de document fantôme, et 0,021 s par PROPFIND contre 0,42 s (jeu complet de 300 requêtes : 24 s contre 153 s).
Question décisive (Word). En écriture directe LOCK / GET / PUT / UNLOCK : MÊME enregistrement GED avec une version de plus, sur les trois lignes (réservation posée puis levée ; audit « webdav » relevé sur LATEST). Par fichier temporaire aux noms réels de Word (~WRD….tmp, ~$…) : le premier PUT est refusé (403) sur les trois lignes, rien n'est enregistré, le document est inchangé — le README de LATEST affirme le contraire. Avec des noms que le filtre laisse passer : l'original part à la corbeille avec son historique et un document SANS historique le remplace.
La voie que prend le Word réel n'est pas décidable ici ; le projet a constaté (F14) que Word 2311 et suivants convertit le chemin en URL et écrit directement, et que l'invite Basic y est bloquée par défaut.
Défauts communs aux trois lignes (ECM) : tout nom « DOC-n - … » désigne le document n (la copie dans le même dossier devient une version de l'original, PROPFIND 207 sur des noms jamais créés) ; MOVE ignore Overwrite ; délai de verrou annoncé sans rapport avec la réservation de 48 h ; un manager peut renommer et supprimer un document verrouillé par un autre.
LATEST et RECETTE : un fichier de même titre et d'autre extension (PDF exporté à côté du .docx) écrase le premier comme nouvelle version ; le .docx disparaît du listage.
Courrier (trois lignes) : verrou consultatif — B obtient 200 pendant le verrou de A et les deux écritures passent ; ~$nom et ._nom deviennent des pièces ; homonymes après MOVE ; DELETE définitif (voulu et documenté).
Mac : le PUT chunked avec X-Expected-Entity-Length est enregistré en entier (963 octets et 3 Mo), mais aucun nom accentué en forme décomposée n'est reconnu (4 dossiers de démonstration sur 4 en 404), sur les trois lignes.
Branches : RECETTE porte 5 commits absents de LATEST et de MAIN (dont le refus 415 des PUT annoncés comme formulaires, que LATEST et MAIN enregistrent vides) ; LATEST en porte 74 absents de RECETTE. CLARKE (sans serveur) ne diffère de MAIN que par des tests et des documents.
Mode UNC (8254f1f, présent sur LATEST seulement) : chemins correctement formés (@port, @SSL, @SSL@8443, racine imposée), vérifié sur instance privée ; le document F14 du projet le déconseille désormais pour Office.
Incident de banc : à 06:53 UTC, PostgreSQL a atteint ses 100 connexions pendant que je rejouais MAIN et RECETTE en parallèle (156 et 164 échecs de connexion journalisés) ; Odoo répond alors par un 404 générique. Ces jeux sont écartés et rejoués en séquentiel ; d'autres agents ont pu recevoir des 404 pendant cette minute.
Ménage : instance privée (pid 23060, port 8330) arrêtée, port libre ; base dav_l4_latest laissée en place (pas d'écriture SQL). Les objets L4- restent sur les trois serveurs ; aucune donnée de démonstration, aucun paramètre partagé, aucun fichier de dépôt n'a été modifié.

Contrôles : 20 PARTIEL, 17 KO, 9 OK, 2 NON TESTABLE (total 48).

#### windows D01 — mineur — défaut

**Dépôt en deux temps (PUT vide puis PUT du contenu) : première version de 0 octet et faux avertissements « contenu identique »**

- **Lignes touchées.** ECM : LATEST, RECETTE (sur MAIN le PUT vide devient un document à part, voir D16). Courrier : MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Chaque fichier déposé par la séquence PUT 0 octet → LOCK → PUT (copie depuis l'Explorateur, Finder) garde une v1 vide : deux versions pour un seul dépôt, et le fil du document reçoit « ⚠ Contenu identique détecté dans : … » qui liste les références de tous les autres documents ayant une version vide (14 références pour un seul dépôt en LATEST-r3). Avec LOCK d'abord sur le nom libre, il n'y a qu'une version. Suppose que le client réel envoie bien un PUT vide en premier : rapporté pour Windows et pour le Finder, à confirmer sur poste.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:269-300 (put_file crée document et version même pour un corps vide) ; /home/user/wt/latest/addons/aite_ecm_document/models/aite_ecm_document.py:441-446 (doublons cherchés par SHA-256 en sudo, corps vide compris) ; courrier : /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:216-247
- **Reproduction.**

```
D=/tmp/claude-0/s/497757247712/scratchpad/live/windows; bash $D/repro/repro.sh http://localhost:8172 dav_latest   (bloc D01 puis « État GED ») ; ou : E=http://localhost:8172/webdav/aite_ecm/L4-essai; A=demo.agent1:<mot de passe>; curl -u demo.manager1:<mot de passe> -X MKCOL $E; printf v1 > v1.txt; curl -u $A -X PUT -H 'Content-Length: 0' $E/L4-a.txt; curl -u $A -T v1.txt $E/L4-a.txt; /home/user/odoo-venv/bin/python $D/repro/ged.py http://localhost:8172 dav_latest dossier L4-essai   (→ v1=0o puis v2)
```

#### windows D02 — majeur — défaut

**Même titre, autre extension : le second fichier devient une version du premier (repli sur le titre sans l'extension)**

- **Lignes touchées.** LATEST, RECETTE (pas MAIN, qui crée deux documents distincts)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Exporter « Rapport.pdf » à côté de « Rapport.docx » : le PROPFIND du .pdf jamais créé répond 207, le PUT 204. Il n'y a qu'un document GED, dont la dernière version est le PDF ; le lecteur réseau n'affiche plus que « DOC-n - Rapport.pdf » (le .docx disparaît du listage et ne subsiste que dans l'historique) et l'ancien nom « Rapport.docx » sert des octets PDF. Geste courant, aucun message d'erreur.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:163-168 (repli « titre seul », extension ignorée) ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:129-133
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc D02) ; ou : E=http://localhost:8172/webdav/aite_ecm/L4-essai; A=demo.agent1:<mot de passe>; curl -u demo.manager1:<mot de passe> -X MKCOL $E; printf v1 > v1.txt; printf '%%PDF-1.4' > p.pdf; curl -u $A -T v1.txt $E/L4-j.txt; curl -u $A -X PROPFIND -H 'Depth: 0' -o /dev/null -w '%{http_code}' $E/L4-j.pdf   (207) ; curl -u $A -T p.pdf -o /dev/null -w '%{http_code}' $E/L4-j.pdf   (204) ; curl -u $A $E/L4-j.txt   (rend %PDF-1.4)
```

#### windows D03 — majeur — défaut

**Tout nom commençant par « DOC-n - » désigne le document n : la copie dans le même dossier n'est pas une copie**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Copier-coller dans le même dossier (lecture puis PUT de « DOC-n - titre - Copie.ext ») → 204 : aucun nouveau document, l'original reçoit une version de plus. Le serveur répond 207 au PROPFIND de « - Copie », « - Copie (2) », « - Copie (3) » et de n'importe quelle fin de nom : l'Explorateur ne peut pas trouver de nom libre (sa réaction réelle n'est pas mesurable ici). « Enregistrer sous » en gardant le préfixe et en changeant la fin du nom écrit dans l'original. Une copie vers un autre dossier prend le titre « DOC-n - titre » et s'expose avec deux références. Repli voulu par le code (commentaire), effets de bord non maîtrisés.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:157-162 ; /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:115-124 ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:138-139
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc D03 : PUT L4-bilan.txt, relevé de la référence, PROPFIND de « <REF> - n importe quoi.pdf » → 207, PUT de « <REF> - L4-bilan - Copie.txt » → 204, puis « État GED » : L4-bilan a 2 versions et aucune copie) ; même commande avec http://localhost:8171 dav_main et http://localhost:8173 dav_recette
```

#### windows D04 — mineur — défaut

**MOVE ignore l'en-tête Overwrite et l'existence de la destination (toujours 201)**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Renommer ou déplacer un fichier sur un nom déjà pris ne remplace rien et ne refuse rien : avec Overwrite: F comme avec Overwrite: T la réponse est 201, le document déplacé prend le titre « DOC-x - nom » et la cible reste intacte (3 documents actifs, dont 2 de même titre). Après le « remplacer ? » de l'Explorateur, le remplacement attendu n'a donc pas lieu.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:255-260 (Overwrite jamais lu, 201 fixe) ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:372-398 (aucun contrôle de la destination ; seule la référence du document déplacé est retirée du titre)
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc D04 : deux MOVE vers le nom exposé de L4-dst, Overwrite: F puis T → 201 et 201 ; « État GED » : deux documents « DOC-x - L4-dst » et L4-dst intact)
```

#### windows D05 — majeur — défaut

**Enregistrement par fichier temporaire refusé (~WRDxxxx.tmp, ~$nom, MOVE vers .tmp) alors que le README affirme que le schéma est reconnu**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Un client qui enregistre par temporaire puis renommage échoue dès le premier PUT (403) : pas d'enregistrement, document GED inchangé (même enregistrement, mêmes versions, ancien contenu). Cette voie est rapportée pour Word via un chemin de fichiers et pour Office pour Mac sur un volume monté ; le projet a constaté que Word 2311 et suivants sous Windows écrit directement. Le README promet « la version est créée sur le bon document ». La réaction réelle de Word à ce 403 (erreur d'autorisation, ou repli sur l'écriture directe) est une limite du banc.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:277-278 (PUT) et :382-383 (MOVE) ; promesse : /home/user/wt/latest/addons/aite_ecm_webdav/README.md:247-249 ; déjà connu du projet (F1) : /home/user/wt/latest/docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md:46-52
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc D05) ; ou : E=http://localhost:8172/webdav/aite_ecm/L4-essai; curl -u demo.manager1:<mot de passe> -X MKCOL $E; curl -u demo.agent1:<mot de passe> -X PUT -H 'Content-Length: 0' -o /dev/null -w '%{http_code}' $E/~WRD0001.tmp   (403)
```

#### windows D06 — majeur — défaut

**Enregistrement sûr avec des noms non filtrés : l'original part à la corbeille avec son historique, un document sans historique le remplace**

- **Lignes touchées.** LATEST, RECETTE ; MAIN aussi lorsque le client emploie les noms exposés (avec ses propres noms, le second MOVE échoue en 404 et laisse deux documents aux noms temporaires)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Séquence PUT d'un temporaire à extension autorisée → MOVE original → sauvegarde → MOVE temporaire → nom d'origine → DELETE sauvegarde : toutes les réponses sont 201 ou 204 et le contenu servi est le bon, mais en GED l'enregistrement d'origine (référence, versions, audit) est à la corbeille sous « nom.sauvegarde » et un nouvel enregistrement à une seule version, titré « DOC-<ancienne réf> - nom », prend sa place. C'est la réponse « document sans historique » à la question décisive, pour tout logiciel qui enregistre ainsi avec d'autres noms que ~$, .~lock, ._ et .tmp. Quels logiciels réels le font : non établi ici.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:372-398 (move : ni destination existante ni schéma temporaire → original) et :362-370 (delete) ; schéma non reconnu, cf. F1 /home/user/wt/latest/docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md:46-52
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc D06 puis « État GED » : « L4-note.sauvegarde » en CORBEILLE, « DOC-… - L4-note » actif avec 1 version) ; même commande avec http://localhost:8173 dav_recette et http://localhost:8171 dav_main
```

#### windows D07 — mineur — défaut

**Verrou ECM : délai annoncé sans rapport avec la durée réelle (réservation de 48 h) et verrou porté par le compte, pas par le jeton**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Le serveur renvoie le délai demandé par le client (Second-5, Second-3600) mais la réservation dure aite_ecm.checkout_hours (48 h par défaut ; réglée à 1, l'échéance passe à +1 h et l'annonce reste Second-3600) : après un plantage de Word sans UNLOCK, les collègues restent en 423 jusqu'à l'échéance ou une libération manuelle. Le verrou suit le compte : PUT sans jeton accepté (204), second LOCK du même compte → 200 avec un nouveau jeton (deux postes d'un même compte se croient chacun exclusifs), rafraîchissement = nouveau jeton.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:265-281 (jeton uuid4 neuf à chaque appel l.269, Timeout du client recopié l.270) et :240-245 (en-tête If jamais lu) ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:310-336
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc D07 : LOCK de demo.agent1 avec Timeout: Second-5, attente 7 s, LOCK de demo.agent2 → 423, PUT de demo.agent1 sans jeton → 204, second LOCK de demo.agent1 → 200 et autre jeton)
```

#### windows D08 — mineur — défaut

**Un manager renomme et met à la corbeille un document verrouillé par un autre ; l'enregistrement suivant du détenteur crée un document neuf**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Pour le manager, LOCK et PUT sont refusés (423) mais MOVE (201) et DELETE (204) passent sur le document qu'un agent tient ouvert. Le PUT suivant de l'agent, avec son jeton valide, répond 201 et crée « DOC-<réf> - titre » à une seule version, l'original restant à la corbeille, toujours réservé par l'agent ; aucune erreur n'est signalée. Le passe-droit du manager est voulu par le modèle ; sa conséquence sur l'enregistrement en cours ne l'est pas.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_document/models/aite_ecm_document.py:302-307 et :346-347 (le manager passe outre une réservation), :559-562 (action_trash) ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:269-300 (PUT sur un nom dont le document est à la corbeille → création)
- **Reproduction.**

```
D=/tmp/claude-0/s/497757247712/scratchpad/live/windows; /home/user/odoo-venv/bin/python $D/probe_o2bis.py http://localhost:8172 LATEST --tag rejeu   (résultat dans $D/traces/LATEST-rejeu/O2bis.txt) ; ou bash $D/repro/repro.sh http://localhost:8172 dav_latest   (bloc D08)
```

#### windows D09 — majeur — défaut

**Courrier : verrou consultatif, le dernier écrit gagne**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** A verrouille une pièce (200), B la verrouille aussi (200, autre jeton), B enregistre (204) puis A (204) : la version de B est recouverte sans alerte. Deux agents qui ouvrent la même pièce dans Word se croient chacun protégés. Limite connue et documentée par le projet (F2, verrou décrit comme « consultatif »), non corrigée sur aucune ligne.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:266-280 (jeton émis sans être conservé, toujours 200) et :242-245 (en-tête If non lu) ; /home/user/wt/latest/docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md:54-60 ; /home/user/wt/latest/docs/DEPLOIEMENT_WEBDAV_WINDOWS.md:65
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc « Courrier » : crée un courrier L4-repro, LOCK de demo.agent1 → 200, LOCK de demo.agent2 → 200, PUT de demo.agent2 → 204, PUT de demo.agent1 → 204 ; 3 versions)
```

#### windows D10 — mineur — défaut

**Courrier : les fichiers techniques (~$nom, ._nom) deviennent des pièces et le MOVE vers un nom temporaire est accepté**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Le fichier propriétaire de Word et le fichier AppleDouble du Finder sont acceptés (201) et deviennent des pièces du courrier, visibles de tous et recopiées dans l'arborescence ECM (« Courrier/2026/COUR-… » liste « DOC-n - ~WRL0002.docx » et « DOC-n - _L4-finder.docx »). Le MOVE d'une pièce vers « ~WRL0002.tmp » est accepté (201) et la renomme « ~WRL0002 », alors que le PUT du temporaire est refusé (409) : une danse jouée jusqu'au bout laisse la pièce sous ce nom (GET du nom d'origine → 404). Un client réel s'arrêterait probablement au 409 ; non vérifiable ici.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:216-247 (aucun filtre de nom au PUT) et :271-290 (aucun filtre au MOVE)
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc « Courrier » : PUT de ~$-piece.pdf → 201, PUT de ._L4-piece.pdf → 201, puis liste des pièces) ; danse complète : /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/windows/win_replay.py http://localhost:8172 LATEST --only C --tag rejeu
```

#### windows D11 — mineur — défaut

**Courrier : deux pièces de même nom après un MOVE, dont une masquée**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Un MOVE vers un nom déjà pris répond 201 même avec Overwrite: F : le listage montre deux fichiers de même nom, GET n'en sert qu'un, et après la suppression de celui-ci le même nom rend l'autre (200). L'utilisateur peut modifier ou supprimer la mauvaise pièce. La recherche ignore la casse côté courrier. Connu du projet (F4).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:271-290 (aucun contrôle d'unicité au renommage) et :115-120 (premier homonyme retenu, casse ignorée)
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8172 dav_latest   (bloc « Courrier » : PUT de L4-un.pdf et L4-deux.pdf, MOVE de L4-un.pdf vers L4-deux.pdf avec Overwrite: F → 201, listage à deux L4-deux.pdf, DELETE → 204, GET → 200)
```

#### windows D12 — majeur — défaut

**Aucune normalisation Unicode des noms : la forme décomposée (NFD) du client macOS n'est pas reconnue**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** En forme décomposée, les 4 dossiers de démonstration accentués essayés répondent 404 (207 en forme composée) ; le dépôt dans un dossier accentué échoue (404) ; un fichier créé avec un nom décomposé garde un titre décomposé : introuvable sous son nom depuis Windows (404) et par la recherche Odoo (0 résultat pour « Résumé ») ; idem pour une pièce de courrier. Majeur pour les postes Mac si le Finder envoie bien du NFD, ce que rapporte la littérature et qui reste à confirmer sur un Mac réel.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:95-111 (comparaison exacte des segments de chemin) et :152-168 ; aucun appel à unicodedata.normalize dans aite_ecm_webdav ni dans aite_courrier_webdav, sur les trois lignes
- **Reproduction.**

```
A=demo.agent1:<mot de passe>; curl -u $A -X PROPFIND -H 'Depth: 0' -o /dev/null -w '%{http_code}' 'http://localhost:8172/webdav/aite_ecm/Qualite%CC%81%20et%20proce%CC%81dures'   (404) ; curl -u $A -X PROPFIND -H 'Depth: 0' -o /dev/null -w '%{http_code}' 'http://localhost:8172/webdav/aite_ecm/Qualit%C3%A9%20et%20proc%C3%A9dures'   (207) ; jeu complet : /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/windows/probe_extra.py http://localhost:8172 LATEST --only X3 --tag rejeu
```

#### windows D13 — mineur — défaut

**Dossier créé avec un point initial, exposé ensuite sous un autre nom**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** MKCOL de « .L4-point » → 201, mais le PROPFIND de ce nom → 404 et le dossier apparaît sous « L4-point ». Un client qui crée un dossier technique à point initial ne le retrouve pas et laisse un dossier visible ; ne concerne que les comptes autorisés à créer des dossiers (managers). Quels clients réels le font : non établi.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:68 (sanitize retire points et espaces en bord de nom) contre :400-418 (mkcol enregistre le nom brut)
- **Reproduction.**

```
E=http://localhost:8172/webdav/aite_ecm/L4-essai; M=demo.manager1:<mot de passe>; curl -u $M -X MKCOL $E; curl -u $M -X MKCOL -o /dev/null -w '%{http_code}' $E/.L4-point   (201) ; curl -u $M -X PROPFIND -H 'Depth: 0' -o /dev/null -w '%{http_code}' $E/.L4-point   (404) ; curl -u $M -X PROPFIND -H 'Depth: 0' -o /dev/null -w '%{http_code}' $E/L4-point   (207)
```

#### windows D14 — mineur — défaut

**PROPPATCH accusé (207) mais dates Win32 non conservées**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** La date de modification affichée est celle du dépôt, pas celle du fichier d'origine (Win32LastModifiedTime posé au 14/12/2026, getlastmodified rendu au 27/12/2026) : tri par date faussé dans l'Explorateur. L'effet sur des outils de synchronisation par date n'a pas été essayé.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:195-203 (207 renvoyé sans rien enregistrer) ; /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:284
- **Reproduction.**

```
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/windows/win_replay.py http://localhost:8172 LATEST --only W3 --tag rejeu   (contrôle « date de modification = Win32LastModifiedTime posé par PROPPATCH » dans /tmp/claude-0/s/497757247712/scratchpad/live/windows/traces/LATEST-rejeu/W3.txt)
```

#### windows D15 — info — non-conformité sans impact connu

**Écarts à la RFC 4918 sans effet constaté : codes sous verrou, Range, requêtes conditionnelles, quota, casse**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucun effet établi. Sous verrou, MOVE et DELETE d'un tiers sont refusés en 403 au lieu de 423 (le document reste protégé ; seul le libellé affiché par le client peut différer), UNLOCK par un non-détenteur répond 204 sans libérer, PROPPATCH d'un tiers répond 207, lockdiscovery ne rend pas le propriétaire. Range → 200 avec le corps entier et sans Accept-Ranges ; If-None-Match → 200 ; aucune propriété de quota ; côté courrier, GET sans ETag et avec Content-Disposition: attachment ; l'ECM distingue la casse, le courrier non.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:362-398 (erreurs du modèle converties en 403) ; /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:282 (UNLOCK toujours 204), :204-222 (GET sans Range ni If-None-Match) ; /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:196-208
- **Reproduction.**

```
D=/tmp/claude-0/s/497757247712/scratchpad/live/windows; /home/user/odoo-venv/bin/python $D/win_replay.py http://localhost:8172 LATEST --only O2,M1,C --tag rejeu   (traces dans $D/traces/LATEST-rejeu/)
```

#### windows D16 — bloquant — défaut

**MAIN : le nom donné par le client n'est pas retrouvé — copie en échec, doublons et documents de 0 octet**

- **Lignes touchées.** MAIN (corrigé sur LATEST et sur RECETTE)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après le PUT de « nom.ext » (201), LOCK, PROPFIND, GET et MOVE de ce même nom répondent 404 : c'est la première requête fautive du copier-coller (#0069) et du dépôt Finder (#0256). Si le client s'arrête là, il reste un document de 0 octet ; s'il poursuit, chaque PUT crée un document de plus (2 puis 3 « L4-copie »). Le dépôt d'un fichier depuis l'Explorateur ou le Finder n'aboutit donc pas proprement sur cette ligne.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:115-124 (recherche par nom exposé ou par référence seulement, pas par titre) ; :197 (_resolve_file) ; :247 (lock)
- **Reproduction.**

```
E=http://localhost:8171/webdav/aite_ecm/L4-essai; A=demo.agent1:<mot de passe>; curl -u demo.manager1:<mot de passe> -X MKCOL $E; printf v1 > v1.txt; curl -u $A -T v1.txt -o /dev/null -w '%{http_code}' $E/L4-n.txt   (201) ; curl -u $A -X PROPFIND -H 'Depth: 0' -o /dev/null -w '%{http_code}' $E/L4-n.txt   (404 sur MAIN ; 207 sur les ports 8172 et 8173) ; séquence complète : bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8171 dav_main   (bloc D01)
```

#### windows D17 — majeur — défaut

**MAIN et RECETTE : LOCK sur un nom encore libre → 404**

- **Lignes touchées.** MAIN, RECETTE (corrigé sur LATEST : 201)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Les gestes qui verrouillent le nom avant d'écrire échouent à leur première requête critique : « Nouveau > Document texte » de l'Explorateur (MAIN #0106, RECETTE #0109) et « Enregistrer sous » de Word (MAIN #0193, RECETTE #0196).
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:247-259 (lock passe par _resolve_file l.197, qui exige un document) ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:263-275
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8171 dav_main   (bloc « Lignes MAIN / RECETTE » : LOCK de L4-libre.txt → 404 ; 201 avec http://localhost:8172 dav_latest) ; même commande avec http://localhost:8173 dav_recette
```

#### windows D18 — majeur — défaut

**MAIN et RECETTE : dossiers ni renommables, ni déplaçables, ni supprimables ; MKCOL en double accepté**

- **Lignes touchées.** MAIN, RECETTE (corrigé sur LATEST)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** MOVE et DELETE d'un dossier répondent 404 : un « Nouveau dossier » créé depuis l'Explorateur garde ce nom (le renommage qui suit échoue) et ne peut être ni rangé ni supprimé depuis le lecteur. Un second MKCOL du même nom répond 201 : deux dossiers homonymes dans le même parent.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:267-297 (delete et move ne traitent que les fichiers) et :299-310 (mkcol sans contrôle d'homonyme) ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:283-313 et :315
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8171 dav_main   (bloc « Lignes MAIN / RECETTE » : MKCOL de L4-dossier deux fois → 201 et 201, MOVE du dossier → 404, DELETE de L4-vide → 404) ; même commande avec http://localhost:8173 dav_recette
```

#### windows D19 — bloquant — défaut

**MAIN et RECETTE : aucune collection ECM ne porte getlastmodified**

- **Lignes touchées.** MAIN, RECETTE (corrigé sur LATEST)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Mesuré ici : 19 entrées sur 19 (MAIN) et 20 sur 20 (RECETTE) de la racine sans date, sous-dossiers de même. La gravité vient du CHANGELOG 18.0.2.1.4 du projet, qui rapporte que le client WebDAV de Windows refuse d'ouvrir une collection sans cette date (racine et dossiers déclarés inaccessibles). Cet effet côté poste n'a pas pu être rejoué ici : si le constat du projet tient, le lecteur ECM est inutilisable depuis l'Explorateur sur ces deux lignes.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:145-155 (date servie pour les seuls documents) ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:161 ; constat du projet : /home/user/wt/latest/addons/CHANGELOG.md:400-412
- **Reproduction.**

```
curl -s -u demo.agent1:<mot de passe> -X PROPFIND -H 'Depth: 1' http://localhost:8171/webdav/aite_ecm/ | grep -o '<D:getlastmodified>' | wc -l   (0 sur MAIN ; idem avec le port 8173 ; égal au nombre d'entrées avec le port 8172)
```

#### windows D20 — majeur — défaut

**MAIN : HEAD annonce Content-Length: 0**

- **Lignes touchées.** MAIN (corrigé sur LATEST et sur RECETTE)
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** HEAD annonce 0 octet alors que GET rend 67, 71 et 11 600 octets (ECM) ou 922 octets (courrier). D'après le CHANGELOG 18.0.2.1.8 du projet, Word, qui interroge la taille avant de charger, s'ouvre alors sur une fenêtre vide sans message ; effet non rejouable ici.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:211-214 (set_data(b'') remet Content-Length à 0) ; /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:212 ; constat du projet : /home/user/wt/latest/addons/CHANGELOG.md:326-337
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8171 dav_main   (bloc « Lignes MAIN / RECETTE », ligne « HEAD … : Content-Length=0 ; GET : 21 octets »)
```

#### windows D21 — mineur — défaut

**MAIN et RECETTE : un fichier refusé pour son format laisse un document fantôme sans version**

- **Lignes touchées.** MAIN, RECETTE (corrigé sur LATEST)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Le PUT de Thumbs.db, desktop.ini, .DS_Store, d'un temporaire sans extension ou d'un .exe est refusé (409), mais un document sans version reste en GED (titres « Thumbs », « desktop », titre vide, « L4-fantome »…), invisible du lecteur réseau et visible dans Odoo : 5 fantômes pour 10 noms techniques essayés. Pollution à chaque passage d'un client qui écrit ces fichiers ; la fréquence réelle dépend des postes.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:213-245 (création du document puis add_version, sans savepoint) ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:229-261 ; correctif LATEST : /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:293-300
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8171 dav_main   (bloc « Lignes MAIN / RECETTE » : PUT de Thumbs.db et de .DS_Store → 409, puis « État GED » : deux documents « AUCUNE (document fantôme) ») ; même commande avec http://localhost:8173 dav_recette
```

#### windows D22 — mineur — défaut

**MAIN et RECETTE : mot de passe revérifié à chaque requête, 0,42 s par requête contre 0,02 s**

- **Lignes touchées.** MAIN, RECETTE (cache d'authentification sur LATEST)
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** PROPFIND Depth 0, médiane de 5 mesures : 0,42 s (MAIN) et 0,41 s (RECETTE) contre 0,021 s (LATEST). Le même jeu de 300 requêtes prend 153 s et 132 s contre 24 s. Navigation et copies sont ralenties d'autant (une copie de fichier = 6 requêtes). Mesures prises sur un banc partagé et chargé.
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:82 (_authenticate vérifie le mot de passe à chaque requête) ; /home/user/AITE-COURRIER/addons/aite_ecm_webdav/controllers/webdav.py:70 ; cache de LATEST : /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py
- **Reproduction.**

```
for i in 1 2 3 4 5; do curl -s -o /dev/null -w '%{time_total}\n' -u demo.agent1:<mot de passe> -X PROPFIND -H 'Depth: 0' http://localhost:8171/webdav/aite_ecm/; done   (puis avec les ports 8172 et 8173)
```

#### windows D23 — majeur — défaut

**RECETTE : l'ancien nom d'un fichier renommé désigne encore le document et absorbe un nouveau fichier**

- **Lignes touchées.** RECETTE seulement
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Après le renommage alpha → beta, le PROPFIND de l'ancien nom répond encore 207, et un NOUVEAU fichier déposé sous l'ancien nom répond 204 : il devient la v2 de « L4-beta », aucun document ne porte le nom attendu. Geste courant : renommer l'ancienne version puis déposer la nouvelle sous le nom d'origine.
- **Cause.** /home/user/AITE-COURRIER/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:134-137 (troisième clé de recherche : nom réel du fichier de la dernière version)
- **Reproduction.**

```
bash /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/repro.sh http://localhost:8173 dav_recette   (fin du bloc « Lignes MAIN / RECETTE » : PUT de L4-alpha.txt, MOVE vers L4-beta.txt, PROPFIND de L4-alpha.txt → 207, PUT de L4-alpha.txt → 204 ; « État GED » : L4-beta a 2 versions)
```

#### windows D24 — mineur — défaut

**LATEST et MAIN : un PUT annoncé comme formulaire est enregistré vide, sans erreur**

- **Lignes touchées.** LATEST, MAIN (RECETTE refuse en 415 : son correctif n'a pas été reporté)
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** Avec Content-Type multipart/form-data (tout fichier) ou application/x-www-form-urlencoded (fichier texte), la réponse est 201 et la version fait 0 octet. Aucun des trois clients de la mission n'annonce un formulaire, à ma connaissance : cela vise des scripts et des intégrations (curl -d, bibliothèques HTTP). Montre surtout que RECETTE porte 5 commits absents de LATEST et de MAIN.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:240-241 et /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:216-217 (get_data() vide après analyse du formulaire, sans contrôle) ; garde-fou de RECETTE : /home/user/AITE-COURRIER/addons/aite_ecm_webdav/controllers/webdav.py:96-115 (commit cd2cfc8)
- **Reproduction.**

```
E=http://localhost:8172/webdav/aite_ecm/L4-essai; curl -u demo.manager1:<mot de passe> -X MKCOL $E; printf v1 > v1.txt; curl -u demo.agent1:<mot de passe> -X PUT -H 'Content-Type: multipart/form-data; boundary=L4' --data-binary @v1.txt -o /dev/null -w '%{http_code}' $E/L4-m.txt   (201 sur les ports 8172 et 8171, 415 sur le port 8173) ; /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/windows/repro/ged.py http://localhost:8172 dav_latest dossier L4-essai   (→ v1=0o)
```

#### windows D25 — info — limite du banc

**Montage réel : niveaux « / » et « /webdav » hors WebDAV, authentification Basic seule**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Non établi ici. Côté serveur : OPTIONS / → 303 vers /odoo sans en-tête DAV, PROPFIND / → 400, OPTIONS et PROPFIND /webdav → 404 ; seul défi proposé : Basic. Le Mini-Redirector et Office sondent parfois les niveaux parents ; la documentation du projet indique que le montage par \\hôte@port\webdav\aite_ecm fonctionne sur poste, que Basic sur HTTP exige la clé BasicAuthLevel, et qu'Office 2311 et suivants bloque l'invite Basic en HTTP comme en HTTPS sans la stratégie basichostallowlist. Rien de cela n'est vérifiable sans poste Windows.
- **Cause.** non recherchée (aucune route WebDAV au-dessus de /webdav/aite_ecm et /webdav/aite_courrier ; constats du projet : /home/user/wt/latest/docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md:144-156)
- **Reproduction.**

```
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/windows/win_replay.py http://localhost:8172 LATEST --only W1 --tag rejeu   (requêtes #0010 à #0018 de /tmp/claude-0/s/497757247712/scratchpad/live/windows/traces/LATEST-rejeu/W1.txt)
```

#### windows D26 — info — limite du banc

**Réactions réelles des clients aux refus et aux réponses inattendues**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Non décidable par émulation : la voie d'enregistrement que prend Word (écriture directe ou temporaire) et sa réaction au 403 sur ~WRD….tmp et ~$ ; l'ordre réel de l'Explorateur (PUT vide puis LOCK, ou LOCK d'abord) ; sa réaction au 207 sur « Copie (n) », à un LOCK 404, à une collection non datée, à un 403 au lieu d'un 423 ; le comportement du Finder réel (noms en NFD, refus de ._nom et .DS_Store, enregistrement sûr de macOS par dossier temporaire, Office pour Mac). Mon script poursuit après un échec là où un client réel s'arrêterait peut-être : les états GED décrits après la première requête fautive sont des bornes, pas des certitudes.
- **Cause.** non recherchée (dépend du logiciel client)
- **Reproduction.**

```
Sans objet sur ce banc. Sur poste réel : monter le lecteur, rejouer copier-coller, Nouveau > Document texte, Enregistrer et Enregistrer sous dans Word, dépôt depuis le Finder, puis comparer le journal du serveur aux traces de /tmp/claude-0/s/497757247712/scratchpad/live/windows/traces/LATEST-r2/
```

#### windows D27 — info — limite du banc

**Saturation du PostgreSQL partagé : 404 générique sur les routes WebDAV**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** À 06:53 UTC, la limite de 100 connexions a été atteinte pendant que je rejouais MAIN et RECETTE en parallèle : 156 échecs de connexion journalisés sur MAIN, 164 sur RECETTE, 3 sur LATEST dans la minute ; 2 autres à 07:09 sur LATEST avec un seul script en cours. Odoo répond alors par sa page 404 générique, pas par un 503. Mes trois jeux touchés sont écartés (dossiers …-INVALIDE-…) et rejoués en séquentiel ; le W1 du jeu partiel LATEST-r3 est à ignorer (3 réponses polluées). D'autres agents ont pu recevoir des 404 pendant cette minute. Non rejoué volontairement. En production, une base injoignable se traduirait de même par « fichier inexistant » côté client — non approfondi.
- **Cause.** non recherchée
- **Reproduction.**

```
Lecture seule : grep -a 'Connection to the database failed' /tmp/claude-0/s/497757247712/scratchpad/env/server_main.log | awk '{print $1, substr($2,1,5)}' | sort | uniq -c   (idem server_recette.log et server_latest.log)
```

#### windows D28 — info — restriction voulue

**Restrictions voulues : COPY, création de dossiers, fichiers techniques côté ECM, noms préfixés par la référence**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** COPY répond 403 sur les deux serveurs (les clients lisent puis réécrivent, voir D03 pour la suite côté ECM). MKCOL est réservé aux managers côté ECM (un agent obtient 403 sur « Nouveau dossier ») et interdit dans un courrier. DELETE d'un dossier non vide → 409 (LATEST). Côté ECM, ~$, .~lock, ._ et .tmp sont refusés (403), .DS_Store, Thumbs.db et desktop.ini aussi (409, format). Le fichier déposé « nom.ext » réapparaît « DOC-n - nom.ext » après actualisation.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:262-263 ; /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:251-253 et :263 ; /home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:277-278 ; /home/user/wt/latest/addons/aite_ecm_webdav/README.md:243
- **Reproduction.**

```
D=/tmp/claude-0/s/497757247712/scratchpad/live/windows; /home/user/odoo-venv/bin/python $D/win_replay.py http://localhost:8172 LATEST --only W4,W5,C --tag rejeu
```

#### windows D29 — mineur — restriction voulue

**Courrier : DELETE supprime définitivement la pièce**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** La touche Suppr sur une pièce depuis le lecteur réseau la supprime avec ses versions (pas de corbeille sur un lecteur réseau, pas de corbeille côté courrier). Comportement voulu et documenté par le projet (tableau de déploiement, F9). Différence relevée : sur RECETTE le miroir ECM de la pièce garde 2 versions à la corbeille, sur LATEST et MAIN il n'en garde aucune.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:251-265 (unlink) ; /home/user/wt/latest/docs/DEPLOIEMENT_WEBDAV_WINDOWS.md:66 ; /home/user/wt/latest/docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md:112
- **Reproduction.**

```
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/windows/win_replay.py http://localhost:8172 LATEST --only C --tag rejeu   (contrôle « GED : la pièce supprimée reste récupérable » et fait « miroir_ecm_du_courrier »)
```

**Non fait dans cette campagne**

- Aucun essai sur poste réel : ni Explorateur Windows, ni Word / Excel / PowerPoint, ni Finder. Tout ce qui touche à la réaction du client (messages affichés, abandon ou poursuite après un refus, cache du Mini-Redirector, invite d'authentification) reste à trancher sur un vrai Windows, un vrai Office et un vrai Mac.
- Authentification réelle non testée : blocage par défaut de l'invite Basic dans Office 2311 et suivants (stratégie basichostallowlist), clé BasicAuthLevel du service WebClient, HTTPS, certificats et proxy inverse. Le banc est en HTTP sur localhost ; seule la forme de l'en-tête Destination derrière un proxy a été simulée.
- Documentation publique des séquences clients non consultée à la source : sabre.io et www.synology-forum.de sont hors du réseau autorisé de la session (à autoriser dans les réglages réseau pour y accéder). Je n'ai disposé que de résumés de moteur de recherche, non vérifiés page à page.
- Ligne CLARKE : aucun serveur, donc aucune requête. Seule une comparaison statique avec MAIN a été faite.
- Ouverture réelle d'un lien ms-word:ofe|u| suivi d'un chemin UNC ou d'une lettre de lecteur : non exécutable ; la sonde du mode UNC n'a été jouée qu'une fois (instance privée).
- Enregistrement sûr de macOS (dossiers temporaires), Office pour Mac, LibreOffice (séquence complète au-delà du nom .~lock), Excel et PowerPoint (au-delà du nom de leurs temporaires) : séquences trop incertaines pour être émulées honnêtement, non rejouées.
- Fichiers au-delà de 3 Mo : limite de 50 Mo du client Windows, plafonds serveur de 50 Mo (courrier) et 100 Mo (ECM), lecture partielle de gros fichiers, non testés.
- PUT annoncé en multipart/form-data côté courrier : non essayé (seul le cas x-www-form-urlencoded binaire l'a été, 413 sur les trois lignes).
- Profils et droits : scénarios joués avec demo.agent1, demo.agent2, demo.manager1 et demo.manager2 seulement. Confidentialité, partages nominatifs, documents finalisés ou archivés, autres profils (assistants, comptabilité, archives, audit), clés d'API : non couverts.
- Charge et accès simultanés réels (plusieurs postes en même temps) non testés ; la saturation PostgreSQL de 06:53 UTC n'a été ni analysée ni rejouée.
- Outils de synchronisation ou de sauvegarde s'appuyant sur les dates de modification : effet de la non-conservation des dates Win32 non essayé.
- Nettoyage non fait, volontairement : les dossiers L4-…, les courriers « L4-banc … » et « L4-repro … » avec leurs pièces (dont les pièces techniques ~WRL0002, ._L4-finder, ~$-piece créées par les tests et leurs miroirs ECM) et, sur MAIN et RECETTE, les documents fantômes nés dans mes dossiers restent sur les serveurs partagés comme preuves ; la base privée dav_l4_latest n'a pas été supprimée (aucune écriture SQL permise). Des numéros de séquence DOC- et COUR- ont été consommés.
- Lectures seules effectuées sur des objets d'autres agents (HEAD et GET de fichiers L6- et L3- listés dans des dossiers visités) : rien n'y a été modifié.

### 3.5 Authentification

Périmètre : authentification des deux serveurs WebDAV (/webdav/aite_ecm et /webdav/aite_courrier), éprouvée sur 5 instances privées clonées des bases partagées (LATEST 8340 et 8346, LATEST à 2 processus 8344, MAIN 8342, RECETTE 8348). Les serveurs partagés n'ont reçu que 12 PROPFIND de contrôle (6 × 207, 6 × 401 sans identifiant) et des lectures de /web/login. CLARKE : non testée (pas de serveur ; ses deux contrôleurs WebDAV sont identiques à ceux de MAIN, diff vide).
A1 — Socle identique sur MAIN, LATEST et RECETTE : bon mot de passe 207 ; mauvais mot de passe et absence d'identifiant 401 avec WWW-Authenticate (realm « AITE ECM » / « AITE Courrier WebDAV ») ; compte désactivé 401. L'interne sans groupe AITE et le compte portail sont authentifiés mais reçoivent 403 dès qu'ils touchent une donnée (500 sur RECETTE, déjà connu) ; sur MAIN et LATEST le portail ne lit aucune pièce (PROPFIND de dossier, GET, PUT, DELETE : 403).
A2 — Clé d'API comme mot de passe : acceptée sur LATEST (portée NULL de l'assistant Odoo et portée rpc : 207 sur les deux endpoints ; autre portée, autre login, clé supprimée ou expirée jamais présentée : 401) ; refusée sur MAIN et RECETTE (401) alors que leur README l'annonce.
A3 — Double authentification : le mot de passe seul n'ouvre WebDAV sur aucune des trois lignes (401) ; la clé d'API passe sur LATEST (207), pas sur MAIN ni RECETTE, où un compte TOTP n'a donc aucun accès WebDAV. Avec la politique Odoo de double authentification imposée, MAIN refuse tous les comptes internes ; LATEST n'accepte plus que les clés.
A4 — Cache de LATEST : durée codée en dur (TTL = 300 s, non glissante), aucun réglage dans Configuration, aucune invalidation. Mesuré par sondes toutes les 5 s, chaque cas sur deux instances : ancien mot de passe accepté jusqu'à 297,2 s après le changement, premier refus à 302,6 s (avec 120 s d'usage préalable : 176,3 s / 181,8 s, soit 303,3 s après la mise en cache) ; clé supprimée 297,1 s / 302,5 s ; clé expirée 282,8 s / 288,2 s après l'échéance ; mot de passe seul après activation du TOTP 296,8 s / 302,2 s. Désactivation du compte : refus en 0,0 à 0,1 s ; retrait du groupe : 403 en 0,4 à 0,5 s. MAIN : tout est immédiat (0,0 à 1,1 s). Le plafond de 15 min n'a jamais été atteint.
A5 — Coût de 100 PROPFIND Depth 0 : MAIN moyenne 396,8 ms, médiane 412,6 ms (2e série 406,7 / 414,8) ; LATEST 23,7 / 18,9 ms (2e série 24,5 / 18,2 ; première requête hors cache 444,8 ms) ; clé d'API 20,6 / 18,9 ms. Processeur du serveur pour la série : 38,23 s sur MAIN contre 1,38 s sur LATEST. Listage complet par rclone : 43,9 s (264 requêtes) sur MAIN ; 5,1 s par mot de passe et 4,5 s par clé (234 requêtes) sur LATEST. Aucun fichier de session créé, aucun cookie renvoyé (0 sur 100) sur les deux lignes ; MAIN écrit 100 lignes res_users_log pour 100 requêtes, LATEST 1.
A6 — Force brute : le blocage standard d'Odoo (10 échecs, 60 s, par adresse IP) agit sur les deux lignes : 30 mots de passe erronés → 30 × 401, dont 20 ignorés sans calcul ; déblocage 61,1 s (LATEST) et 61,2 s (MAIN) après le 10e échec ; échecs journalisés. Sur LATEST, un secret déjà en cache et une clé d'API passent pendant le blocage (207), jamais un mauvais mot de passe. Écart : LATEST ne remet pas le compteur à zéro sur les succès servis par le cache ou par clé (rejoué 2 fois).
A7 — LATEST à 2 processus : ancien mot de passe accepté par intermittence (6 requêtes sur 13, puis 6 sur 12 au rejeu) selon le processus qui répond, jusqu'à 298,3 s puis 291,5 s après la mise en cache.
A8 — Confidentialité : aucun mot de passe ni clé en clair dans les 5 journaux (5 936 lignes) ni dans les dumps ; hachages pbkdf2-sha512 (600 000 tours pour les mots de passe, 6 000 pour les clés) ; le cache ne garde qu'une empreinte SHA-256 à une itération, salée par le secret de la base, en mémoire seulement (0 empreinte retrouvée en base). En revanche, sur LATEST, un accès par clé ou servi par le cache ne laisse aucune trace d'identité.
A9 — La clé d'API n'ouvre pas de session web (/web/login et /web/session/authenticate la refusent) ; elle vaut pour les deux endpoints, pour XML-RPC et pour l'API REST ; un cookie de session web seul ne donne pas accès à WebDAV (401).
Classement — sécurité : révocation différée d'au plus 300 s sur LATEST (mineur, annoncée par le code et la fiche avant-vente), second facteur non immédiat (mineur, non documenté), perte de la trace d'identité (mineur) ; confort : clé d'API refusée et 0,4 s par requête sur MAIN et RECETTE (majeur), compteur d'échecs non remis à zéro sur LATEST (mineur). Relevé au passage, hors mission : sur MAIN, un fichier déposé n'est pas relisible sous son nom (PUT 201 puis GET 404 ; rclone conclut à l'échec).
Fin de campagne : les 5 instances privées sont arrêtées (aucun processus odoo-bin sur les bases dav_l5_*, ports 8340, 8342, 8344, 8346 et 8348 muets). Les bases dav_l5_* restent en place. Aucun fichier de dépôt modifié (git status vide sur les 4 dépôts), aucune écriture SQL, serveurs partagés toujours en service (/web/login 200).

Contrôles : 40 OK, 11 PARTIEL, 11 KO, 1 NON TESTABLE (total 63).

#### auth AUTH-01 — mineur — restriction voulue

**LATEST — un secret révoqué (ancien mot de passe, clé d'API supprimée ou expirée) reste accepté jusqu'à 300 s ; avec plusieurs processus, acceptation intermittente**

- **Lignes touchées.** LATEST (3 instances privées, dont une à 2 processus). MAIN et RECETTE non concernées : pas de cache (MAIN : refus en 0,8 s).
- **Point d'entrée.** les deux (même cache ; durées mesurées sur aite_ecm)
- **Effet pour l'utilisateur.** Écart de SÉCURITÉ, gravité faible. Après un changement de mot de passe, la suppression ou l'expiration d'une clé, l'ancien secret donne encore accès aux fichiers (selon les droits du compte) pendant au plus 300 s à compter de sa dernière vraie vérification ; la fenêtre ne se prolonge pas par l'usage et ne concerne que les secrets présentés avec succès dans les 5 minutes précédentes au processus qui répond. Pendant ce temps l'ancien et le nouveau mot de passe valent tous les deux. Pour couper tout de suite, il faut désactiver le compte (effet en 0,1 s) ou redémarrer Odoo ; la durée ne se règle pas. À 2 processus, un poste resté sur l'ancien mot de passe voit alterner 207 et 401 pendant ces 5 minutes. Comportement voulu et annoncé (« au plus 5 minutes » dans le code et la fiche avant-vente) ; en revanche l'invalidation au changement de mot de passe prévue par l'analyse F6, marquée « livré », n'existe pas.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129-135 — une entrée du cache est servie après le seul contrôle `user.exists() and user.active`, sans revérifier le secret ; :33 `TTL = 300`, constante de module (aucun paramètre système, aucun champ de Configuration) ; :60 échéance fixée à la vraie vérification, jamais prolongée ; :80-83 `forget_all()` (« révocation à effet immédiat ») n'est appelée par aucun code hors tests ; :42 `_cache` est un dictionnaire propre à chaque processus. Spécification non tenue : /home/user/wt/latest/docs/ANALYSE_FLUX_WEBDAV_RESTANTS.md:94 (« invalidé par TTL et au changement de mot de passe ») et :169 (« livré »). Annonce conforme : /home/user/wt/latest/docs/produits/AITE_Courrier_fiche_avant_vente_technique.md:78.
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env; A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
bash $E/clone.sh latest dav_l5_latest 8340 && $PY $A/setup_users.py latest
$PY $A/a4.py latest pw    # présente l5.pw / L5-old-pw-1! (207), change le mot de passe par XML-RPC, puis sonde l'ancien toutes les 5 s : 207 pendant environ 300 s, puis 401
$PY $A/a4.py latest key   # même mesure pour une clé d'API supprimée par odoo shell (_remove)
# la sonde, à la main : while sleep 5; do curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -u 'l5.pw:L5-old-pw-1!' http://localhost:8340/webdav/aite_ecm/; done
# à 2 processus : bash $E/clone.sh latest dav_l5_latw 8344 --workers=2 && $PY $A/a7.py l5.w3   # « BILAN rafale » : environ une requête sur deux acceptée
kill $(cat $E/server_dav_l5_latest.pid) $(cat $E/server_dav_l5_latw.pid)
```

#### auth AUTH-02 — mineur — défaut

**LATEST — après activation de la double authentification, le mot de passe seul ouvre encore WebDAV jusqu'à 300 s**

- **Lignes touchées.** LATEST (2 instances privées ; même effet après activation de la politique de double authentification imposée). MAIN et RECETTE : refus immédiat, pas de cache.
- **Point d'entrée.** les deux (même cache ; mesuré sur aite_ecm)
- **Effet pour l'utilisateur.** Écart de SÉCURITÉ, gravité faible, non documenté. Un compte dont le mot de passe a servi en WebDAV dans les 5 minutes précédentes garde l'accès par mot de passe seul jusqu'à l'expiration de l'entrée du cache : le second facteur que l'on vient d'activer (par exemple parce que le mot de passe est compromis) ne protège WebDAV qu'après au plus 300 s. La documentation dit au contraire que la clé d'API est la « seule voie pour un compte à double authentification ».
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129-135 — le cache rend l'uid sans repasser par `request.session.authenticate` (:104-112), seul endroit où Odoo écarte un compte à second facteur (/home/user/odoo18/odoo/http.py:1105 `if auth_info.get('mfa') == 'skip' or not user._mfa_url()`) ; rien n'invalide le cache quand `totp_secret` est écrit ou quand le paramètre `auth_totp.policy` change.
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env; A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
bash $E/clone.sh latest dav_l5_latest 8340
$PY -c "import sys; sys.path.insert(0,'$A'); from lib import Rpc; print(Rpc('latest').mkuser('l5.totp2','L5-pass-totp2!'))"
$PY $A/a4.py latest totp   # présente le mot de passe (207), active le TOTP par odoo shell (user.sudo().totp_secret = …), puis sonde toutes les 5 s : 207 pendant environ 300 s, puis 401
# la sonde, à la main : curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -u 'l5.totp2:L5-pass-totp2!' http://localhost:8340/webdav/aite_ecm/
kill $(cat $E/server_dav_l5_latest.pid)
```

#### auth AUTH-03 — mineur — défaut

**LATEST — le compteur d'échecs de connexion d'Odoo n'est plus remis à zéro par les accès WebDAV réussis (cache, clé d'API)**

- **Lignes touchées.** LATEST (rejoué 2 fois). MAIN : remis à zéro par chaque requête réussie (témoin). RECETTE : non rejoué (code d'authentification de MAIN).
- **Point d'entrée.** les deux (mesuré sur aite_ecm)
- **Effet pour l'utilisateur.** Écart de CONFORT (disponibilité), pas une faille. Odoo bloque 60 s les connexions venant d'une adresse IP après 10 échecs « depuis le dernier succès ». Sur LATEST, les accès servis par le cache ou par clé d'API ne comptent pas comme succès : les mots de passe erronés s'additionnent dans le temps au lieu de devoir être consécutifs. Au dixième, tout mot de passe qui n'est pas déjà en cache est refusé pendant 60 s depuis cette adresse, y compris la connexion à l'interface web d'Odoo (« Too many login failures »). Les secrets déjà en cache et les clés d'API continuent de passer. Derrière un mandataire ou une passerelle qui présente une seule adresse, le blocage touche tous les postes. D'après le code, tant qu'aucune vraie vérification de mot de passe ne réussit depuis cette adresse, chaque nouvel échec relance 60 s (point non éprouvé).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129-135 (retour depuis le cache) et :89-101 (`_by_api_key` appelle `res.users.apikeys._check_credentials` directement) ne passent pas par `res.users._login` ; la remise à zéro `reg._login_failures.pop(source, None)` (/home/user/odoo18/odoo/addons/base/models/res_users.py:1420) n'est donc exécutée que lors d'une vraie vérification de mot de passe réussie, alors que chaque échec incrémente le compteur (:1417). Sur MAIN, chaque requête passe par `request.session.authenticate` (/home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:95).
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env; A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
bash $E/clone.sh latest dav_l5_latest 8340 && $PY $A/setup_users.py latest && bash $A/sh.sh latest dav_l5_latest $A/gen_keys.py
$PY $A/a6b.py latest r1   # 1 bon mot de passe (207), 9 erronés (401), 1 accès servi par le cache (207), 1 par clé d'API (207), 1 erroné (401), puis bon mot de passe d'un compte neuf : 401 sur LATEST
bash $E/clone.sh main dav_l5_main 8342 && $PY $A/setup_users.py main
$PY $A/a6b.py main r1     # même séquence : 207 sur MAIN
grep 'Login attempt ignored' $E/server_dav_l5_latest.log | tail -1
kill $(cat $E/server_dav_l5_latest.pid) $(cat $E/server_dav_l5_main.pid)
```

#### auth AUTH-04 — majeur — défaut

**MAIN, RECETTE — la clé d'API annoncée par la documentation est refusée ; un compte à double authentification n'a aucun accès WebDAV**

- **Lignes touchées.** MAIN et RECETTE (constaté). CLARKE : contrôleurs identiques à MAIN et même README, non testée. LATEST : corrigé (207).
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Écart de CONFORT (fonction annoncée absente). Le README d'aite_ecm_webdav et le guide de recette de MAIN disent d'utiliser une clé d'API à la place du mot de passe : toute clé reçoit 401. Conséquences : un compte protégé par TOTP ne peut pas du tout utiliser WebDAV (mot de passe 401, clé 401) ; si l'organisation active la politique Odoo de double authentification imposée, plus aucun compte interne n'accède à WebDAV ; les autres utilisateurs doivent enregistrer sur leur poste le mot de passe de leur compte Odoo. rclone le confirme : « couldn't list files: 401 UNAUTHORIZED ».
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:95 et /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:103 (RECETTE : /home/user/AITE-COURRIER/addons/aite_ecm_webdav/controllers/webdav.py:83 et /home/user/AITE-COURRIER/addons/aite_courrier_webdav/controllers/webdav.py:102) : `request.session.authenticate(db, {…, 'type': 'password'})` est une connexion interactive (/home/user/odoo18/odoo/http.py:1086 `'interactive': True`) ; Odoo n'y accepte que le mot de passe (/home/user/odoo18/odoo/addons/base/models/res_users.py:2311 ; les clés d'API ne servent qu'aux appels non interactifs, :2327) et n'achève pas la connexion d'un compte à second facteur (http.py:1105).
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env; A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
bash $E/clone.sh main dav_l5_main 8342 && $PY $A/setup_users.py main && bash $A/sh.sh main dav_l5_main $A/gen_keys.py
K=$($PY -c "import json;print(json.load(open('$A/keys_dav_l5_main.json'))['u1_none']['key'])")
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -u l5.u1:$K http://localhost:8342/webdav/aite_ecm/        # 401
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -u l5.u1:$K http://localhost:8342/webdav/aite_courrier/   # 401
$PY -c "import xmlrpc.client as x;print(x.ServerProxy('http://localhost:8342/xmlrpc/2/common').authenticate('dav_l5_main','l5.u1','$K',{}))"   # 18 : la clé est valide
$PY $A/a3_enforce.py main   # politique de double authentification imposée : tous les comptes internes reçoivent 401
kill $(cat $E/server_dav_l5_main.pid)
# RECETTE : mêmes commandes avec « recette dav_l5_rec 8348 », « rec » et keys_dav_l5_rec.json
```

#### auth AUTH-05 — majeur — défaut

**MAIN, RECETTE — chaque requête WebDAV revérifie le mot de passe : environ 0,4 s de calcul, une ligne de journal et une ligne res_users_log par requête**

- **Lignes touchées.** MAIN (mesuré). RECETTE : même code d'authentification ; requêtes isolées de 0,37 à 0,90 s sur le banc chargé, pas de série de 100. LATEST : corrigé (environ 20 ms).
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Écart de CONFORT (lenteur). Un processus Odoo ne sert qu'environ 2,5 requêtes WebDAV par seconde et y consacre 0,38 s de processeur par requête. Un client qui parcourt l'arborescence attend : rclone met 43,9 s à lister l'ECM (264 requêtes) contre 5,1 s sur LATEST (234 requêtes), et 18,2 s contre 1,8 s pour le courrier (94 requêtes). Chaque requête ajoute une ligne « Login successful » au journal et une ligne dans res_users_log (100 pour 100 requêtes). Avec l'Explorateur Windows, qui émet plusieurs requêtes par dossier, l'effet attendu est le même (non essayé : pas de poste Windows sur le banc).
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:95 et /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:103 : `request.session.authenticate` à chaque requête, la session n'étant pas conservée (route `save_session=False`, /home/user/odoo18/odoo/http.py:2291) ; Odoo vérifie alors le mot de passe (pbkdf2-sha512, 600 000 tours), journalise la connexion (/home/user/odoo18/odoo/addons/base/models/res_users.py:962) et crée une ligne res.users.log (:926).
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env
bash $E/clone.sh main dav_l5_main 8342 && /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/auth/setup_users.py main
for i in $(seq 100); do curl -s -o /dev/null -w '%{time_total}\n' -X PROPFIND -H 'Depth: 0' -u 'l5.u1:L5-pass-u1!' 'http://localhost:8342/webdav/aite_ecm/Finance%20et%20comptabilit%C3%A9/'; done | sort -n | awk '{a[NR]=$1; s+=$1} END{printf "moyenne %.1f ms ; mediane %.1f ms\n", s/NR*1000, (a[50]+a[51])/2*1000}'
grep -c 'Login successful.*l5.u1' $E/server_dav_l5_main.log   # une ligne par requête
# même boucle sur une instance LATEST (bash $E/clone.sh latest dav_l5_latest 8340 ; port 8340) : environ 20 ms
kill $(cat $E/server_dav_l5_main.pid)
```

#### auth AUTH-06 — mineur — défaut

**LATEST — un accès par clé d'API ou servi par le cache ne laisse aucune trace d'identité (journal serveur, dernière connexion) ; aucune lecture ne figure dans le journal d'audit**

- **Lignes touchées.** LATEST (constaté, rejoué). MAIN : chaque requête est rattachée à un login dans le journal serveur ; l'audit métier n'y trace pas davantage les lectures. RECETTE : non vérifié.
- **Point d'entrée.** les deux (constaté sur aite_ecm ; même aide d'authentification pour aite_courrier)
- **Effet pour l'utilisateur.** Écart de SÉCURITÉ (traçabilité), gravité faible. Sur LATEST, on ne peut pas retrouver après coup qui a listé ou lu quoi par WebDAV : la ligne d'accès du journal ne porte pas le compte ; la ligne « Login successful » n'est écrite qu'à la vraie vérification d'un mot de passe (au plus une fois par 5 minutes, par compte et par processus) et jamais pour une clé d'API ; un compte qui n'utilise que sa clé apparaît comme ne s'étant jamais connecté. Les dépôts restent tracés dans l'audit métier (auteur, source webdav), pas les lectures, alors que le README annonce « lecture … journalisés avec la source WebDAV ».
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129-135 et :89-101 : ni le retour depuis le cache ni la vérification d'une clé ne passent par `res.users._login`, qui écrit la ligne de journal (/home/user/odoo18/odoo/addons/base/models/res_users.py:962) et la ligne res.users.log (:926) ; l'aide ne journalise rien elle-même. Lectures : `read_file` (/home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:263-267) et `_handle_get` (/home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:204-218) n'appellent pas `_audit` ; promesse : /home/user/wt/latest/addons/aite_ecm_webdav/README.md:266-268.
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env; A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
bash $E/clone.sh latest dav_l5_latest 8340 && $PY $A/setup_users.py latest && bash $A/sh.sh latest dav_l5_latest $A/gen_keys.py
K=$($PY -c "import json;print(json.load(open('$A/keys_dav_l5_latest.json'))['u1_none']['key'])")
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -H 'Content-Type: text/plain' --data-binary 'L5' -u l5.u1:$K 'http://localhost:8340/webdav/aite_ecm/Sans%20classement/L5-trace.txt'   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u l5.u1:$K 'http://localhost:8340/webdav/aite_ecm/Sans%20classement/L5-trace.txt'   # 200
grep -c 'l5.u1' $E/server_dav_l5_latest.log   # 0 : aucune ligne ne nomme le compte
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_l5_latest -Atc "select count(*) from res_users_log l join res_users u on u.id=l.create_uid where u.login='l5.u1'"   # 0
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_l5_latest -Atc "select a.name, a.source from aite_courrier_audit_log a join res_users u on u.id=a.create_uid where u.login='l5.u1'"   # création et version, aucune lecture
kill $(cat $E/server_dav_l5_latest.pid)
```

#### auth AUTH-07 — info — restriction voulue

**Clés d'API : aucune portée limitée à WebDAV ; durée limitée à 3 mois pour un utilisateur ordinaire**

- **Lignes touchées.** LATEST (seule ligne où la clé sert en WebDAV) ; mécanisme standard d'Odoo 18.
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** SÉCURITÉ, pour information : la clé enregistrée sur un poste pour le lecteur réseau vaut aussi pour XML-RPC (tous les droits du compte) et pour l'API REST de l'ECM ; il n'existe pas de clé « WebDAV seulement ». CONFORT : l'assistant ne propose à un utilisateur ordinaire qu'une durée d'au plus 3 mois (clé persistante réservée à l'administrateur) ; à l'échéance, le lecteur réseau cesse de répondre (401, au plus 300 s plus tard) et il faut créer une nouvelle clé et la saisir sur chaque poste. Le guide de déploiement recommande la clé « de préférence » sans donner cette durée.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:92-93 : `_check_credentials(scope='rpc', key=key)` — Odoo accepte alors les clés de portée NULL ou rpc (/home/user/odoo18/odoo/addons/base/models/res_users.py:2414) non expirées (:2417) ; durée maximale tirée des groupes de l'utilisateur (:2433 et :2493 ; plafond de la « date personnalisée » lu dans le code, non essayé). Recommandation : /home/user/wt/latest/docs/DEPLOIEMENT_WEBDAV_WINDOWS.md:262-266.
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env; A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
bash $E/clone.sh latest dav_l5_latest 8340 && $PY $A/setup_users.py latest && bash $A/sh.sh latest dav_l5_latest $A/gen_keys.py   # affiche « DUREES proposees a l5.u1 par l'assistant »
K=$($PY -c "import json;print(json.load(open('$A/keys_dav_l5_latest.json'))['u1_none']['key'])")
$PY -c "import xmlrpc.client as x;print(x.ServerProxy('http://localhost:8340/xmlrpc/2/common').authenticate('dav_l5_latest','l5.u1','$K',{}))"   # 18
curl -s -H "X-API-Key: $K" http://localhost:8340/api/ecm/v1/ping   # status ok
$PY $A/a2.py latest   # portée NULL et rpc : 207 ; autre portée : 401
kill $(cat $E/server_dav_l5_latest.pid)
```

#### auth AUTH-08 — info — non-conformité sans impact connu

**Lecture de l'en-tête Authorization plus stricte que les RFC : schéma « basic » en minuscules refusé, identifiants non UTF-8 refusés, défi sans charset**

- **Lignes touchées.** MAIN, LATEST, RECETTE (schéma en minuscules) ; MAIN et LATEST (encodage ; non essayé sur RECETTE).
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucun impact constaté avec les clients du banc (curl, rclone, bibliothèque requests), qui envoient « Basic » et de l'UTF-8. Un client qui écrirait le schéma en minuscules (permis par la RFC 7235) ou qui encoderait en Windows-1252 un mot de passe accentué recevrait 401 sans explication ; le serveur n'annonce pas charset="UTF-8" (RFC 7617). Je ne connais pas de client WebDAV courant dans le premier cas ; le second dépend du poste Windows, non essayé.
- **Cause.** /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:91 et :94, /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:93 et :96 (MAIN : /home/user/wt/main/addons/aite_ecm_webdav/controllers/webdav.py:84 et :87, /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:92 et :95) : `header.startswith('Basic ')` sensible à la casse et `.decode('utf-8')` strict ; défi sans paramètre charset (LATEST :69 et :79).
- **Reproduction.**

```
A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
# instance LATEST privée 8340 avec setup_users.py (voir AUTH-01), puis :
$PY -c "import sys; sys.path.insert(0,'$A'); from lib import Rpc; Rpc('latest').mkuser('l5.sp','pä:ss wörd€')"
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -H 'Authorization: basic bDUudTE6TDUtcGFzcy11MSE=' http://localhost:8340/webdav/aite_ecm/   # 401 ; avec « Basic » : 207
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -H 'Authorization: Basic bDUuc3A6cOQ6c3Mgd/ZyZIA=' http://localhost:8340/webdav/aite_ecm/   # Windows-1252 : 401
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -H 'Authorization: Basic bDUuc3A6cMOkOnNzIHfDtnJk4oKs' http://localhost:8340/webdav/aite_ecm/   # UTF-8 : 207
curl -s -i -X PROPFIND -H 'Depth: 0' http://localhost:8340/webdav/aite_ecm/ | grep -i www-authenticate   # sans charset
```

#### auth AUTH-09 — info — non-conformité sans impact connu

**Compte portail : authentifié par WebDAV, alors que la documentation annonce « 401 » et « n'ont pas accès »**

- **Lignes touchées.** MAIN et LATEST (constaté, résultats identiques). RECETTE : authentifié aussi (207 à la racine), lecture et dépôt non essayés.
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucune fuite constatée : le compte portail obtient 207 à la racine des deux serveurs, voit à la racine du courrier la seule référence des courriers dont il est l'expéditeur (ce que la règle du portail lui accorde déjà), et reçoit 403 pour tout le reste (contenu d'un dossier, lecture, dépôt, suppression d'une pièce, création de dossier). Seul écart : la documentation promet un 401 ; l'exploitant qui s'y fie cherchera une erreur d'identifiants au lieu d'un refus de droits.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:91-109 et /home/user/wt/latest/addons/aite_ecm_webdav/controllers/webdav.py:89-113 authentifient tout compte actif ; le refus vient ensuite des droits d'accès (AccessError → 403, :65-68 et :55-58). Textes inexacts : /home/user/wt/latest/docs/recette/GUIDE_TEST_WEBDAV.md:118 ; /home/user/wt/main/docs/recette/GUIDE_TEST_WEBDAV.md:39 et :117.
- **Reproduction.**

```
A=/tmp/claude-0/s/497757247712/scratchpad/live/auth; PY=/home/user/odoo-venv/bin/python
# instance privée LATEST 8340 (ou MAIN 8342) avec setup_users.py (voir AUTH-01), puis :
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 0' -u 'l5.portal:L5-pass-po!' http://localhost:8340/webdav/aite_courrier/   # 207
curl -s -o /dev/null -w '%{http_code}\n' -X PROPFIND -H 'Depth: 1' -u 'l5.portal:L5-pass-po!' http://localhost:8340/webdav/aite_ecm/        # 403
$PY $A/a1_portal.py latest   # crée un courrier L5- dont le tiers portail est l'expéditeur, lance son circuit, puis essaie PROPFIND, GET, PUT, DELETE, MKCOL
```

#### auth AUTH-10 — info — non-conformité sans impact connu

**Le temps de réponse d'un refus révèle si le login existe (0,02 s contre 0,4 s)**

- **Lignes touchées.** MAIN, LATEST, RECETTE (comportement hérité d'Odoo).
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** SÉCURITÉ, pour information : sans compte, on distingue par le temps un login inexistant ou désactivé (401 en 0,02 s environ) d'un login actif (401 en 0,3 à 0,6 s, le temps du hachage), ce qui permet de dresser la liste des logins valides ; le blocage après 10 échecs par adresse en limite le débit. Aucun effet pour un utilisateur légitime.
- **Cause.** non recherchée dans le détail : Odoo ne calcule le hachage (pbkdf2-sha512, 600 000 tours) que si le login désigne un compte actif (/home/user/odoo18/odoo/addons/base/models/res_users.py, `_login`, lignes 941-964) ; les contrôleurs WebDAV n'ajoutent aucun délai.
- **Reproduction.**

```
# instance privée avec setup_users.py (voir AUTH-01), puis :
curl -s -o /dev/null -w '%{http_code} %{time_total}\n' -X PROPFIND -H 'Depth: 0' -u 'l5.inconnu:x' http://localhost:8340/webdav/aite_ecm/   # 401 en 0,02 s environ
curl -s -o /dev/null -w '%{http_code} %{time_total}\n' -X PROPFIND -H 'Depth: 0' -u 'l5.u1:x' http://localhost:8340/webdav/aite_ecm/        # 401 en 0,4 s environ
```

#### auth ANNEXE-01 — majeur — défaut

**MAIN (hors mission, relevé au passage) — un fichier déposé par WebDAV n'est pas relisible sous le nom sous lequel il vient d'être déposé**

- **Lignes touchées.** MAIN (constaté 4 fois, dont une avec rclone). LATEST : non reproduit avec curl (201 puis 200) ; dépôt par rclone non essayé sur LATEST. RECETTE : non essayé.
- **Point d'entrée.** ecm
- **Effet pour l'utilisateur.** CONFORT (fonction). Sur MAIN, après un dépôt réussi (201), le serveur publie le fichier sous « RÉFÉRENCE - nom » et répond 404 au nom d'origine : rclone conclut à l'échec de la copie (« Failed to copy: object not found », code retour 4) alors que le document a bien été créé. Le commentaire du correctif de LATEST décrit le même effet pour l'Explorateur Windows (non essayé ici).
- **Cause.** /home/user/wt/main/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:115-123 — `_document_by_filename` ne retrouve un document que par son nom publié ou par la référence en tête du nom ; LATEST ajoute le repli sur le titre seul (/home/user/wt/latest/addons/aite_ecm_webdav/models/aite_ecm_webdav.py:163-168).
- **Reproduction.**

```
E=/tmp/claude-0/s/497757247712/scratchpad/env
bash $E/clone.sh main dav_l5_main 8342 && /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/auth/setup_users.py main
curl -s -o /dev/null -w '%{http_code}\n' -X PUT -H 'Content-Type: text/plain' --data-binary 'L5' -u 'l5.u1:L5-pass-u1!' 'http://localhost:8342/webdav/aite_ecm/Sans%20classement/L5-x.txt'   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u 'l5.u1:L5-pass-u1!' 'http://localhost:8342/webdav/aite_ecm/Sans%20classement/L5-x.txt'   # 404
curl -s -X PROPFIND -H 'Depth: 1' -u 'l5.u1:L5-pass-u1!' 'http://localhost:8342/webdav/aite_ecm/Sans%20classement/' | grep -o '<D:href>[^<]*L5-x[^<]*</D:href>'   # DOC-…%20-%20L5-x.txt
kill $(cat $E/server_dav_l5_main.pid)
```

#### auth BANC-01 — info — limite du banc

**Limites du banc pour cette campagne**

- **Lignes touchées.** toutes
- **Point d'entrée.** n/a
- **Effet pour l'utilisateur.** Ce que les mesures ne disent pas. (1) Aucun client Windows (Explorateur, service WebClient, Office) : l'effet, côté poste, d'un 401 qui survient à l'expiration du cache, à l'échéance d'une clé ou pendant un blocage de 60 s n'a pas été observé. (2) Toutes les requêtes partent de 127.0.0.1 : le blocage d'Odoo étant par adresse, un blocage déclenché par un essai touche les essais suivants de la même instance ; une série (A3 sur RECETTE, 06:47:34) a été jouée pendant un blocage, déclarée nulle et rejouée 68 s plus tard. (3) La machine était chargée par d'autres agents (charge de 1,4 à 4,1) : les durées de A5 valent comme ordres de grandeur ; l'écart mesuré entre MAIN et LATEST (396,8 ms contre 23,7 ms) est sans commune mesure avec ce bruit. (4) Sondes toutes les 5 s : l'instant d'expiration du cache est connu à 5 s près.
- **Cause.** non recherchée (sans objet)
- **Reproduction.**

```
sans objet
```

**Non fait dans cette campagne**

- Aucun client Windows réel (Explorateur, service WebClient, Office) : comportement du poste à l'expiration du cache, à l'échéance d'une clé ou pendant un blocage de 60 s non observé ; encodage des identifiants par Windows non vérifié. Seuls clients réels employés : curl, rclone 1.60 et la bibliothèque Python requests.
- RECETTE : seuls A1, A2 et A3 ont été joués (instance privée 8348). A4 à A9 n'y ont pas été joués : sans cache ni clé d'API, son code d'authentification est celui de MAIN. Pas de série de 100 requêtes (A5) sur RECETTE ; lecture et dépôt par le compte portail non essayés sur RECETTE.
- CLARKE : aucun serveur sur le banc, rien d'exécuté (seule comparaison de code : contrôleurs WebDAV identiques à MAIN).
- Plafond du cache (MAX_ENTRIES = 2000) et éviction des entrées : non éprouvés.
- Contenu du cache en mémoire non inspecté : la nature de l'empreinte (SHA-256 à une itération, salée par le secret de la base) vient de la lecture du code ; seule son absence de la base a été vérifiée (30 empreintes recalculées, 0 occurrence dans 3 dumps).
- Blocage après échecs : toutes les requêtes venaient de 127.0.0.1 ; comportement avec plusieurs adresses clientes ou derrière un mandataire (proxy_mode) non éprouvé. La relance du blocage à chaque nouvel échec une fois le compteur à 10 est déduite du code, non mesurée.
- Essais joués une seule fois par ligne : A6 (30 mots de passe erronés), A4 « compte désactivé » et « retiré du groupe » (plus une fois à 2 processus pour la désactivation), A9. A6b : 2 fois sur LATEST, 1 fois sur MAIN.
- A7 (2 processus) : joué sur LATEST seulement, pour l'ancien mot de passe (2 fois) et la désactivation (1 fois) ; clé supprimée, clé expirée et activation du TOTP non rejouées à 2 processus.
- Transport : banc en HTTP local ; HTTPS, refus éventuel de l'authentification Basic en clair et en-têtes de mandataire non éprouvés.
- Durée maximale d'une clé d'API pour un utilisateur ordinaire : options de l'assistant observées (jusqu'à 3 mois) ; le plafond de la « date personnalisée » est lu dans le code, la création d'une clé plus longue n'a pas été tentée. Clé d'API d'un compte portail non essayée.
- Annexe MAIN (dépôt puis relecture) : relevée hors mission ; dépôt par rclone non essayé sur LATEST, rien sur RECETTE, effet d'un second dépôt du même nom non essayé.
- Mesures A5 prises sur une machine chargée par d'autres agents (charge de 1,4 à 4,1) ; elles n'ont pas été répétées à vide.
- Serveurs partagés (8171, 8172, 8173) : aucun essai erroné ni rafale ; seulement 2 PROPFIND par endpoint (un avec le bon mot de passe de demo.agent1, un sans identifiant) et des lectures de /web/login. Toutes les autres mesures viennent d'instances privées, clones des bases partagées.
- Nettoyage : les 5 instances privées sont arrêtées, mais les bases dav_l5_latest, dav_l5_lat2, dav_l5_latw, dav_l5_main et dav_l5_rec et leurs filestores n'ont pas été supprimés (preuves rejouables) ; le module auth_totp_mail_enforce reste installé dans dav_l5_lat2 et dav_l5_main (bases privées uniquement).

### 3.6 Lecteur des courriers

Poste L6 — serveur WebDAV COURRIER (/webdav/aite_courrier). Essais réels sur LATEST (8172) et MAIN (8171) avec mes courriers « L6-A…E » ; RECETTE partagée (8173) : réponses à vide et erreurs seulement ; tout ce qui écrit côté RECETTE, les rafales d'échecs et la concurrence ont été faits sur trois clones privés (LATEST 8350, MAIN 8351, RECETTE 8353). Ces trois instances sont ARRÊTÉES (kill 16977, 17201, 28859 ; ports fermés vérifiés ; 8171-8173 répondent 200 après coup). 0 mot de passe volontairement faux sur les serveurs partagés. Aucun fichier de dépôt modifié (git status vide sur les 5 dépôts).
CE QUI TIENT (LATEST = MAIN sauf mention) : cloisonnement du serveur courrier — 7 profils, 97 courriers référencés, WebDAV = XML-RPC partout (97/97/95/93/94/92/92), 0 fuite, 0 manque ; courrier confidentiel invisible = 404 sur tous les verbes d'accès. Lecture : 73/73 pièces servies identiques à l'empreinte en base. PUT = nouvelle version, auteur et audit « webdav ». Droits d'écriture par profil corrects (403). Courrier archivé et pièce finalisée réellement figés (423). 180 requêtes hostiles par ligne : 5xx seulement sur %00 et HTTP/1.0 sans Host. 49 Mo accepté et relu à l'identique, 51 Mo refusé ; PUT chunked correct ; 12 formes d'Authorization mal formées → 401 ; clé d'API LATEST correcte.
PORTAGE CLARKE → LATEST : ma copie chargée (preuve au journal), 30 tests exécutés (17 réseau + 13 service), 0 échec, 0 erreur, deux exécutions (54 s et 53 s). Aucun test à adapter au commit 0dfde56, aucun défaut LATEST révélé. Le fichier CLARKE contient 17 tests réseau, pas 34 (« 34 » est le compteur odoo.tests.stats du module).
CE QUI NE TIENT PAS, par priorité demandée : (1) FUITE : référence et objet des courriers confidentiels/secrets lisibles par des comptes sans accès via le dossier miroir ECM (MAIN, LATEST, code RECETTE). (2) VERROU FACTICE (documenté « consultatif ») : sous le verrou de A, B écrase (204) et supprime (204) ; jamais de 423. (3) COURRIER FIGÉ : rejeté (rj) ou à l'étape Signature, les pièces restent remplaçables et supprimables par agent/admin. (4) AUDIT : DELETE et MOVE ne laissent aucune trace sur la pièce ; et un PUT acquitté 204 peut n'être ni enregistré ni tracé quand deux écritures de la même pièce se chevauchent (LATEST : envoi lent de 5 s chevauché = perdu 2 fois sur 2 ; MAIN/RECETTE : seulement en quasi-simultané, 6 à 9 tours sur 15).
Hors priorités mais le plus visible : 55 des 126 pièces de démonstration (43,7 %) sont illisibles par GET/HEAD sur toutes les lignes (connexion coupée dès qu'un nom contient un caractère hors ISO-8859-1, tiret cadratin en tête).
DIFFÉRENCES ENTRE LIGNES : MAIN annonce Content-Length 0 sur HEAD (73/73), corrigé LATEST ; LATEST authentifie en 0,02 s contre 0,4 s (cache) mais c'est la seule ligne qui perd l'envoi lent chevauché ; RECETTE renvoie 500 au lieu de 403 aux profils en lecture seule (DELETE, MOVE, PUT nouveau), refuse .txt, et est la seule à refuser (415) le PUT de type formulaire que MAIN/LATEST stockent VIDE avec 201.
RÉSIDUS LAISSÉS (objets L6 uniquement) : sur dav_latest et dav_main, 5 courriers COUR-2026-0288 à 0292 avec leurs pièces d'essai, des jumeaux ECM vides en corbeille et les lignes d'audit correspondantes ; bases privées conservées comme preuve : dav_l6_lat, dav_l6_main, dav_l6_rec, t_l6_portage, t_l6_portage2.
Traces (3,1 Mo, commande curl équivalente pour chaque requête) : /tmp/claude-0/s/497757247712/scratchpad/live/courrier/traces/

Contrôles : 21 OK, 17 KO, 15 PARTIEL, 2 NON TESTABLE (total 55).

#### courrier D01 — majeur — défaut

**Fuite de confidentialité : référence et objet des courriers confidentiels/secrets visibles par le dossier miroir ECM**

- **Lignes touchées.** MAIN, LATEST (serveurs partagés) ; code RECETTE (clone privé)
- **Point d'entrée.** ecm (le serveur courrier, lui, est étanche)
- **Effet pour l'utilisateur.** Un agent, un assistant, un auditeur ou un archiviste à qui un courrier CONF ou SECRET est refusé apprend quand même qu'il existe, sa référence, et son objet (ex. « Facture F-2026-9073 — nettoyage des locaux » pour un courrier SECRET) : la référence par l'Explorateur sur /webdav/aite_ecm/Courrier/<année>/, l'objet par la fiche du dossier ECM (XML-RPC ou interface). Le contenu des pièces n'est pas exposé (jumeaux ni listés ni lisibles).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_ecm/models/aite_courrier_document.py:29 (dossier créé en sudo) et :45-46 (name = référence, description = courrier.subject) ; aucune règle d'accès sur aite.ecm.folder ne reprend la confidentialité du courrier. Mêmes lignes sur MAIN et RECETTE.
- **Reproduction.**

```
curl -s -u demo.agent2:<mot de passe> -X PROPFIND -H 'Depth: 1' http://localhost:8172/webdav/aite_ecm/Courrier/2026/ | grep -o 'COUR-2026-0034' | sort -u   # -> COUR-2026-0034
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent2:<mot de passe> -X PROPFIND -H 'Depth: 0' http://localhost:8172/webdav/aite_courrier/COUR-2026-0034/   # -> 404
/home/user/odoo-venv/bin/python -c "import xmlrpc.client as x; u='http://localhost:8172'; db='dav_latest'; uid=x.ServerProxy(u+'/xmlrpc/2/common').authenticate(db,'demo.agent2','<mot de passe>',{}); m=x.ServerProxy(u+'/xmlrpc/2/object'); print(m.execute_kw(db,uid,'<mot de passe>','aite.courrier','search_count',[[('reference','=','COUR-2026-0034')]]), m.execute_kw(db,uid,'<mot de passe>','aite.ecm.folder','search_read',[[('name','=','COUR-2026-0034')]],{'fields':['name','description']}))"   # -> 0 puis le dossier avec description = objet du courrier
# MAIN : mêmes commandes avec 8171 et dav_main
```

#### courrier D02 — majeur — restriction voulue

**Verrou factice : LOCK répond toujours 200 avec un jeton, rien n'est verrouillé**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Documenté (« Verrou consultatif (jeton non persisté) ») mais le serveur annonce DAV: 1, 2 et délivre un jeton : Word, LibreOffice ou l'Explorateur croient détenir un verrou exclusif. Pendant que A édite, B peut verrouiller à son tour (200), enregistrer (204 : sa version passe devant, celle de A reste dans l'historique) et supprimer la pièce (204 : la pièce et ses 4 versions disparaissent, A obtient 404), sans jeton ou avec un jeton inventé. Aucun 423 n'est jamais émis pour un verrou d'utilisateur ; faute d'ETag, pas de détection de conflit non plus.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:266-282 (LOCK fabrique un jeton sans rien enregistrer, UNLOCK rend 204 sans rien vérifier) ; /home/user/wt/latest/addons/aite_courrier_webdav/docs/WEBDAV.md:44. Aucun verbe d'écriture ne lit l'en-tête If.
- **Reproduction.**

```
U=http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-verrou-demo.docx
printf 'version de A' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - $U   # 201
curl -s -i -u demo.agent1:<mot de passe> -X LOCK -H 'Content-Type: text/xml' -H 'Timeout: Second-3600' --data-binary "<?xml version='1.0'?><D:lockinfo xmlns:D='DAV:'><D:lockscope><D:exclusive/></D:lockscope><D:locktype><D:write/></D:locktype></D:lockinfo>" $U | head -1   # 200 + Lock-Token
printf 'version de B' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent2:<mot de passe> -T - $U   # 204 (attendu 423)
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent2:<mot de passe> -X DELETE $U   # 204 (attendu 423)
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> $U   # 404
```

#### courrier D03 — majeur — défaut

**Écriture possible sur un courrier figé : rejeté (rj) ou à l'étape Signature, les pièces restent remplaçables et supprimables**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Après le rejet d'un courrier (état final), un agent ou l'administrateur fonctionnel peut encore remplacer une pièce (204), en ajouter (201), la renommer (201) ou la supprimer (204) par WebDAV ; idem pendant l'étape Signature, où la pièce soumise au signataire peut être changée ou supprimée. Combiné à D04, la suppression ne laisse pas de trace sur la pièce. L'archivé (ar) et la pièce finalisée sont, eux, correctement figés (423). Règle identique à celle de l'interface d'après le code (non essayé dans l'interface) : c'est une lacune de la règle GED que WebDAV rend facile à exploiter.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_ged/models/aite_courrier_document.py:152-158 : is_locked ne couvre que document.state final/archived et courrier.state == 'ar' ; ni 'rj' ni l'étape Signature. Le circuit, lui, dit « Un courrier archivé ou rejeté n'autorise aucune action » (aite_courrier_validation/models/aite_courrier.py, _user_can_act).
- **Reproduction.**

```
# COUR-2026-0290 = mon courrier rejeté (rj), COUR-2026-0291 = à l'étape Signature, COUR-2026-0289 = archivé (témoin)
printf '%%PDF-1.4 apres rejet\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - http://localhost:8172/webdav/aite_courrier/COUR-2026-0290/L6-ajout-apres-rejet.pdf   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X DELETE http://localhost:8172/webdav/aite_courrier/COUR-2026-0290/L6-ajout-apres-rejet.pdf   # 204
printf '%%PDF-1.4 pendant signature\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - http://localhost:8172/webdav/aite_courrier/COUR-2026-0291/L6-projet-a-signer.pdf   # 204 (ou 201)
printf '%%PDF-1.4 x\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - http://localhost:8172/webdav/aite_courrier/COUR-2026-0289/L6-x.pdf   # 423 (témoin archivé)
```

#### courrier D04 — majeur — défaut

**Perte de trace d'audit : DELETE et MOVE ne laissent aucune entrée sur la pièce du courrier**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** La documentation promet « Chaque opération réseau est journalisée dans l'audit AITE Courrier avec source='webdav' ». Or supprimer une pièce par WebDAV ne crée aucune entrée « Suppression pièce jointe » : il ne reste qu'un « Mise à la corbeille » sur le jumeau ECM, dont le détail ne cite que DOC-…, sans nom de pièce ni courrier. Renommer une pièce ne crée aucune entrée. Un auditeur ne peut pas établir qui a supprimé ou renommé quelle pièce de quel courrier. Même manque par l'interface (essai P7) : le défaut est dans le modèle, WebDAV l'expose.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:264 (document.unlink() : les versions partent par cascade SQL, donc le unlink Python qui journalise, aite_courrier_ged/models/aite_courrier_document_version.py:64-81, n'est jamais appelé) et :287-289 (document.write({'name': …}) sans appel à _log). Promesse : docs/WEBDAV.md:62-66. RECETTE : mêmes fonctions, lignes 269 et 294.
- **Reproduction.**

```
R=http://localhost:8172/webdav/aite_courrier/COUR-2026-0288
printf '%%PDF-1.4 x\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - $R/L6-audit-demo.pdf   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X MOVE -H "Destination: $R/L6-audit-demo2.pdf" $R/L6-audit-demo.pdf   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X DELETE $R/L6-audit-demo2.pdf   # 204
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_latest -c "select id, name, source, model_name, res_id, detail from aite_courrier_audit_log order by id desc limit 6"   # PUT tracé ; rien pour MOVE ; pour DELETE seulement « Mise à la corbeille » sur aite.ecm.document
```

#### courrier D05 — majeur — défaut

**PUT acquitté 204 mais ni enregistré ni tracé quand deux écritures de la même pièce se chevauchent**

- **Lignes touchées.** LATEST (y compris envoi lent chevauché) ; MAIN et RECETTE (quasi-simultané seulement) — mesuré sur clones privés
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** L'utilisateur reçoit un succès alors que sa version n'existe pas : ni version, ni pièce jointe, ni ligne d'audit. LATEST : il suffit qu'un collègue enregistre la même pièce pendant qu'un envoi est en cours (2 Mo en 5 s : perdu 2 fois sur 2) ; le verrou étant factice (D02), rien n'empêche ce chevauchement. MAIN et RECETTE : seulement si les deux enregistrements tombent dans la même fraction de seconde (6 à 9 tours sur 15 en essai forcé), cas rare pour des humains, plausible pour des scripts. Un envoi lent traversant un mandataire qui met le corps en tampon retombe dans le cas rare.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_ecm/models/aite_courrier_document.py:122-128 : _ecm_try_sync enveloppe la synchro ECM dans un savepoint et avale toute exception ; l'entrée du savepoint vide les écritures en attente (/home/user/odoo18/odoo/sql_db.py:123-126), l'échec PostgreSQL « could not serialize access due to concurrent update » y est donc avalé, la réessai automatique d'Odoo ne se déclenche pas, la transaction avortée est annulée en silence au COMMIT et le contrôleur a déjà répondu 204. Preuve : nombre d'avertissements « [courrier→ecm] … could not serialize » = nombre de PUT perdus (57/57, 13/13, 17/17), 0 erreur 5xx. Même code sur MAIN (:122-128) et RECETTE (:117-123). Aggravation propre à LATEST, cause probable non isolée par un essai : /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129-134 interroge la base sur le curseur de la requête avant la lecture du corps, ce qui fige l'instantané de la transaction pour toute la durée de l'envoi.
- **Reproduction.**

```
# instance privée LATEST : bash /tmp/claude-0/s/497757247712/scratchpad/env/clone.sh latest <base_privée> 8350 ; REF = un courrier en cours à soi
U=http://localhost:8350/webdav/aite_courrier/$REF/L6-lent.pdf
printf '%%PDF-1.4 v0\n' > 0.pdf ; ( printf '%%PDF-1.4 A\n' ; head -c 2097152 /dev/urandom ) > A.pdf ; printf '%%PDF-1.4 B\n' > B.pdf
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T 0.pdf $U   # 201
curl -s -o /dev/null -w 'A %{http_code}\n' --limit-rate 400k -u demo.agent1:<mot de passe> -T A.pdf $U & sleep 2 ; curl -s -o /dev/null -w 'B %{http_code}\n' -u demo.agent2:<mot de passe> -T B.pdf $U ; wait   # B 204 puis A 204
curl -s -u demo.agent1:<mot de passe> $U | head -c 11   # -> contenu de B : la version de A n'existe pas
# scripts employés : bash /tmp/claude-0/s/497757247712/scratchpad/live/courrier/p5d_envoi_lent.sh 8350 dav_l6_lat COUR-2026-0305 run1 ; /home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/courrier/p5_concurrence.py PLATEST 15 2 run1
```

#### courrier D06 — bloquant — défaut

**GET et HEAD coupés sans réponse pour toute pièce dont le nom sort de l'ISO-8859-1 (tiret cadratin, œ, etc.)**

- **Lignes touchées.** MAIN, LATEST (serveurs partagés) ; RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** 55 des 126 pièces de démonstration (43,7 %) ne peuvent être ni ouvertes ni copiées par WebDAV, quel que soit le client : curl « (52) Empty reply from server », rclone « failed to open source object … EOF » ; l'Explorateur ou Word recevront une erreur réseau. Le fichier apparaît pourtant dans la liste (PROPFIND 207) et peut être déposé (PUT 201). Le nommage de démonstration « Objet — détail » le déclenche systématiquement ; tout caractère hors Latin-1 suit le même chemin (essayés : —, œ, japonais ; l'apostrophe typographique n'a pas été essayée).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:204 : ('Content-Disposition', 'attachment; filename="%s"' % data['filename']) place le nom brut dans un en-tête que le serveur HTTP encode en latin-1 : UnicodeEncodeError dans send_header après l'envoi de la ligne de statut, connexion fermée. Même ligne sur MAIN (:206) et RECETTE (:205) ; HEAD passe par le même code.
- **Reproduction.**

```
curl -sS -i -m 60 -u demo.admin:<mot de passe> 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0003/Mise%20en%20demeure%20%E2%80%94%20facture%20N-2025-6874.pdf'   # curl: (52) Empty reply from server
curl -sS -I -m 60 -u demo.admin:<mot de passe> 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0003/Mise%20en%20demeure%20%E2%80%94%20facture%20N-2025-6874.pdf'   # idem
# MAIN : même URL sur le port 8171, même résultat ; journal : grep -a 'UnicodeEncodeError' /tmp/claude-0/s/497757247712/scratchpad/env/server_latest.log
```

#### courrier D07 — mineur — défaut

**MOVE : répond 201 sans faire ce qui est demandé (extension ignorée, homonymes créés, Overwrite ignoré)**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Renommer x.pdf en x.docx : succès annoncé, mais la pièce reste x.pdf et l'adresse .docx répond 404 (l'Explorateur affiche un nom qui n'existe pas). Renommer vers un nom déjà pris, même avec Overwrite: F : 201 au lieu de 412, et le courrier contient deux pièces de même nom dont une seule reste atteignable par WebDAV. Tout client qui enregistre par « fichier temporaire puis renommage par-dessus » laisserait des doublons (Overwrite: T non exécuté, déduit du code).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:287-289 (base_name = new_name.rsplit('.', 1)[0] ; document.write({'name': base_name}) : extension jetée, aucun contrôle d'homonyme) ; /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:255-261 (toujours 201, en-tête Overwrite jamais lu).
- **Reproduction.**

```
R=http://localhost:8172/webdav/aite_courrier/COUR-2026-0288
printf '%%PDF-1.4 a\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - $R/L6-m1.pdf   # 201
printf '%%PDF-1.4 b\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - $R/L6-m2.pdf   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X MOVE -H 'Overwrite: F' -H "Destination: $R/L6-m2.pdf" $R/L6-m1.pdf   # 201 (attendu 412)
curl -s -u demo.agent1:<mot de passe> -X PROPFIND -H 'Depth: 1' $R/ | grep -o 'href>[^<]*L6-m2.pdf' | wc -l   # 2
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X MOVE -H "Destination: $R/L6-m2.docx" $R/L6-m2.pdf   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> $R/L6-m2.docx   # 404
```

#### courrier D08 — mineur — défaut

**PUT de type formulaire : 201 et pièce stockée VIDE**

- **Lignes touchées.** MAIN, LATEST (corrigé dans le code RECETTE : 415, vérifié sur clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Un dépôt par script avec curl -X PUT -d ou --data-binary sans Content-Type explicite (curl envoie alors application/x-www-form-urlencoded) est acquitté 201 mais la pièce créée fait 0 octet (26 octets envoyés, 0 stocké). Les clients WebDAV usuels (Explorateur, Office, Finder, rclone) n'envoient pas ce type : seuls les dépôts scriptés sont touchés, mais sans aucun signal d'erreur. Le correctif existe dans RECETTE et manque à MAIN et LATEST.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:242-245 : request.httprequest.get_data() rend vide quand l'analyseur de formulaires d'Odoo a déjà consommé le corps. RECETTE : /home/user/AITE-COURRIER/addons/aite_courrier_webdav/controllers/webdav.py:242-261 (_request_body lève WebdavUnsupportedMedia).
- **Reproduction.**

```
U=http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-form-demo.txt
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X PUT --data-binary 'contenu=important&ligne=2' $U   # 201
curl -s -u demo.agent1:<mot de passe> $U | wc -c   # 0
```

#### courrier D09 — mineur — défaut

**MAIN : HEAD annonce Content-Length: 0 pour tout fichier**

- **Lignes touchées.** MAIN (corrigé sur LATEST et dans RECETTE)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Tout client qui dimensionne un fichier par HEAD le croit vide : 73 fichiers non vides sur 73. Le commentaire du correctif LATEST cite Word ; je n'ai pas pu le vérifier faute de client Windows sur le banc. rclone et les clients qui lisent getcontentlength dans PROPFIND ne sont pas touchés (PROPFIND donne la bonne taille).
- **Cause.** /home/user/wt/main/addons/aite_courrier_webdav/controllers/webdav.py:212-215 : _handle_head appelle _handle_get puis response.set_data(b''), ce qui recalcule Content-Length à 0.
- **Reproduction.**

```
curl -s -I -u demo.admin:<mot de passe> http://localhost:8171/webdav/aite_courrier/COUR-2026-0288/L6-rapport.pdf | grep -i content-length   # Content-Length: 0
curl -s -I -u demo.admin:<mot de passe> http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-rapport.pdf | grep -i content-length   # taille réelle
```

#### courrier D10 — mineur — défaut

**RECETTE : 500 au lieu de 403 quand un profil en lecture seule tente d'écrire**

- **Lignes touchées.** RECETTE (clone privé du code 0b812b3) ; MAIN et LATEST répondent 403
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Un gestionnaire, assistant, comptable, signataire, archiviste ou auditeur qui tente un dépôt nouveau, une suppression ou un renommage reçoit « erreur serveur » au lieu de « accès refusé » ; chaque tentative écrit une trace Python « erreur inattendue » au journal. Rien n'est modifié (vérifié).
- **Cause.** /home/user/AITE-COURRIER/addons/aite_courrier_webdav/controllers/webdav.py:65-67 : dispatch rattrape WebdavError puis Exception → 500, sans le « except AccessError » présent sur LATEST (controllers/webdav.py:65) et MAIN (:64). L'AccessError vient de aite_courrier_ecm/models/aite_courrier_document.py:163 (unlink) et :135 (write).
- **Reproduction.**

```
# sur un clone privé RECETTE (bash /tmp/claude-0/s/497757247712/scratchpad/env/clone.sh recette <base_privée> 8353), courrier en cours COUR-2026-0012 :
curl -s -o /dev/null -w '%{http_code}\n' -u demo.audit:<mot de passe> -X DELETE http://localhost:8353/webdav/aite_courrier/COUR-2026-0012/L6-nouvelle.pdf   # 500 (LATEST : 403)
printf '%%PDF-1.4 x\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.manager1:<mot de passe> -T - http://localhost:8353/webdav/aite_courrier/COUR-2026-0012/L6-par-manager.pdf   # 500 (LATEST : 403)
```

#### courrier D11 — mineur — défaut

**Fichiers temporaires des clients : ~$x.docx et ._x.pdf deviennent des pièces GED**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Le fichier propriétaire de Word (~$nom.docx) et le fichier AppleDouble du Finder (._nom.pdf) sont acceptés (201) et enregistrés comme pièces du courrier, avec version, jumeau ECM et ligne d'audit. Les autres fichiers temporaires (.tmp, .DS_Store, Thumbs.db, desktop.ini, verrou LibreOffice) sont refusés 409 par simple effet de la liste d'extensions : un client qui enregistre par fichier .tmp puis renommage verra son enregistrement échouer (non vérifié avec un vrai client).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:216-245 (put_file) : aucun filtre sur les noms temporaires ; seul le contrôle d'extension de aite_courrier_ged/models/aite_courrier_document.py (ALLOWED_EXTENSIONS) s'applique.
- **Reproduction.**

```
printf 'x' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/%7E%24L6-demo.docx'   # 201
printf 'x' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/._L6-demo.pdf'   # 201
printf 'x' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - 'http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-demo.tmp'   # 409
```

#### courrier D12 — mineur — défaut

**Chaque PUT refusé (409 ou 423) laisse un jumeau ECM vide en corbeille et 2 lignes d'audit, y compris sur un courrier archivé**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Un dépôt refusé (extension interdite, courrier archivé) n'est pas sans effet : un document ECM fantôme est créé puis mis en corbeille, avec « Création document » et « Mise à la corbeille » au journal d'audit (source webdav). 20 fantômes comptés en corbeille sur LATEST pour mes seuls courriers 315 et 316, dont 2 rattachés au courrier archivé après son archivage. Un client qui réessaie en boucle (fichiers temporaires refusés) remplit la corbeille ECM et le journal.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:227-244 : put_file crée le document avant toute validation (:227), puis le supprime en cas de verrou (:232), d'AccessError (:239) ou de ValidationError (:243) ; le pont ECM a déjà créé le jumeau à la création et le unlink le met en corbeille ; le contrôleur rattrape l'erreur, donc la transaction est validée.
- **Reproduction.**

```
printf 'x' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-refus.exe   # 409
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_latest -c "select id, name, source, model_name, res_ref from aite_courrier_audit_log order by id desc limit 2"   # Mise à la corbeille + Création document (aite.ecm.document, webdav)
```

#### courrier D13 — mineur — défaut

**Pièces homonymes par PUT simultanés du même nouveau nom ; pièce au nom vide par PUT de « .pdf »**

- **Lignes touchées.** LATEST (clone privé) ; même code modèle sur MAIN
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** 8 dépôts simultanés du même nouveau fichier créent 4 pièces de même nom (une seule atteignable par WebDAV) : cas d'un client ou d'un script qui renvoie un PUT en parallèle. Un fichier nommé « .pdf » est accepté (201) et crée une pièce sans nom que GET ne retrouve pas (404) ; chaque nouvel essai en crée une autre.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:222-228 : recherche par nom puis création sans contrainte d'unicité (courrier, nom) ; :225 base_name = filename.rsplit('.', 1)[0] rend une chaîne vide pour « .pdf ».
- **Reproduction.**

```
# clone privé LATEST, REF = courrier en cours à soi
printf '%%PDF-1.4 x\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - http://localhost:8350/webdav/aite_courrier/$REF/.pdf   # 201
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> http://localhost:8350/webdav/aite_courrier/$REF/.pdf   # 404
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/courrier/p_latest.py PLATEST P5   # P5a : 4 homonymes
```

#### courrier D14 — mineur — restriction voulue

**Blocage d'authentification par adresse IP : après le seuil d'échecs, tous les comptes de la même adresse reçoivent 401 pendant 60 s**

- **Lignes touchées.** MAIN (tous les comptes) ; LATEST (seulement les comptes non authentifiés depuis moins de 300 s)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Mécanisme standard d'Odoo, compté par adresse source. Un seul poste dont le mot de passe enregistré est périmé (le client Windows réessaie tout seul) suffit à faire répondre 401 à tous les utilisateurs vus sous la même adresse pendant 60 s, renouvelé tant que le poste insiste : cas d'un mandataire inverse sans proxy_mode, ou d'un site derrière une seule adresse. Le 401 est indiscernable d'un mauvais mot de passe : les clients redemandent les identifiants. Seuil du banc : 10 échecs ; valeur par défaut d'Odoo : 5. Le cache de LATEST protège les sessions en cours.
- **Cause.** /home/user/odoo18/odoo/addons/base/models/res_users.py (_assert_can_auth, _on_login_cooldown : compteur par request.httprequest.remote_addr) ; paramètres base.login_cooldown_after=10 et base.login_cooldown_duration=60 sur les bases du banc. Atténuation LATEST : /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:129-134 (cache).
- **Reproduction.**

```
# instances privées uniquement (rafale interdite sur les serveurs partagés)
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/courrier/p1e_cooldown.py PMAIN run1   # 12 échecs puis V1 401, V2 401 jusqu'à t+60 s
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/courrier/p1e_cooldown.py PLATEST run1   # V1 (en cache) 207, V2 401 jusqu'à t+60 s
```

#### courrier D15 — info — restriction voulue

**LATEST : l'ancien mot de passe reste accepté jusqu'à 300 s après son changement**

- **Lignes touchées.** LATEST
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Après un changement de mot de passe (ou la révocation d'une clé d'API), l'ancien secret ouvre encore WebDAV pendant 5 minutes au plus sur le processus qui l'a mis en cache. Documenté dans l'en-tête du module. Un compte désactivé est, lui, refusé immédiatement (vérifié). Le cache est par processus : comportement en déploiement multi-processus non essayé.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_base/tools/webdav_auth.py:33 (TTL = 300) et :129-134 (revérifie seulement que le compte est actif).
- **Reproduction.**

```
/home/user/odoo-venv/bin/python /tmp/claude-0/s/497757247712/scratchpad/live/courrier/p1_auth.py PLATEST   # P1d sur clone privé : ancien mot de passe 207 juste après le changement, compte désactivé 401
```

#### courrier D16 — mineur — non-conformité sans impact connu

**Ni ETag, ni réponse 304, ni Range**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Aucun blocage observé : rclone s'appuie sur taille et date, et un client qui demande une plage reçoit légitimement le fichier entier. Conséquences réelles : pas de reprise d'un téléchargement interrompu (un fichier de 49 Mo repart de zéro), chaque rafraîchissement retélécharge tout, et aucun client ne peut détecter par If-Match qu'un collègue a modifié la pièce entre-temps (aggrave D02).
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:196-208 (_handle_get : ni ETag, ni lecture de If-None-Match, If-Modified-Since ou Range) ; getetag absent des propriétés PROPFIND.
- **Reproduction.**

```
U=http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-rapport.pdf
curl -s -I -u demo.admin:<mot de passe> $U | grep -i -c etag   # 0
curl -s -o /dev/null -w '%{http_code} %{size_download}\n' -u demo.admin:<mot de passe> -H 'Range: bytes=0-9' $U   # 200 et taille entière
curl -s -o /dev/null -w '%{http_code}\n' -u demo.admin:<mot de passe> -H 'If-None-Match: *' $U   # 200
```

#### courrier D17 — info — non-conformité sans impact connu

**Écarts à la RFC 4918 sans effet constaté : Depth infinity traité comme 1, corps XML jamais lu, succès sur ressource inexistante pour LOCK, UNLOCK et PROPPATCH**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Aucun client connu gêné : l'arborescence n'a que deux niveaux, donc Depth 1 suffit ; ne pas analyser le XML rend le serveur insensible aux corps hostiles (billion laughs, XXE : 207 sans effet). Seul effet possible : un client qui teste l'existence d'un fichier par LOCK ou PROPPATCH obtiendrait un faux succès ; LOCK sur un nom inexistant ne crée pas la ressource vide que la RFC prévoit.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/controllers/webdav.py:188-194 (depth = 0 si « 0 », sinon 1 ; corps ignoré), :266-282 (LOCK/UNLOCK sans contrôle d'existence), :284-292 (PROPPATCH toujours 207).
- **Reproduction.**

```
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X PROPPATCH http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-inexistant.pdf   # 207 (attendu 404)
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X LOCK http://localhost:8172/webdav/aite_courrier/COUR-9999-0000/x.pdf   # 200
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X PROPFIND -H 'Depth: infinity' http://localhost:8172/webdav/aite_courrier/   # 207
```

#### courrier D18 — info — défaut

**Octet NUL (%00) dans la référence ou le nom : 500**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Aucun client réel n'envoie %00 ; seul un balayage automatique le fait. C'est la seule entrée du module qui produit un 500 sur 180 requêtes hostiles par ligne ; aucune fuite d'information dans la réponse, une trace Python au journal.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_webdav/models/aite_courrier_webdav.py:101 (_courrier_by_reference passe la chaîne à PostgreSQL, qui refuse NUL) et, pour PUT, aite_courrier_ged/models/aite_courrier_document.py:147 (create) ; rattrapé par le garde-fou controllers/webdav.py:69 → 500 au lieu de 400.
- **Reproduction.**

```
curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -X PROPFIND -H 'Depth: 0' 'http://localhost:8172/webdav/aite_courrier/COUR%00-2026/'   # 500
```

#### courrier D19 — info — non-conformité sans impact connu

**Requête HTTP/1.0 sans en-tête Host : 500 (cœur Odoo, hors module)**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** les deux
- **Effet pour l'utilisateur.** Aucun client WebDAV actuel ne parle HTTP/1.0 sans Host. Le 500 vient d'Odoo lui-même, avant d'atteindre le module : même réponse sur /web/login et sur /webdav/aite_ecm. Signalé pour qu'il ne soit pas imputé au WebDAV.
- **Cause.** /home/user/odoo18/odoo/http.py:1748 (KeyError: 'HTTP_HOST').
- **Reproduction.**

```
printf 'PROPFIND /webdav/aite_courrier/ HTTP/1.0\r\n\r\n' | nc -w 5 localhost 8172 | head -1   # HTTP/1.0 500
```

#### courrier D20 — info — défaut

**Historique gonflé et fil muet : un PUT identique crée une version, le PUT à 0 octet du Finder crée une v1 vide, aucun message au fil du courrier**

- **Lignes touchées.** MAIN, LATEST, RECETTE (clone privé)
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Chaque enregistrement sans changement ajoute une version ; la séquence du Finder (PUT vide puis PUT du contenu) donne une v1 de 0 octet suivie de la vraie v2. Les abonnés du courrier ne voient rien dans le fil : la seule trace d'un dépôt WebDAV est le journal d'audit. Même comportement que le dépôt par l'interface d'après le code.
- **Cause.** /home/user/wt/latest/addons/aite_courrier_ged/models/aite_courrier_document.py:206-256 (add_version : ni comparaison d'empreinte avec la dernière version, ni message_post).
- **Reproduction.**

```
U=http://localhost:8172/webdav/aite_courrier/COUR-2026-0288/L6-redite.pdf
for i in 1 2 3; do printf '%%PDF-1.4 meme contenu\n' | curl -s -o /dev/null -w '%{http_code}\n' -u demo.agent1:<mot de passe> -T - $U; done   # 201, 204, 204
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_latest -Atc "select version_count from aite_courrier_document where name='L6-redite'"   # 3
```

#### courrier D21 — info — limite du banc

**Banc sans client Windows, Office ni Finder, et sans module de signature**

- **Lignes touchées.** MAIN, LATEST, RECETTE
- **Point d'entrée.** courrier
- **Effet pour l'utilisateur.** Les effets sur Word, l'Explorateur et le Finder de D02 (verrou), D09 (HEAD à 0 sur MAIN) et D11 (fichiers .tmp refusés) sont déduits des requêtes que ces clients émettent, pas observés avec eux ; seuls curl et rclone ont été employés. « En cours de signature » n'a pu être essayé que comme étape « Signature » du circuit.
- **Cause.** non recherchée (contrainte d'environnement : aite_courrier_sign et aite_courrier_sign_oca non installés ; pas de poste Windows ni macOS)
- **Reproduction.**

```
PGPASSWORD=odoo psql -h localhost -U odoo -d dav_latest -Atc "select name, state from ir_module_module where name like 'aite_courrier_sign%'"   # non installés
```

**Non fait dans cette campagne**

- Clients réels Windows (Explorateur, lecteur réseau, Word/Excel), macOS Finder et montage davfs2 : absents du banc. Les essais emploient curl, rclone et des requêtes HTTP brutes ; l'effet de D02, D09 et D11 sur ces clients n'est pas observé.
- Signature par le module aite_courrier_sign : module non installé sur les bases du banc ; seul l'état « étape Signature du circuit » a été essayé.
- Règle « membre du service destinataire » d'un courrier confidentiel : aucun hr.employee lié aux comptes de démonstration ; non créé (il aurait fallu modifier les comptes de démonstration, ou le faire sur clone privé : pas fait faute de temps).
- RECETTE partagée (8173) : aucune écriture, par consigne. Tout ce qui est dit de l'écriture, du verrou, des états figés et de la fuite ECM sur RECETTE vient d'un clone privé du même code (dav_l6_rec, port 8353), pas du serveur partagé. La comparaison d'arborescence par profil (C1) n'a pas été faite sur RECETTE.
- Base « courrier seul » sans le pont ECM (t_l6_couronly, port 8354) : non construite. Deux points restent donc déduits du code et non mesurés : sans le pont, DELETE ne laisserait aucune trace d'audit du tout ; sans le pont, la réessai automatique d'Odoo éviterait la perte d'écriture D05.
- D05 : la cause de l'aggravation propre à LATEST (instantané de transaction pris avant la lecture du corps) est une lecture de code, non isolée par un essai ; le cas d'un compte absent du cache et un déploiement multi-processus ou derrière un mandataire qui met le corps en tampon n'ont pas été essayés.
- D03 : l'écriture sur un courrier rejeté ou à l'étape Signature n'a pas été rejouée dans l'interface ; l'identité de règle avec l'interface vient du champ is_locked partagé.
- MOVE vers un nom existant avec Overwrite: T : non exécuté (seul Overwrite: F l'a été) ; le résultat annoncé vient du code, qui ne lit pas l'en-tête.
- Nom de fichier avec apostrophe typographique (U+2019) : non essayé ; D06 a été vérifié avec le tiret cadratin, œ et le japonais.
- Blocage d'authentification (D14) : une seule exécution par ligne (LATEST et MAIN privés), non rejoué ; non essayé sur le clone RECETTE.
- Gros fichiers, PUT chunked, noms hostiles et comparaison avec la suppression par l'interface (P2, P3, P4, P7) : exécutés sur le clone LATEST seulement, pas sur MAIN ni RECETTE.
- PUT avec le bon jeton de verrou dans l'en-tête If : non essayé (essayé sans jeton et avec un jeton inventé : 204 dans les deux cas).
- Charge : pas d'essai au-delà de 8 requêtes simultanées ; pas de mesure avec un courrier portant des centaines de pièces.
- Nettoyage non fait, volontairement : mes objets L6 restent sur dav_latest et dav_main (courriers COUR-2026-0288 à 0292, pièces d'essai dont des homonymes et des noms spéciaux, jumeaux ECM en corbeille, lignes d'audit, 5 numéros de séquence consommés par base, activités et notifications générées aux étapes du circuit) ; les supprimer aurait ajouté d'autres jumeaux en corbeille et d'autres lignes d'audit. Bases privées non supprimées : dav_l6_lat, dav_l6_main, dav_l6_rec, t_l6_portage, t_l6_portage2.
- Sur le clone privé LATEST uniquement : le mot de passe de demo.assist2 a été changé puis le compte désactivé et réactivé, et une clé d'API de demo.agent1 (expiration 1 jour) a été créée pour l'essai ; la clé a été effacée de mes fichiers et masquée dans les traces. Rien de tel sur les serveurs partagés.

