"""@zaeewear fotoğraf sırası (herkese açık Instagram gömme sayfalarından).

  instagram.py yeni               yeni gönderileri sira.json'un başına ekler, yenileri yazar
  instagram.py indir KOD DOSYA    fotoğrafı değiştirmeden indirir, güncel adresini yazar
"""
import datetime, json, pathlib, re, subprocess, sys

SIRA = pathlib.Path(__file__).with_name("sira.json")


def getir(url, dosya=None):
    r = subprocess.run(["curl", "-sSf", "-m", "40", "--retry", "2", url]
                       + (["-o", dosya] if dosya else []), capture_output=True)
    if r.returncode:
        sys.exit("HATA: indirilemedi: " + r.stderr.decode()[:500])
    return r.stdout.decode("utf-8", "replace")


def gonderiler(url):
    m = re.search(r'"contextJSON":("(?:[^"\\]|\\.)*")', getir(url))
    if not m:
        sys.exit("HATA: Instagram sayfasında gönderi verisi yok: " + url)
    c = json.loads(json.loads(m.group(1)))
    tek = (c.get("gql_data") or {}).get("shortcode_media")  # tek gönderi sayfası
    if tek:
        return [tek]
    c = c.get("context", c)
    liste = c.get("graphql_media") or ([c["media"]] if c.get("media") else [])
    return [g.get("shortcode_media", g) for g in liste]


def fotograflar(m):
    alt = m.get("edge_sidecar_to_children", {}).get("edges") or [{"node": m}]
    return [(i, k["node"]) for i, k in enumerate(alt, 1)
            if not k["node"].get("is_video")]


def yeni():
    sira = json.loads(SIRA.read_text()) if SIRA.exists() else []
    var = {s["foto"] for s in sira}
    ekle = []
    for m in sorted(gonderiler("https://www.instagram.com/zaeewear/embed/"),
                    key=lambda m: -m["taken_at_timestamp"]):
        e = m.get("edge_media_to_caption", {}).get("edges", [])
        for i, n in fotograflar(m):
            if n["shortcode"] not in var:
                ekle.append({"foto": n["shortcode"], "gonderi": m["shortcode"], "no": i,
                             "tarih": m["taken_at_timestamp"],
                             "aciklama": e[0]["node"]["text"] if e else "",
                             "durum": "bekliyor"})
    SIRA.write_text(json.dumps(ekle + sira, ensure_ascii=False, indent=1) + "\n")
    print(json.dumps(ekle, ensure_ascii=False, indent=1))
    gunlu([s for s in ekle + sira if s.get("gun") and s["durum"] == "bekliyor"])


def gunlu(liste):
    """Güne ayrılmış fotoğraflar: günü gelen önce çıkar, gelmeyen atlanır."""
    t = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3)))
    for s in sorted(liste, key=lambda s: s["gun"]):
        if s["gun"] > t.date().isoformat():
            ne = "BUGÜN ALMA, günü " + s["gun"]
        elif s["gun"] == t.date().isoformat():
            ne = "BUGÜN 09:00 çalışmasında ilk sıraya al (aynı ürün kuralı uygulanmaz)"
        else:
            ne = "günü geçti, tek başına ilk uygun çalışmada al"
        print(f"GÜNLÜ {s['foto']}: {ne} - {s.get('baslik', '')}")


def indir(kod, dosya):
    s = next(s for s in json.loads(SIRA.read_text()) if s["foto"] == kod)
    for url in (f"https://www.instagram.com/p/{s['gonderi']}/embed/captioned/",
                "https://www.instagram.com/zaeewear/embed/"):
        for m in gonderiler(url):
            for _, n in fotograflar(m):
                if n["shortcode"] == kod:
                    getir(n["display_url"], dosya)
                    print(n["display_url"])
                    return
    sys.exit("HATA: fotoğraf bulunamadı: " + kod)


if __name__ == "__main__":
    {"yeni": yeni, "indir": indir}[sys.argv[1]](*sys.argv[2:])
