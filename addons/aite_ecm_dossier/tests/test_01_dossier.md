# Spécification de tests — aite_ecm_dossier

| Cas | Attendu |
|---|---|
| T01 Création | Référence DOS-AAAA-NNNN ; pièces instanciées depuis le type (5 pour l'agrément fournisseur) ; complétude 0 % |
| T02 Rattachement automatique | Document ECM créé avec `res_model='aite.ecm.dossier'` et le type attendu → première pièce manquante fournie ; complétude recalculée |
| T03 Clôture refusée | Dossier incomplet : `action_close` par un agent → UserError ; manager → OK |
| T04 Circuit | `action_open` lance le circuit du type : étape Instruction, historique créé ; transition par un agent habilité ; retour avec commentaire obligatoire → UserError sans commentaire ; étape finale → `wf_status='done'` |
| T05 Habilitation | Transition « Accorder l'agrément » par un agent (non manager) → AccessError |

## Accès (`test_02_access.py`)

| Cas | Attendu |
|---|---|
| T01-T02 Dossier du personnel | Lecture, écriture, ouverture et création réservées au groupe « Ressources humaines » et aux managers ; refusées aux six autres rôles |
| T03 Autres types | Ouverts tant que leur dossier de classement l'est ; pas de changement vers un type où l'on n'écrit pas |
| T04 Personnes nommées | Lecteur nommé sur le dossier de classement → lit, n'écrit pas |
| T05-T06 Documents | Fermés comme le dossier ; un document rangé ailleurs ne cite pas le nom du dossier |
| T07 Plan de classement | L'archiviste ne s'ouvre pas une branche réservée et ne la déplace pas |
| T08 Circuit | Étape confiée aux seules personnes habilitées |
| T09-T10 Mise à niveau | Droits déjà choisis conservés ; dossier ouvert fermé ; abonnés et activités sans accès retirés |
| T11 Rattachement | Ni pièce ni document ajouté à un dossier fermé, à l'écriture comme à la création |
| T12 Messages | Après reclassement ou déplacement, seuls ceux qui peuvent ouvrir sont notifiés |
| T13-T14 Classement | Personne nommée désactivée → toujours fermé ; pas de sous-dossier ajouté à une branche réservée |
| T15 Étape sans destinataire | Le circuit se lance et le fil le signale |
| T16-T17 Reclassement | Les documents des dossiers du personnel suivent leur type, archivés compris ; ceux qui restent ouverts sont signalés |
| T18 Historique du circuit | Les commentaires du circuit d'un dossier du personnel ne se lisent que par les RH et les managers |
| T19 Pièce fournie | Un document que l'on ne peut pas ouvrir ne se rattache pas à une pièce |
| T20 Dépôt sans lecture | Un dépôt dans un dossier où l'on écrit sans lire fournit la pièce ; le fil cite la référence, pas le titre |
