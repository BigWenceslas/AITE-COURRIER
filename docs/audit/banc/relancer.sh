#!/usr/bin/env bash
# relancer.sh <ligne> <port> [base] : arrête puis relance le serveur d'une ligne SANS toucher à la base.
# À utiliser après une modification de code Python. Base par défaut : dav_<ligne> ; sinon la base nommée.
# (Ne pas employer cloner.sh pour cela : avec dav_<ligne> comme cible, cloner.sh effacerait la base source.)
set -u; . "$(dirname "$0")/commun.sh"
L=$1; PORT=$2; DB=${3:-dav_$L}
"$(dirname "$0")/arreter.sh" $PORT
demarrer $L $DB $PORT
