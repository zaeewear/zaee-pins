#!/bin/bash
# bash kurulum.sh <boş çalışma klasörü> : araçları, kot kesimlerini, yazı tiplerini, modeli kurar
set -e; A=$(cd "$(dirname "$0")"; pwd); mkdir -p "$1"/{n,k,f}; cd "$1"
cp $A/{kur,k1,tara,sheetk,cut,reel,muzik,stok}.py .; cp $A/001-manken.py m.py; cp $A/001-uc-tasarim.py d.py; cp $A/001-yazili.py y.py; cp $A/logo.webp n/logo.png; cp $A/{buz,gri}.png n/
g=https://raw.githubusercontent.com/google/fonts/main/ofl; curl -sf -o f/i.ttf "$g/instrumentsans/InstrumentSans%5Bwdth,wght%5D.ttf"; curl -sf -o f/a.ttf "$g/archivo/Archivo%5Bwdth,wght%5D.ttf"
[ -f isnet.onnx ] || curl -sfL -o isnet.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx
python3 -c "import cv2,scipy,onnxruntime" 2>/dev/null || pip install -q opencv-python-headless scipy onnxruntime
curl -s -o products.xml https://zaeegiyim.com.tr/products.xml; python3 k1.py >/dev/null; echo hazır
