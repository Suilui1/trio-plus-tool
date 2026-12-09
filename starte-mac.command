#!/bin/sh
# Trio+ Karten-Werkzeug starten (macOS). Doppelklick.
cd "$(dirname "$0")" || exit 1
for PY in python3 /usr/local/bin/python3 /opt/homebrew/bin/python3; do
    if command -v "$PY" >/dev/null 2>&1; then
        exec "$PY" trio.py
    fi
done
osascript -e 'display alert "Python 3 fehlt" message "Bitte Python 3 von python.org installieren."' 2>/dev/null
exit 1
