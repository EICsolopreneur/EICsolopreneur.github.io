#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hiányzó nap visszatöltése: a feedekből az adott napon publikált cikkeket
gyűjti össze, deduplikál a meglévő kiadások URL-jei alapján, és a daily_pull
formátumában írja a kiadást.

Használat: python3 automation/backfill_nap.py 2026-12-15
"""
import sys, re, json, datetime, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import daily_pull as dp  # le_tolt, fordit, cikktartalom, FEEDS újrafelhasználása

NAP = sys.argv[1] if len(sys.argv) > 1 else str(datetime.date.today())
FAJL = dp.NEWS / ("news-" + NAP + ".json")

DATUM_MINTA = re.compile(r"<pubDate>([^<]+)</pubDate>|<updated>([^<]+)</updated>")

# A feedek különböző dátumformátumokat használnak; próbáljuk végig.
FORMATUMOK = (
    "%a, %d %b %Y %H:%M:%S %z",
    "%a, %d %b %Y %H:%M:%S %Z",
    "%Y-%m-%dT%H:%M:%S%z",
    "%Y-%m-%dT%H:%M:%SZ",
)


def datum_szul(blok):
    """Az első értelmezhető dátum ISO napja a blokkban, vagy None."""
    for a, b in DATUM_MINTA.findall(blok):
        szoveg = (a or b).strip()
        for fmt in FORMATUMOK:
            try:
                return datetime.datetime.strptime(szoveg, fmt).date().isoformat()
            except ValueError:
                continue
    return None


def feed_elemek(url):
    """Cím + link + leírás + publikálás napja a feed minden eleméhez."""
    xml = dp.le_tolt(url)
    blokok = re.findall(r"<item>([\s\S]*?)</item>|<entry>([\s\S]*?)</entry>", xml)
    ki = []
    for pairok in blokok:
        b = pairok[0] or pairok[1]
        cim_m = re.search(r"<title>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?</title>", b)
        link_m = re.search(r"<link[^>]*>([\s\S]*?)</link>", b) or re.search(r'href="([^"]+)"', b)
        if not (cim_m and link_m):
            continue
        cim = re.sub(r"<[^>]+>", "", cim_m.group(1)).strip()
        link = link_m.group(1).strip()
        if not (cim and link.startswith("http")):
            continue
        leir_m = (re.search(r"<description>(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?</description>", b)
                  or re.search(r"<summary[^>]*>([\s\S]*?)</summary>", b))
        leiras = re.sub(r"<[^>]+>", " ", leir_m.group(1)).strip() if leir_m else ""
        ki.append({"cim": cim, "link": link, "leiras": leiras, "datum": datum_szul(b)})
    return ki


def mar_publikalt_urlak():
    """Minden korábban közölt cikk URL-je (duplikáció ellen)."""
    u = set()
    for f in sorted(dp.NEWS.glob("news-*.json")):
        try:
            for t in json.loads(f.read_text(encoding="utf-8")).get("tetelek", []):
                u.add(t.get("url", "").split("?")[0].rstrip("/"))
        except Exception:
            pass
    return u


def main():
    ismert = mar_publikalt_urlak()
    jeloltek = []
    for feed in dp.FEEDS:
        try:
            for e in feed_elemek(feed["url"]):
                kulcs = e["link"].split("?")[0].rstrip("/")
                if e["datum"] == NAP and kulcs not in ismert:
                    e["forras"] = feed["nev"]
                    e["kat"] = feed["kat"]
                    jeloltek.append(e)
        except Exception as hib:
            print("feed hiba:", feed["nev"], hib, file=sys.stderr)
    if not jeloltek:
        print("Nincs %s-i cikk a feedekben — nem írok üres kiadást" % NAP)
        return 1

    tetelek = []
    for e in jeloltek[:15]:  # a napi kiadások 15 tételre vannak hangolva
        cim_hu = dp.fordit(e["cim"]) or e["cim"]
        leiras_hu = dp.fordit(e["leiras"]) if e["leiras"] else ""
        torzs_forras = dp.cikktartalom(e["link"])
        torzs_hu = dp.fordit(torzs_forras[:4500]) if torzs_forras else ""
        torzs = [p.strip() for p in re.split(r"(?<=[.!?])\s+", torzs_hu) if p.strip()][:8]
        tetelek.append({"cim": cim_hu, "eredeti_cim": e["cim"], "forras": e["forras"],
                        "url": e["link"], "kat": e["kat"], "osszefoglalas": leiras_hu,
                        "torzs": torzs, "auto": True})
        print("  +", cim_hu[:60])

    kiadas = {"datum": NAP, "cim": NAP + " napi MI-kiadás (teljes magyar cikkekkel)",
              "forras_tipus": "automatikus", "tipus": "automatikus", "tetelek": tetelek}
    FAJL.write_text(json.dumps(kiadas, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK: %s, %d tétel" % (FAJL.name, len(tetelek)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
