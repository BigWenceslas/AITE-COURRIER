#!/usr/bin/env bash
# arreter.sh <port> : arrête le serveur Odoo du banc qui écoute sur ce port (sans effet s'il n'y en a pas).
pkill -f -- "--http-port=$1 --gevent-port" && sleep 2
exit 0
