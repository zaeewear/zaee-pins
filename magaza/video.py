"""Mağaza videosunun güncel adresini yazar: python3 magaza/video.py KOD DOSYA (videoyu da DOSYA'ya indirir)."""
import json, re, subprocess, sys
kod, dosya = sys.argv[1:3]
h = subprocess.run(["curl", "-sSf", "-m", "30", f"https://www.instagram.com/p/{kod}/embed/captioned/"],
                   capture_output=True, check=True).stdout.decode("utf-8", "replace")
m = re.search(r'"contextJSON":("(?:[^"\\]|\\.)*")', h)
v = (((json.loads(json.loads(m.group(1))) if m else {}).get("gql_data") or {}).get("shortcode_media") or {}).get("video_url")
if not v:
    sys.exit("HATA: video adresi bulunamadı: " + kod)
subprocess.run(["curl", "-sSf", "-m", "90", "-o", dosya, v], check=True)
print(v)
