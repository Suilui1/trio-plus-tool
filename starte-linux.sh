#!/bin/sh
# Trio+ Karten-Werkzeug starten (Linux).
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 fehlt. Nachinstallieren: sudo apt install python3 python3-tk"
    exit 1
fi
exec python3 trio.py
