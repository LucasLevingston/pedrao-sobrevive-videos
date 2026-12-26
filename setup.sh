#!/usr/bin/env bash
# Prepara a máquina (uma vez por sessão).
set -e
cd "$(dirname "$0")"
python3 -c "import PIL, numpy" 2>/dev/null || pip install --break-system-packages -q pillow numpy
command -v rsvg-convert >/dev/null || (apt-get update -q && apt-get install -y -q librsvg2-bin) >/dev/null
command -v ffmpeg >/dev/null || (apt-get update -q && apt-get install -y -q ffmpeg) >/dev/null
# o crachá do Pedrão usa a fonte Anton
fc-list | grep -qi "Anton" || { mkdir -p ~/.fonts && cp assets/Anton.ttf ~/.fonts/ && fc-cache -f; }
echo "pronto"
