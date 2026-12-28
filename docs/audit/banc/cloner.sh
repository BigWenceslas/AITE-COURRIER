#!/usr/bin/env bash
# cloner.sh <ligne> <base> <port> [options odoo] : copie privée de dav_<ligne> (base et fichiers), servie sur <port>.
# Pour tout essai qui écrit ou supprime, afin de garder dav_<ligne> propre. Efface <base> si elle existe.
set -u; . "$(dirname "$0")/commun.sh"
L=$1; DB=$2; PORT=$3; shift 3
[ "$DB" = "dav_$L" ] && { echo "refus : $DB est la base source de la ligne « $L » ; la copie l'effacerait. Choisis un autre nom (ex. dav_essai), ou relancer.sh pour un simple redémarrage."; exit 1; }
"$(dirname "$0")/arreter.sh" $PORT
nouvelle_base $L $DB || exit 1
pg_dump -h localhost -U odoo_$L --no-owner dav_$L | psql -q -h localhost -U odoo_$L $DB >/dev/null 2>&1
rm -rf "$RACINE/odoo-data/$L/filestore/$DB"
cp -r "$RACINE/odoo-data/$L/filestore/dav_$L" "$RACINE/odoo-data/$L/filestore/$DB" 2>/dev/null
demarrer $L $DB $PORT "$@"
