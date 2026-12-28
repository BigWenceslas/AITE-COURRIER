#!/usr/bin/env bash
# Prépare la machine : paquets, PostgreSQL et ses rôles, Odoo 18 Community, environnement Python, une copie de travail
# par branche comparée. Relançable : ce qui existe est conservé. Compter une à deux minutes.
set -u; . "$(dirname "$0")/commun.sh"
exec > >(tee -a "$BANC/installer.log") 2>&1
etape(){ echo; echo "=== [$(date +%H:%M:%S)] $* ==="; }

etape "paquets"
export DEBIAN_FRONTEND=noninteractive
apt-get update -q 2>&1 | tail -1
apt-get install -y -q libpq-dev libldap2-dev libsasl2-dev libxml2-dev libxslt1-dev libjpeg-dev zlib1g-dev \
  cadaver litmus rclone davfs2 2>&1 | tail -2

etape "PostgreSQL"
service postgresql start
for i in $(seq 1 20); do su postgres -c "psql -tAc 'select 1'" >/dev/null 2>&1 && break; sleep 1; done
role(){ su postgres -c "psql -tAc \"SELECT 1 FROM pg_roles WHERE rolname='$1'\"" | grep -q 1 \
  || su postgres -c "psql -c \"CREATE ROLE $1 LOGIN $2 PASSWORD 'odoo'\""; }
role odoo SUPERUSER
for l in travail main latest clarke recette; do role odoo_$l CREATEDB; done

etape "Odoo 18"
if [ ! -d "$RACINE/odoo18/.git" ]; then
  for i in 1 2 3 4; do
    git clone -q --depth 1 --branch 18.0 https://github.com/odoo/odoo "$RACINE/odoo18" && break
    rm -rf "$RACINE/odoo18"; sleep $((2**i))
  done
fi
git -C "$RACINE/odoo18" log -1 --format='Odoo 18.0 @ %h du %ad' --date=short

etape "environnement Python"
UV=$(command -v uv || echo /root/.local/bin/uv)
[ -x "$PY" ] || $UV venv -q --python /usr/bin/python3.12 "$RACINE/odoo-venv"
# Pas de « pypdf » ici : sur Python 3.12, Odoo 18 utilise PyPDF2, et un pypdf récent change le comportement (défaut S-08).
$UV pip install -q --python "$PY" -r "$RACINE/odoo18/requirements.txt" pdfminer.six websocket-client 2>&1 | tail -4

etape "copies de travail des branches"
cd "$DEPOT" && mkdir -p "$RACINE/wt"
for paire in main:main latest:claude/amazing-brown-9qymkv clarke:claude/happy-clarke-vpcctq recette:claude/ecm-webdav-analysis-vy4196; do
  l=${paire%%:*}; b=${paire#*:}
  git fetch -q origin "+refs/heads/$b:refs/remotes/origin/$b" || echo "branche $b introuvable sur le dépôt distant"
  [ -d "$RACINE/wt/$l" ] || git worktree add -q --detach "$RACINE/wt/$l" "origin/$b"
  echo "$l : $(git -C "$RACINE/wt/$l" log -1 --format='%h du %ad' --date=short) ($b)"
done

etape "contrôle"
ok=1
"$PY" "$ODOO" --version || ok=0
psql -h localhost -U odoo -d postgres -tAc 'select 1' >/dev/null 2>&1 || { echo "PostgreSQL : connexion impossible"; ok=0; }
for l in main latest clarke recette; do [ -d "$RACINE/wt/$l/addons" ] || { echo "copie de branche absente : $l"; ok=0; }; done
for c in cadaver litmus rclone mount.davfs; do command -v $c >/dev/null 2>&1 || { echo "client WebDAV absent : $c"; ok=0; }; done
[ $ok = 1 ] && echo "INSTALLATION OK" || echo "INSTALLATION EN ÉCHEC"
