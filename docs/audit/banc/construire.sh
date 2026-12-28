#!/usr/bin/env bash
# construire.sh <ligne> <port> [demo] : EFFACE puis recrée la base dav_<ligne>, installe 25 modules, démarre le serveur.
# « demo » ajoute le jeu de données du projet et donne le mot de passe demo1234 aux comptes demo.* (admin/admin sinon).
set -u; . "$(dirname "$0")/commun.sh"
L=$1; PORT=$2; DB=dav_$L; LOG=$BANC/construire_$L.log
"$(dirname "$0")/arreter.sh" $PORT
nouvelle_base $L $DB || exit 1
$PY $ODOO $(options $L) -d $DB --without-demo=all -i "$MODS" --stop-after-init --http-port=$PORT --log-level=warn > "$LOG" 2>&1 \
  || { echo "installation en échec, voir $LOG"; exit 1; }
if [ "${3:-}" = demo ]; then
  # Par le script, pas par la tâche planifiée : celle-ci ne se termine jamais (défaut I-05). On la coupe ensuite.
  $PY $ODOO shell $(options $L) -d $DB --no-http --log-level=warn < "$(racine_de $L)/addons/aite_ecm_demo/scripts/seed_demo.py" >> "$LOG" 2>&1 \
    || { echo "jeu de démonstration en échec, voir $LOG"; exit 1; }
  psql -q -h localhost -U odoo_$L $DB -c "UPDATE ir_cron SET active=false WHERE id IN (SELECT res_id FROM ir_model_data WHERE module='aite_ecm_demo' AND name='ir_cron_seed')"
fi
demarrer $L $DB $PORT || exit 1
[ "${3:-}" = demo ] && $PY "$(dirname "$0")/comptes.py" http://localhost:$PORT $DB
exit 0
