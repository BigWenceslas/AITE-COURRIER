#!/usr/bin/env bash
# tests.sh <ligne> <port> [tags] [suffixe] : base t_<ligne>_<suffixe> NEUVE, 25 modules, tests Odoo, puis bilan.
# Sans tags : toute la suite (75 s, 263 tests et 0 échec sur « latest » au 27/12/2026).
# WebDAV seul : tests.sh travail 8280 /aite_ecm_webdav,/aite_courrier_webdav webdav
set -u; . "$(dirname "$0")/commun.sh"
L=$1; PORT=$2; TAGS=${3:-$(echo "$MODS" | tr ',' '\n' | sed 's|^|/|' | paste -sd,)}; SUF=${4:-tout}
DB=t_${L}_$SUF; LOG=$BANC/tests_${L}_$SUF.log; DEBUT=$(date +%s)
nouvelle_base $L $DB || exit 1
$PY $ODOO $(options $L) -d $DB --http-port=$PORT --without-demo=all -i "$MODS" --test-enable --test-tags "$TAGS" --stop-after-init --log-level=test > "$LOG" 2>&1
CODE=$?
# Le total vient du bilan d'Odoo ; « odoo.tests.stats » compte en plus deux entrées techniques par classe.
echo "$L/$SUF : $(grep 'odoo.tests.result' "$LOG" | tail -1 | sed -E 's/.*odoo.tests.result: //; s/ when loading.*//'), code $CODE, $(( $(date +%s) - DEBUT )) s ; journal $LOG"
grep -E '(ERROR|FAIL): (setUpClass|Test)' "$LOG" | sed -E 's/^[0-9-]+ [0-9:,]+ [0-9]+ //' | sort -u | head -40
exit $CODE
