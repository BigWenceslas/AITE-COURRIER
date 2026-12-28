# Banc d'essai Odoo 18 pour AITE Courrier / AITE ECM : variables et fonctions partagées (à sourcer, pas à lancer).
# Conteneur jetable uniquement, jamais une instance réelle : mots de passe triviaux, bases effacées sans confirmation.
#
#   installer.sh                          prépare la machine (relançable)
#   construire.sh <ligne> <port> [demo]   base neuve dav_<ligne>, 25 modules, serveur ; « demo » ajoute le jeu de données
#   cloner.sh <ligne> <base> <port>       copie privée de dav_<ligne>, pour tout essai qui écrit ou supprime
#   tests.sh <ligne> <port> [tags]        base neuve + tests Odoo
#   arreter.sh <port>                     arrête le serveur qui écoute sur ce port
#
# <ligne> : travail (le dépôt tel qu'il est sur le disque), main, latest (claude/amazing-brown-9qymkv),
#           clarke (tests réseau du courrier) ou recette (claude/ecm-webdav-analysis-vy4196).
RACINE=${RACINE:-/home/user}
DEPOT=${DEPOT:-$RACINE/AITE-COURRIER}
BANC=${BANC:-$RACINE/banc}; mkdir -p "$BANC"
PY=$RACINE/odoo-venv/bin/python
ODOO=$RACINE/odoo18/odoo-bin
MODS="aite_courrier_base,aite_courrier_workflow,aite_courrier_core,aite_courrier_validation,aite_courrier_ged,aite_courrier_capture,aite_courrier_ocr,aite_courrier_reponse,aite_courrier_webdav,aite_courrier,aite_courrier_portal,aite_ecm_document,aite_ecm_workflow,aite_ecm_dossier,aite_ecm_share,aite_ecm_api,aite_courrier_ecm,aite_ecm_records,aite_ecm_sae,aite_ecm_webdav,aite_ecm_office,aite_ecm_nextcloud,aite_ecm_nextcloud_courrier,aite_ecm_demo,aite_ecm"
export PGPASSWORD=odoo

racine_de(){ case "$1" in travail) echo "$DEPOT";; *) echo "$RACINE/wt/$1";; esac; }

# Un rôle PostgreSQL par ligne, seul autorisé sur ses bases : XML-RPC db.list() ignore --db-filter, et un serveur
# pourrait sinon ouvrir la base d'une autre ligne avec son propre code.
options(){ echo "--addons-path=$RACINE/odoo18/addons,$RACINE/odoo18/odoo/addons,$(racine_de $1)/addons --db_host=localhost --db_port=5432 --db_user=odoo_$1 --db_password=odoo --data-dir=$RACINE/odoo-data/$1"; }

nouvelle_base(){ # <ligne> <base>
  mkdir -p "$RACINE/odoo-data/$1"
  dropdb -h localhost -U odoo --if-exists $2 >/dev/null 2>&1
  createdb -h localhost -U odoo_$1 -T template0 -E UTF8 --lc-collate=C $2 || return 1
  psql -q -h localhost -U odoo -d postgres -c "REVOKE CONNECT ON DATABASE $2 FROM PUBLIC"
}

demarrer(){ # <ligne> <base> <port> [options odoo]
  # --db_maxconn : PostgreSQL plafonne à 100 connexions ; au-delà, Odoo répond 404 à tout. Donc 6 serveurs au plus.
  local L=$1 DB=$2 PORT=$3 c; shift 3
  nohup setsid $PY $ODOO $(options $L) -d $DB --db-filter="^$DB\$" --http-port=$PORT --gevent-port=$((PORT+1000)) \
    --max-cron-threads=0 --db_maxconn=16 --log-level=info "$@" > "$BANC/serveur_$DB.log" 2>&1 &
  for i in $(seq 1 60); do c=$(curl -s -o /dev/null -m 5 -w '%{http_code}' http://localhost:$PORT/web/login); [ "$c" = 200 ] && break; sleep 1; done
  echo "$DB (code « $L ») : http://localhost:$PORT, /web/login HTTP $c ; journal $BANC/serveur_$DB.log"
  [ "$c" = 200 ]
}
