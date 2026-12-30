# Spécification de tests — aite_ecm_sae (valeur probante)

| Cas | Attendu |
|---|---|
| T01 Scellement | Dépôt de version → sceau `version` avec empreinte du fichier et de l'événement ; finalisation → sceau `final` ; chaînage : chaque sceau porte l'empreinte du précédent |
| T02 Immuabilité | `write` et `unlink` sur un sceau → UserError |
| T03 Vérification saine | `verify_chain` et `verify_documents` ne signalent rien ; `action_verify_integrity` met l'état à « Intègre » et pose un sceau `check` |
| T04 Altération détectée | Contenu de la pièce jointe modifié hors ECM → `verify_documents` signale « contenu modifié » ; charge utile d'un sceau modifiée → `verify_chain` signale « sceau altéré » et « chaînage rompu » |
| T05 Horodatage | Jeton interne reproductible (HMAC) ; jeton falsifié → « horodatage invalide » |
| T06 Export SEDA | Paquet ZIP contenant `manifest.xml` (bien formé, empreintes = fichiers), `content/`, `journal_de_preuve.json`, `LISEZMOI.txt` ; un sceau `export` est posé |

## Accès au journal de preuve (`TestSealAccess`)

| Cas | Attendu |
|---|---|
| T01 Droits | Les six rôles ordinaires ne lisent que les sceaux des documents qu'ils ouvrent ; manager et administrateur les lisent tous ; un agent vérifie toujours l'intégrité |
| T02 Après destruction | Sceaux d'un document ouvert lisibles par tous, d'un document réservé par les managers ; chaîne intacte ; `restricted` non modifiable |
| T03 Sociétés | Sceaux d'une autre société invisibles, avant et après destruction |
| T04 Mise à niveau | Sceaux de documents déjà détruits réservés aux managers, les autres inchangés |
| T05 Anomalies | Un agent voit l'anomalie sur un document fermé, sans sa référence |
| T06 Export | Le paquet produit par un manager n'est ni trouvé ni lu par un archiviste |
