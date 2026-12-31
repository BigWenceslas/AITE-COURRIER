# Spécification de tests — aite_ecm_records

| Cas | Attendu |
|---|---|
| T01 Règle applicable | Facture dans « Finance » → règle OHADA 10 ans ; contrat → règle « Contrats » (départ = métadonnée `contrat_date_fin`) ; règle imposée l'emporte |
| T02 Échéance et cycle | Départ « finalisation » + 10 ans → échéance ; document non finalisé → état « utilité courante » en attente du déclencheur ; échéance passée → « échue » ; sort final « conserver » → « conservation définitive » |
| T03 Gel juridique | Gel actif sur un dossier → tous ses documents gelés : modification, corbeille et suppression refusées ; levée → protections retirées |
| T04 Bordereau | « Rassembler » ne prend que les documents échus, à éliminer et non gelés ; validation par un manager ; exécution → documents supprimés, lignes conservées avec empreinte, certificat déposé |
| T05 Protection | Suppression directe d'un document sous conservation refusée (passer par un bordereau) ; document gelé jamais éliminé même dans un bordereau validé |
| T06 Archives physiques | Boîte créée avec code séquentiel, prêt et retour, documents liés |

## Gel juridique (`test_02_hold.py`)

| Cas | Attendu |
|---|---|
| T01-T03 Rattachement | `legal_hold_ids` refusé à tous les rôles, à l'écriture comme à la création ; la copie d'un document gelé est libre |
| T04-T06 Versions | Aucune nouvelle version, même en `sudo` ; copie de préservation PDF/A admise |
| T07-T08 Dépôt | Premier fichier admis dans un dossier gelé, puis figé ; une réservation se libère |
| T10-T11 Gel | État tenu par les deux actions ; périmètre d'un gel actif réservé aux managers et tracé |
| T20-T22 Classement | Pas de sortie par déplacement, suppression ou archivage d'un dossier ; corbeille non purgée, restauration possible |
| T30-T32 Écran et reste | Gel créé, posé et levé depuis la fiche ; motif réservé au manager et figé ; relations figées |

## Sociétés (`test_03_restricted.py`, `TestSlipCompanies`)

| Cas | Attendu |
|---|---|
| T10 Lecture | Une ligne ne se lit que dans la société de son document, avant et après destruction ; documents communs visibles de tous ; certificat dans la même société |
| T11-T12 Bordereau | Ni validation, ni exécution, ni suppression d'un bordereau partiellement masqué ou mêlant deux sociétés ; « Rassembler » ne prend qu'une société |
| T13-T14 Exactitude | Une impression partielle le dit ; société, réserve, empreinte et destruction ne s'écrivent pas |
| T15 Mise à niveau | Une société : les anciennes lignes lui reviennent ; plusieurs : lignes et certificats aux managers |
| T16, T18 Revue | Confiée au responsable, au propriétaire ou à un manager, s'il peut ouvrir le document ; change de main quand il n'y a plus accès |
| T17 Purge | Un document détruit entre-temps compte encore : le bordereau mêlé reste refusé |
