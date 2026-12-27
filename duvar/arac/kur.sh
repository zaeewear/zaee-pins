#!/bin/bash
# Kullanım: bash kur.sh <çalışma klasörü>  (boş bir geçici klasör ver)
set -e
A=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1/fonts"; cp -r "$A"/*.py "$A/web" "$1/"; cd "$1"
python3 -c "import bpy,cv2" 2>/dev/null || pip install --break-system-packages -q bpy opencv-python-headless scipy
G=https://raw.githubusercontent.com/google/fonts/main/ofl
curl -sfL "$G/caveat/Caveat%5Bwght%5D.ttf" -o fonts/Caveat.ttf
curl -sfL "$G/jost/Jost%5Bwght%5D.ttf" -o fonts/Jost.ttf
curl -sfL "$G/caveatbrush/CaveatBrush-Regular.ttf" -o fonts/CaveatBrush.ttf
