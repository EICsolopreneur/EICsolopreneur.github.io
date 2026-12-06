#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ÉPÍTÉS-UTÁNI ŐRSZEM: megbukik, ha az EN/DE kimenet magyart tartalmaz.

Ez a kapu pont azt a hibát fogja meg, amikor a build lefut, de a fordítás
kihagyása miatt az angol/német oldalak magyarul jelennek meg.
Kilépés: 0 = rendben, 1 = hiba.
"""
import re, sys, pathlib

SITE = pathlib.Path(__file__).parent.parent / "site"
MAX_ARANY = 0.030          # ennyi magyar töltelékszó még megengedett (tulajdonnevek, idézetek)
MIN_OLDAL = 20             # ennyi oldal alatt nem értékelünk

# olyan szavak, amelyek gyakorlatilag csak magyar szövegben fordulnak elő
HU_SZAVAK = {
    "hogy", "nem", "egy", "van", "mert", "csak", "minden", "amely", "lesz",
    "kell", "azonban", "illetve", "valamint", "tanul", "lecke", "az", "és",
    "volt", "mint", "még", "kapcsolat", "hírek", "fogalom", "eszköz",
}

def arany(fajl):
    t = fajl.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S)
    test = re.sub(r"<(script|style)\b.*?</\1>", " ", m.group(1) if m else t, flags=re.S | re.I)
    szavak = re.findall(r"[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]{3,}", test)
    if len(szavak) < 60:
        return None
    hu = sum(1 for w in szavak if w.lower() in HU_SZAVAK)
    return hu / len(szavak)

def main():
    if not SITE.is_dir():
        print("HIBA: nincs site/ mappa"); return 1
    hibak = 0
    for lang in ("en", "de"):
        mappa = SITE / lang
        if not mappa.is_dir():
            print(f"HIBA: hiányzik a site/{lang}/"); hibak += 1; continue
        oldalak = list(mappa.rglob("*.html"))
        if len(oldalak) < MIN_OLDAL:
            print(f"HIBA: site/{lang}/ csak {len(oldalak)} oldal"); hibak += 1; continue
        rossz = []
        for f in oldalak:
            a = arany(f)
            if a is not None and a > MAX_ARANY:
                rossz.append((str(f.relative_to(SITE)), round(100 * a, 1)))
        if rossz:
            print(f"HIBA: site/{lang}/ — {len(rossz)} oldal magas magyar aránnyal "
                  f"(>{MAX_ARANY*100:.0f}%):")
            for n, a in sorted(rossz, key=lambda x: -x[1])[:10]:
                print(f"   {n}: {a}%")
            hibak += 1
        else:
            print(f"OK: site/{lang}/ — {len(oldalak)} oldal, mind {MAX_ARANY*100:.0f}% alatt")
    # sitemap alapellenőrzés
    for lang in ("en", "de"):
        sm = SITE / lang / "sitemap.xml"
        if sm.is_file():
            t = sm.read_text(encoding="utf-8")
            if "comen/" in t or "comde/" in t:
                print(f"HIBA: site/{lang}/sitemap.xml hibás domain-elválasztó"); hibak += 1
            if re.search(r"<loc>[^<]*/(tananyag|lecke|hirek|fogalmak|eszkozok)/", t):
                print(f"HIBA: site/{lang}/sitemap.xml magyar útvonalat tartalmaz"); hibak += 1
    if hibak:
        print(f"\nŐRSZEM: {hibak} hiba — a deploy NEM mehet ki.")
        return 1
    print("\nŐRSZEM: minden rendben.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
