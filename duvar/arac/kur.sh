#!/bin/bash
# Kullanım: bash kur.sh <çalışma klasörü>  (boş bir geçici klasör ver)
set -e
A=$(cd "$(dirname "$0")" && pwd); mkdir -p "$1"; cp -r "$A"/*.py "$A/web" "$A/fonts" "$A/hdri" "$1/"; mkdir -p "$1/tex" "$1/prod"
python3 -c "import bpy,cv2" 2>/dev/null || pip install --break-system-packages -q bpy opencv-python-headless scipy
