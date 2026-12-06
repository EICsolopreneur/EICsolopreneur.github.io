# -*- coding: utf-8 -*-
"""Kimit tud? — statikus oldalgenerátor. Futtatás: python3 build.py  → site/"""
import json, os, re, pathlib, shutil, html, datetime, sys
from content_data import MODULES, LESSONS, LEADERS, TOOLS, GLOSSARY, FACTS, SEED_DIGESTS, META, AGES
from content_extra import DIAGNOSTIC, QUIZ_BANK, MOTHOD
from content_cikkek import torzs_hozzaadas, CIKK_TORZSEK
import build_badges

import i18n
LANG="hu"
PFX=""
BASE=os.environ.get("KIMITTUD_BASE","").rstrip("/")  # "" = gyökér (user site / custom domain)

ROOT = pathlib.Path(__file__).parent
OUT  = ROOT / "site"
HONAP = ["január","február","március","április","május","június","július","augusztus","szeptember","október","november","december"]
HETNAP = ["hétfő","kedd","szerda","csütörtök","péntek","szombat","vasárnap"]


IKONOK = {
 "chip":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="7" width="10" height="10" rx="2"/><path d="M4 9V7a3 3 0 013-3h2M20 9V7a3 3 0 00-3-3h-2M4 15v2a3 3 0 003 3h2M20 15v2a3 3 0 01-3 3h-2M9 2v3M15 2v3M9 19v3M15 19v3"/></svg>',
 "home":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/></svg>',
 "briefcase":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 012-2h2a2 2 0 012 2v2M3 13h18"/></svg>',
 "rocket":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15l-3-3c.5-4.5 3-8 6.5-9.5C18.5 1 21 2 21 2s1 2.5-2.5 5.5C17 11 12.5 13.5 12 15z"/><path d="M9 12l-4 1 3 3 1-4zM6 18c-1.5 1.5-2 4-2 4s2.5-.5 4-2"/></svg>',
 "palette":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a9 9 0 100 18c1.5 0 2-1 1.5-2s-.3-2 1.5-2H17a4 4 0 004-4c0-5-4.5-10-9-10z"/><circle cx="8" cy="10" r="1"/><circle cx="12" cy="7.5" r="1"/><circle cx="16" cy="10" r="1"/></svg>',
 "shield":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 3v6c0 5-3.5 8.5-8 9.5C7.5 20.5 4 17 4 12V6l8-3z"/><path d="M9.5 12l2 2 3.5-3.5"/></svg>',
 "scale":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M8 21h8M4 7h16M6 7l-3 6a3.5 3.5 0 007 0L7 7M18 7l-3 6a3.5 3.5 0 007 0l-3-6"/></svg>',
 "compass":'<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5 5-2z"/></svg>',
}


def digests_osszes():
    """Seed + automatikus (content/news/*.json) kiadások, dátum szerint csökkenőben."""
    osszes = list(SEED_DIGESTS)
    for f in sorted(NEWS_GLOB.glob("news-*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
            if not isinstance(d, dict) or not d.get("datum"):
                print("  !! hírkiadás kihagyva (nincs datum):", f.name, file=__import__("sys").stderr)
                continue
            d.setdefault("forras_tipus", "automatikus")
            if not d.get("cim"):
                d["cim"] = d["datum"] + " napi MI-kiadás"
            osszes.append(d)
        except Exception as _e:
            print("  !! hírkiadás hiba:", f.name, type(_e).__name__, _e, file=__import__("sys").stderr)
    osszes.sort(key=lambda d: d["datum"], reverse=True)
    torzs_hozzaadas(osszes)   # a szerkesztői tételek teljes cikktörzse
    # A betöltött kiadásokat is fordítjuk — különben az automatikus hírek magyarul
    # maradnak az /en/ és /de/ alatt (a fordit_adatok csak a SEED_DIGESTS-et látta).
    if LANG != "hu":
        osszes = fordit_kiadasok(osszes, LANG)   # az EREDMÉNYT kell visszaadni!
    return osszes

_KIADAS_FORDIT = {}
ATUGROTT_KIADAS = {"datum", "url", "link", "id", "mid", "ages", "percb", "v",
                   "fajl", "icona", "tagok", "kategoria", "forras_tipus"}

def fordit_kiadasok(kiadasok, lang):
    """A hírkiadások szöveges mezőit lefordítja (cache-elt, nyelvenként egyszer)."""
    if lang == "hu":
        return kiadasok
    gyorsito = _KIADAS_FORDIT.setdefault(lang, {})

    def szovegek(x, ki):
        if isinstance(x, str):
            ki.append(x)
        elif isinstance(x, list):
            for i in x: szovegek(i, ki)
        elif isinstance(x, dict):
            for k, v in x.items():
                if k not in ATUGROTT_KIADAS:
                    szovegek(v, ki)

    gyujto = []
    szovegek(kiadasok, gyujto)
    egyedi = list(dict.fromkeys([t for t in gyujto if t.strip()]))
    hianyzo = [t for t in egyedi if i18n._kulcs(t) not in gyorsito]
    if hianyzo:
        try:
            import os as _os
            if _os.environ.get("KIMITTUD_GYORS") == "1":
                friss = i18n.fordit_cache_csak(hianyzo, lang)
            else:
                friss = i18n.fordit_tomeg(hianyzo, lang, keret_masodperc=180)
        except Exception:
            friss = {}
        for t in hianyzo:
            k = i18n._kulcs(t)
            if k in friss:
                gyorsito[k] = friss[k]

    def T(x):
        if isinstance(x, str):
            return gyorsito.get(i18n._kulcs(x), x) if x.strip() else x
        if isinstance(x, list):
            return [T(i) for i in x]
        if isinstance(x, dict):
            return {k: (v if k in ATUGROTT_KIADAS else T(v)) for k, v in x.items()}
        return x

    return T(kiadasok)

NEWS_GLOB = ROOT/"content"/"news"

def esc(x): return html.escape(str(x), quote=True)
def slugify(s):
    m = {"á":"a","é":"e","í":"i","ó":"o","ö":"o","ő":"o","ú":"u","ü":"u","ű":"u","ñ":"n"}
    out=[]
    for ch in s.lower():
        if ch in m: out.append(m[ch])
        elif ch.isalnum(): out.append(ch)
        elif ch.isspace() or ch in "-–—,.:;!?/()": out.append("-")
    t="".join(out)
    while "--" in t: t=t.replace("--","-")
    return t.strip("-")

def hu_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.year}. {HONAP[d.month-1]} {d.day}."

def weekday_hu(iso):
    d = datetime.date.fromisoformat(iso)
    return HETNAP[d.weekday()]

def link_url(u):
    if u.startswith("http") or u.endswith(".html") or u.endswith("/"): return u
    return u + ".html" if not u.startswith("mailto") else u

def fmt(u): return esc(link_url(u))

# ---------------------------------------------------------------- szöveg-darabok
def sponsor_slot(kontextus="Főoldal"):
    return ('<aside class="sponsor" aria-label="Szponzorált hely">'
      '<span class="sponsor-cimke">Hirdetés · Szponzorált hely</span>'
      '<p class="sponsor-szoveg">Ide kerülhet a <strong>te márkád</strong> — napi több ezer magyar MI-tanuló látja.</p>'
      '<a class="btn btn-ghost btn-sm" href="/mediaajanlat/">Médiakínálat</a>'
      '<span class="sponsor-kontextus" data-kontextus="'+esc(kontextus)+'"></span></aside>')

def age_bar(cimke="Korosztály:"):
    """Korosztály-szűrő a wrap rácsvonalán, középre igazítva — nem lóg ki balra."""
    pills = "".join('<button class="age-pill" data-age="'+k+'" type="button" aria-pressed="false" title="'+esc(c)+'">'+esc(c)+'</button>' for k,c,_ in AGES)
    return ('<div class="wrap"><div class="age-bar-belso" role="group" aria-label="Korosztály-szűrő">'
      '<div class="age-bar" >'
      '<span class="age-bar-cimke">'+esc(cimke)+'</span>'+pills+
      '<button class="age-reset" type="button">Összes</button></div></div></div>')

def ticker():
    import re as _re
    tisztak = [_re.sub(r'\s*\[(V|R|EST|I)\]','',f) for f in FACTS]
    items = "".join("<span class='ticker-item'><strong>MI-pulzus</strong> "+esc(f)+"</span>" for f in tisztak)
    return ('<div class="ticker" data-ticker><div class="ticker-track">'+items+'</div>'
      '<button class="ticker-pause" type="button" aria-label="Pulzus megállítása/folytatása" title="Szünet"><span aria-hidden="true">⏸</span></button></div>')


def _fogalom_alakok(kulcs):
    """'MI (mesterséges intelligencia)' -> ['mesterséges intelligencia', 'MI'].
    A hosszabb (beszédesebb) alak elöl, hogy azt linkeljük elsőként."""
    m = re.match(r'^(.*?)\s*\((.+?)\)\s*$', kulcs)
    if m:
        rovid, hosszu = m.group(1).strip(), m.group(2).strip()
        alakok = []
        if len(hosszu) >= 3:
            alakok.append(hosszu)
        if len(rovid) >= 2:
            alakok.append(rovid)
        return alakok
    return [kulcs.strip()] if kulcs.strip() else []

def fogalom_kotesek(szoveg, max_kotes=3):
    """A fogalomtár kifejezéseit linkké alakítja a szövegben (max N).
    POZÍCIÓ-ALAPÚ: előbb kiválasztja a helyeket a NYERS szövegen, aztán egy
    menetben építi fel a HTML-t — így a beszúrt markup sosem vizsgálódik újra
    (ez okozott beágyazódó linket korábban)."""
    if not szoveg:
        return szoveg
    # Ha már tartalmaz HTML-taget, ne nyúljunk hozzá (a pozíciók elcsúsznának).
    # A hívók esc()-elt sima szöveget adnak át, ott nincs tag.
    if re.search(r'<[a-zA-Z/]', szoveg):
        return szoveg
    nyers = szoveg

    jeloltek = []
    for kulcs, ertek in GLOSSARY:
        for alak in _fogalom_alakok(kulcs):
            jeloltek.append((len(alak), alak, kulcs, ertek))
    jeloltek.sort(key=lambda x: -x[0])              # leghosszabb alak elöl

    valasztott = []      # (start, end, kulcs, ertek)
    hasznalt_kulcs = set()
    for hossz, alak, kulcs, ertek in jeloltek:
        if len(valasztott) >= max_kotes:
            break
        if kulcs in hasznalt_kulcs:
            continue
        # A csupa-nagybetűs rövidítéseket (MI, LLM, GPT, RAG) CSAK nagybetűvel,
        # különben a magyar "mi" névmás is linkké válna — hamis találat.
        csupa_nagy = alak.isupper() and len(alak) <= 5 and alak.isalpha()
        minta = re.compile(r'(?<![A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű])' + re.escape(alak) +
                           r'(?![A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű])',
                           0 if csupa_nagy else re.IGNORECASE)
        for mm in minta.finditer(nyers):
            a, b = mm.span()
            if any(not (b <= x or a >= y) for x, y, _, _ in valasztott):
                continue                            # átfedés — következő találat
            valasztott.append((a, b, kulcs, ertek))
            hasznalt_kulcs.add(kulcs)
            break

    if not valasztott:
        return szoveg

    valasztott.sort(key=lambda x: x[0])
    ki = []
    elozo = 0
    for a, b, kulcs, ertek in valasztott:
        ki.append(nyers[elozo:a])
        ertek_tiszta = re.sub(r'"', "&quot;", (ertek or "").replace("<", "&lt;"))[:220]
        ki.append('<a class="foglalom-hiv" href="/fogalmak/#' + slugify(kulcs) + '" '
                  'data-fogalom="' + esc(kulcs) + '" data-mit="' + ertek_tiszta + '" tabindex="0">'
                  + esc(nyers[a:b]) + '</a>')
        elozo = b
    ki.append(nyers[elozo:])
    return "".join(ki)

def lecke_eszkozok(l):
    """Felolvasás + megosztás + reakció sáv."""
    return ('<div class="lecke-eszkozok">'
      '<button class="eszkoz-gomb" type="button" data-felolvas="'+esc(l["cim"])+'" title="Lecke felolvasása (magyar hang, ha elérhető)">'
      '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 5L6 9H2v6h4l5 4V5z"/><path d="M15.5 8.5a5 5 0 010 7M18.5 5.5a9 9 0 010 13"/></svg>Felolvasom</button>'
      '<button class="eszkoz-gomb" type="button" data-megosztas title="Megosztás (link a vágólapra)">'
      '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>Megosztom</button>'
      '<span class="reakcio"><span class="reakcio-kerdes">Hasznos volt?</span>'
      '<button class="eszkoz-gomb reakcio-gomb" type="button" data-reakcio="igen" data-lesson="'+l["id"]+'">Igen</button>'
      '<button class="eszkoz-gomb reakcio-gomb" type="button" data-reakcio="nem" data-lesson="'+l["id"]+'">Nem annyira</button>'
      '<span class="reakcio-eredmeny" role="status"></span></span></div>')

def napi_kviz():
    ma = datetime.date.today()
    q = QUIZ_BANK[(ma.toordinal()) % len(QUIZ_BANK)]
    opc = "".join('<label class="quiz-opcio"><input type="radio" name="napi" value="' + str(j) +
                  '"><span>' + esc(o) + '</span></label>' for j, o in enumerate(q["o"]))
    return ('<section class="szakasz szakasz-kozep" id="napi-kviz"><div class="wrap">'
      '<h2>A nap MI-kérdése <span class="szakasz-megj">' + hu_date(ma.isoformat()) + '</span></h2>'
      '<div class="napi-kerdes-racs">'
      '<div class="napi-kviz-box"><h3 class="card-cim">' + esc(q["k"]) + '</h3>'
      '<div class="quiz-kerdes" data-v="' + str(q["v"]) + '" data-magy="' + esc(q["magyar"]) + '">' + opc +
      '<p class="quiz-eredmeny" role="status"></p></div></div>'
      '<aside class="napi-kerdes-info"><h3>Miért ez a kérdés?</h3>'
      '<p>Minden nap egy fogalmi kérdés a tananyagból — nem villámkvíz, hanem ellenőrzés. '
      'A válasz után megkapod a magyarázatot és a forrást.</p>'
      '<p style="margin-top:.7rem"><a class="btn btn-ghost btn-sm" href="/tananyag/">Tovább a tananyagra →</a></p>'
      '</aside></div></div></section>')

def folytatas_kartya():
    return ('<section class="szakasz szakasz-kicsi" data-folytatas hidden><div class="wrap">'
      '<div class="card folytatas-kartya"><div><p class="hero-cimke">Folytatás</p>'
      '<h3 class="card-cim">Ott folytatod, ahol hagytad</h3>'
      '<p class="card-leiras" data-folytatas-cim>—</p></div>'
      '<a class="btn btn-primary" data-folytatas-link href="/">Folytatom →</a></div></div></section>')

def napi_tortenelem():
    ma = datetime.date.today()
    f1 = FACTS[(ma.day+ma.month) % len(FACTS)]
    f2 = FACTS[(ma.day*3+ma.month) % len(FACTS)]
    return ('<section class="szakasz szakasz-kicsi"><div class="wrap">'
      '<h2>Mai MI-pulzusok</h2><div class="kartya-racs kartya-2">'
      '<div class="card pulzus-kartya">'+esc(f1)+'</div><div class="card pulzus-kartya">'+esc(f2)+'</div>'
      '</div></div></section>')

def badge_szint(sz): return '<span class="badge badge-'+('alap' if sz=='Alap' else 'halado')+'">'+esc(sz)+'</span>'
def badge_kor(ages): return "".join('<span class="badge badge-kor">'+esc(a)+' évfolyam</span>' for a in ages[:2])

def lesson_card(l, modul):
    return ('<a class="card lesson-card" data-age="'+ " ".join(l["ages"]) +'" href="/lecke/'+l["fajl"]+'" '
            'data-lesson="'+l["id"]+'">'
      '<span class="card-katsor"><span class="badge badge-modul">'+esc(modul["jelles"])+'</span>'+badge_szint(l["szint"])+'<span class="badge">'+str(l["percb"])+' perc</span></span>'
      '<h3 class="card-cim">'+esc(l["cim"])+'</h3>'
      '<p class="card-leiras">'+esc(l["rovid"])+'</p>'
      '<span class="card-labl"><span class="kesz-jel" data-kesz="'+l["id"]+'"></span><span class="card-nyil">Elolvasom →</span></span></a>')

def module_card(m):
    return ('<a class="card module-card" href="/tananyag/'+m["id"]+'/">'
      '<span class="mod-ikon" aria-hidden="true">'+IKONOK.get(m["icona"],IKONOK["chip"])+'</span>'
      '<span class="card-katsor"><span class="badge badge-modul">'+esc(m["jelles"])+'</span>'+badge_szint(m["szint"])+'</span>'
      '<h3 class="card-cim">'+esc(m["cim"])+'</h3>'
      '<p class="card-leiras">'+esc(m["rovid"])+'</p>'
      '<span class="mod-progress" data-modul="'+m["id"]+'"><span class="mod-progress-bar"></span><span class="mod-progress-szoveg"></span></span>'
      '<span class="card-nyil">Modul megnyitása →</span></a>')

def lecke_url_hu2nyelv(u):
    """HU lecke-hivatkozást fordítja a nyelvi párjára (a digest tételből)."""
    if not u.startswith("/lecke/"): return u
    hu_nev=u[len("/lecke/"):].lstrip("/")
    for l in LESSONS:
        if l["fajl"]==hu_nev:
            return "/"+PFX+"/lecke/"+l["fajl"] if PFX else "/lecke/"+l["fajl"]
    return u

def news_item(it, datum, tipus=None):
    """Hírkártya: a cím a HELYI, fordított cikkoldalra mutat. A forrás csak felirat."""
    auto = ' auto' if tipus=='automatikus' else ''
    cel = it.get("helyi_url") or "/hirek/"
    cim = esc(it["cim"])
    forras = esc(it["forras"])
    kat = esc(it["kat"])
    return ('<article class="news-item'+auto+'" data-kat="'+kat+'">'
      '<div class="news-fej"><span class="badge badge-kat">'+kat+'</span>'
      '<span class="news-forras" title="Eredeti forrás">'+forras+'</span></div>'
      '<h3 class="news-cim"><a href="'+fmt(cel)+'">'+cim+'</a></h3>'
      '<p class="news-osszefoglalas">'+esc(it.get("osszefoglalas") or it.get("osszefoglalat",""))+'</p>'
      '<p class="news-tovabb"><a href="'+fmt(cel)+'">Elolvasom magyarul →</a></p></article>')

def tool_card(t):
    return ('<a class="card tool-card" href="'+esc(t["link"])+'" rel="noopener sponsored" target="_blank">'
      '<span class="card-katsor"><span class="badge badge-kat">'+esc(t["kat"])+'</span><span class="badge">'+esc(t["ar"])+'</span></span>'
      '<h3 class="card-cim">'+esc(t["nev"])+' <span class="tool-gyarto">· '+esc(t["gyarto"])+'</span></h3>'
      '<p class="card-leiras">'+esc(t["mit"])+'</p>'
      '<span class="card-nyil">Az eszköz megnyitása →</span></a>')

def leader_card(l):
    linkek = " · ".join('<a href="'+esc(u)+'" rel="noopener" target="_blank">'+esc(c)+'</a>' for c,u in l["linkek"])
    return ('<article class="card leader-card"><h3 class="card-cim">'+esc(l["nev"])+'</h3>'
      '<p class="leader-szerep">'+esc(l["szerep"])+'</p><p class="card-leiras">'+esc(l["miert"])+'</p>'
      '<p class="leader-linkek">'+linkek+'</p></article>')

# ---------------------------------------------------------------- oldal-váz
NAV = (
 '<nav class="nav" aria-label="Fő navigáció"><div class="wrap nav-sor">'
 '<a class="logo" href="/">Kimi<span class="logo-mi">mi</span>t&nbsp;tud?</a>'
 '<button class="nav-nyit" aria-expanded="false" aria-label="Menü megnyitása"><span></span><span></span><span></span></button>'
 '<div class="nav-linkek" id="nav-linkek">'
 '<a href="/tananyag/">Tananyag</a><a href="/teszt/">Tudáspróba</a><a href="/badges/">Badges</a>'
 '<a href="/hirek/">Hírek</a><a href="/eszkozok/">Eszköztár</a><a href="/vezetok/">Vezetők</a><a href="/premium/">Kimit+</a>'
 '<a class="mobil-hirlevel" href="/hirlevel/">Hírlevél-feliratkozás</a></div>'
 '<div class="nav-akciok"><button class="kereso-nyit" type="button" aria-label="Keresés (Ctrl+K)"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg><span>Keresés</span></button>'
 '<button class="tema-valt" type="button" aria-label="Világos/sötét téma"><svg class="ikon-nap" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg><svg class="ikon-hold" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1111.2 3 7 7 0 0021 12.8z"/></svg></button>'
 '<a class="nav-fiok" href="/fiok/" title="Fiók / bejelentkezés">'
 '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0116 0"/></svg>'
 '<span>Fiók</span></a>'
 '<a class="btn btn-primary btn-sm" href="/hirlevel/">Hírlevél</a></div></div></nav>')

FOOTER = (
 '<footer class="footer"><div class="wrap footer-racs">'
 '<div><a class="logo" href="/">Kimi<span class="logo-mi">mi</span>t&nbsp;tud?</a>'
 '<p class="footer-szoveg">A magyar MI-magazin és tanulóplatform: napi hírösszefoglaló, gyakorlatias MI-mini-MBA, korosztályhoz igazítva.</p></div>'
 '<div><h3>Tanulás</h3><a href="/tananyag/">MI-mini-MBA</a><a href="/fogalmak/">Fogalomtár</a><a href="/eszkozok/">Eszköztár</a><a href="/vezetok/">Vezetők</a></div>'
 '<div><H3 class="footer-cim">Közösség</H3><a href="/hirek/">Napi hírek</a><a href="/hirlevel/">Hírlevél</a><a href="/premium/">Kimit+</a><a href="/rolunk/">Rólunk</a></div>'
 '<div><h3>Üzlet</h3><a href="/mediaajanlat/">Médiakínálat</a><a href="/premium/">Előfizetés</a><a href="/adatvedelem/">Adatvédelem</a></div></div>'
 '<div class="wrap footer-alj"><span>© '+str(datetime.date.today().year)+' Kimit tud? · Minden tartalom szerkesztett, forrásmegadással.</span>'
 '<span>Partnerlinkek: a bennük szereplő jelölések nem a szerkesztőség véleményétől függetlenül kerülnek ki.</span></div></footer>')

def L(t):
    """Felületi szöveg: kézzel írt STR -> override -> gép; magyarul változatlan."""
    if LANG=="hu": return t
    if t in i18n.STR:
        return i18n.chrome(t,LANG)
    return i18n.fordit(t,LANG)

def base_elotag(htmlsz):
    """Ha KIMITTUD_BASE be van állítva (pl. /kimittud), minden belső abszolút link elé kerül."""
    if not BASE:
        return htmlsz
    def csere(m):
        ut = m.group(2)
        if ut.startswith(BASE + "/") or ut == BASE:
            return m.group(0)
        return m.group(1) + BASE + "/" + ut
    return re.sub(r'(href="|src="|action="|content=")/([^/"][^"]*)', csere, htmlsz)

def i18n_prefixal(htmlsz):
    """HU-n kívül minden belső /-kezdetű hivatkozás kap nyelvi előtagot (/assets kivétel)."""
    if LANG=="hu" or not PFX: return htmlsz
    def csere(m):
        elotag, ut=m.group(1), m.group(2)
        if ut.startswith("assets/") or ut.startswith("en/") or ut.startswith("de/") or ut.startswith("mailto") or ut.startswith("#"): return m.group(0)
        return elotag+"/"+PFX+"/"+ut
    htmlsz=re.sub(r'(href="|src="|action=")/([^/][^"]*)', csere, htmlsz)
    for hu,(en,de) in i18n.STR.items():
        for elotag,vegzet in ((">","<"),(">", "</a>"),(">", "</span>"),(">", "&#160;</span>")):
            if LANG=="en" and hu in htmlsz:
                htmlsz=htmlsz.replace(elotag+hu+vegzet, ">"+en+vegzet)
            if LANG=="de" and hu in htmlsz:
                htmlsz=htmlsz.replace(elotag+hu+vegzet, ">"+de+vegzet)
    for hu,(en,de) in i18n.TAG_CIMEK.items():
        if LANG=="en" and hu in htmlsz: htmlsz=htmlsz.replace(hu, en)
        if LANG=="de" and hu in htmlsz: htmlsz=htmlsz.replace(hu, de)
    return htmlsz

def nav_sav():
    return NAV


# ---------------------------------------------------------------- szövegcsomópont-fordítás
_SZOVEG_CACHE = None

_SZOVEG_CACHE = None
_JSONLD_HELY = "\x00KTJSONLD%d\x00"
_SCRIPT_RE = re.compile(r'(<(script|style)\b[^>]*>)(.*?)(</\2>)', re.S | re.I)

def fordit_szovegcsomopontok(htmlsz, lang):
    """A generált HTML MINDEN látható szövegcsomópontját lefordítja (EN/DE).

    KÉT KRITIKUS SZABÁLY:
    1) A <script>/<style> blokkokat KIVESSZÜK a fordítás elől, különben a JSON-LD-ben
       lévő URL-ek és a BreadcrumbList nevei is gépi fordításra kerülnek (az URL-ek
       elromlanak). A blokkokat helyőrzővel védjük, a végén visszatesszük.
    2) A szövegcsomópontokat finditer-rel gyűjtjük (>szöveg<). A korábbi re.split-es
       megoldás off-by-one hibás volt: minden negyedik csomópontot találta csak el,
       és markup-töredékeket küldött a fordítónak — ez okozta, hogy az EN/DE oldalak
       részben magyarok maradtak.
    """
    if lang == "hu":
        return htmlsz
    global _SZOVEG_CACHE
    if _SZOVEG_CACHE is None:
        _SZOVEG_CACHE = {}
    gyorsito = _SZOVEG_CACHE.setdefault(lang, {})

    BRAND = ("Kimit tud?", "Kimit tud", "Kimittud", "MI-mini-MBA", "KiMitTud", "Kimit+")

    def alkalmas(t):
        t2 = t.strip()
        if len(t2) < 2:
            return False
        if t2 in BRAND or any(b in t2 for b in ("Kimit tud", "KiMitTud", "Kimit+")):
            return False
        if not re.search(r"[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]", t2):
            return False
        if re.match(r"^(https?://|/|mailto:)", t2):
            return False
        if re.fullmatch(r"[\d\s.,:;%–—-]+", t2):
            return False
        return True

    # --- 1) script/style blokkok kiemelése helyőrzővel ---
    vedett = []
    def elrejt(m):
        vedett.append(m.group(0))
        return _JSONLD_HELY % (len(vedett) - 1)
    dolgozo = _SCRIPT_RE.sub(elrejt, htmlsz)

    # --- 2) szövegcsomópontok helyes begyűjtése ---
    jeloltek = [m.group(1) for m in re.finditer(r">([^<]+)<", dolgozo) if alkalmas(m.group(1))]
    if not jeloltek:
        for i, blokk in enumerate(vedett):
            dolgozo = dolgozo.replace(_JSONLD_HELY % i, blokk)
        return dolgozo

    egyedi = list(dict.fromkeys(jeloltek))

    # --- 3) hiányzó fordítások ---
    hianyzo = [t for t in egyedi if i18n._kulcs(t) not in gyorsito]
    if hianyzo:
        i18n.fordit_tomeg(hianyzo, lang, keret_masodperc=180)
        friss = i18n._tolt(lang)
        for t in hianyzo:
            k = i18n._kulcs(t)
            if k in friss:
                gyorsito[k] = friss[k]

    # --- 4) visszaírás ---
    def csere(m):
        t = m.group(1)
        if not alkalmas(t):
            return m.group(0)
        ford = gyorsito.get(i18n._kulcs(t))
        if not ford:
            return m.group(0)
        elol = t[:len(t) - len(t.lstrip())]
        hatul = t[len(t.rstrip()):]
        return ">" + elol + ford.strip() + hatul + "<"

    dolgozo = re.sub(r">([^<]+)<", csere, dolgozo)

    # --- 5) védett blokkok visszahelyezése ---
    for i, blokk in enumerate(vedett):
        dolgozo = dolgozo.replace(_JSONLD_HELY % i, blokk)
    return dolgozo

def morzs(*elemek):
    """Morzsamenü: [('Kezdőlap','/'), ('Tananyag','/tananyag/'), ('Lecke','')]"""
    if not elemek:
        return ""
    sor = ['<nav class="morzs" aria-label="Morzsamenü">']
    for i, (nev, ut) in enumerate(elemek):
        utolso = i == len(elemek) - 1
        if utolso or not ut:
            sor.append('<span aria-current="page">' + esc(L(nev)) + '</span>')
        else:
            sor.append('<a href="' + fmt(ut) + '">' + esc(L(nev)) + '</a>')
            sor.append('<span aria-hidden="true">/</span>')
    sor.append('</nav>')
    return "".join(sor)

HREFLANG_MAP = {"hu": "hu", "en": "en", "de": "de"}


def _nyelvi_ut(alap_hu, cel_lang):
    """A HU alap-útvonalból (pl. 'lecke/abc.html') adott nyelvű abszolút URL.
    Mindig a KANONIKUS magyar útvonalból indulunk, ezért a slug helyesen honosodik."""
    u = alap_hu
    for pfx in ("en/", "de/"):
        if u.startswith(pfx):
            u = u[len(pfx):]
    if u.endswith("index.html"):
        u = u[:-len("index.html")]
    ut = i18n.slug_fordit(u, cel_lang) if u else ""
    elotag = {"hu": "", "en": "en/", "de": "de/"}[cel_lang]
    return META["domen"].rstrip("/") + "/" + (elotag + ut).lstrip("/")

def canonical_url(alap_hu):
    """A jelenlegi nyelv kanonikus abszolút URL-je."""
    return _nyelvi_ut(alap_hu, LANG)

def hreflang_blokkok(alap_hu):
    sor = []
    for lg in ("hu", "en", "de"):
        sor.append('<link rel="alternate" hreflang="' + HREFLANG_MAP[lg] +
                   '" href="' + _nyelvi_ut(alap_hu, lg) + '">')
    sor.append('<link rel="alternate" hreflang="x-default" href="' +
               _nyelvi_ut(alap_hu, "hu") + '">')
    sor.append('<link rel="canonical" href="' + canonical_url(alap_hu) + '">')
    return "".join(sor)

OG_KEP = "/assets/og-kep.png"

def og_blokkok(cim, leiras, fajl, tipus="website"):
    domen = META["domen"].rstrip("/")
    url = canonical_url(fajl)
    loc = {"hu": "hu_HU", "en": "en_US", "de": "de_DE"}.get(LANG, "hu_HU")
    return ('<meta property="og:url" content="' + esc(url) + '">'
      '<meta property="og:site_name" content="Kimit tud?">'
      '<meta property="og:type" content="' + tipus + '">'
      '<meta property="og:locale" content="' + loc + '">'
      '<meta property="og:image" content="' + domen + OG_KEP + '">'
      '<meta property="og:image:width" content="1200">'
      '<meta property="og:image:height" content="630">'
      '<meta name="twitter:card" content="summary_large_image">'
      '<meta name="twitter:title" content="' + esc(cim) + '">'
      '<meta name="twitter:description" content="' + esc(leiras) + '">'
      '<meta name="twitter:image" content="' + domen + OG_KEP + '">')

def ld_json(ob):
    return '<script type="application/ld+json">' + json.dumps(ob, ensure_ascii=False) + '</script>'

def page(fajl, cim, leiras, body, akt=None, og=None, ld=None):
    akt = akt or []
    kimenet = i18n.slug_fordit(fajl, LANG) if LANG != "hu" else fajl
    nav = NAV
    for a in akt: nav = nav.replace('href="/'+a+'"','href="/'+a+'" data-akt="1"')
    leiras = leiras or META["leiras"]
    if LANG!="hu":
        cim=i18n.fordit(cim,LANG); leiras=i18n.fordit(leiras,LANG)
    htmlout = ('<!DOCTYPE html>\n<html lang="'+LANG+'" data-tema="vilagos">\n<head>\n<meta charset="utf-8">\n'
      '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
      '<title>'+esc(cim if 'Kimit tud?' in cim else cim+' — Kimit tud?')+'</title>\n'
      '<meta name="description" content="'+esc(leiras)+'">\n'
      '<meta property="og:title" content="'+esc(cim)+'">\n<meta property="og:description" content="'+esc(leiras)+'">\n'
      + og_blokkok(cim, leiras, fajl, "article" if "/hirek/" in fajl or "/lecke/" in fajl else "website")
      + hreflang_blokkok(fajl) +
      '<meta name="theme-color" content="#F6F8FC" media="(prefers-color-scheme: light)">\n'
      '<meta name="theme-color" content="#12100E" media="(prefers-color-scheme: dark)">\n'
      '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 64 64\'%3E%3Crect width=\'64\' height=\'64\' rx=\'14\' fill=\'%231C1917\'/%3E%3Ctext x=\'32\' y=\'42\' font-family=\'Georgia,serif\' font-size=\'30\' fill=\'%23D9A521\' text-anchor=\'middle\'%3EMI%3C/text%3E%3C/svg%3E">\n'
      '<link rel="alternate" type="application/rss+xml" title="Kimit tud? — napi MI-hírek" href="/kimit-tud.xml">\n'
      '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
      '<link href="https://fonts.googleapis.com/css2?family=Cormorant:ital,wght@0,500;0,600;0,700;1,500&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'">\n'
      '<link rel="stylesheet" href="/assets/kimit.css?v=fdb04d32">\n'
      + (ld or '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Kimit tud?","url":"https://kimittud.com/","inLanguage":"hu-HU"}</script>') + '\n'
      '</head>\n<body>\n<a class="skip" href="#tartalom">Ugrás a tartalomra</a>\n'+ticker()+nav_sav()+
      '<main id="tartalom">'+body+'</main>'+FOOTER+
      '<div class="kereso-reteg" data-kereso hidden><div class="kereso-box" role="dialog" aria-modal="true" aria-label="Keresés">'
      '<input class="kereso-mezo" type="search" placeholder="Keresés: leckék, fogalmak, hírek…" aria-label="Keresés">'
      '<div class="kereso-eredmeny" role="listbox"></div></div></div>\n'
      '<script src="/assets/kimit.js?v=1f67fa0e" defer></script>\n</body>\n</html>')
    if LANG != "hu":
        htmlout = fordit_szovegcsomopontok(htmlout, LANG)
        htmlout = i18n.utvonal_honosit(htmlout, LANG)
    return base_elotag(i18n_prefixal(htmlout))

# ---------------------------------------------------------------- oldalak
build_badges.beallit(esc, slugify)   # közös segédek átadása (nincs kód-duplikáció)

def build_index():
    mgrid = "".join(module_card(m) for m in MODULES)
    _dig = digests_osszes()
    mai = _dig[0] if _dig else SEED_DIGESTS[0]
    hirek = "".join('<div class="news-kivonat">'+news_item(it, mai["datum"])+'</div>' for it in mai["tetelek"][:5])
    hirek += ('<div class="news-kivonat"><a class="hirek-osszes" href="/hirek/">'
              '<b>Összes hír és archívum</b><span>Napi kiadások, visszamenőleg</span></a></div>')
    leaders = "".join(leader_card(l) for l in LEADERS[:4])
    tools = "".join(tool_card(t) for t in TOOLS[:6])
    hero = ('<section class="hero hero-compact"><div class="wrap hero-sor">'
      '<p class="hero-cimke">MI-magazin és tanulóplatform · magyarul</p>'
      '<h1 class="hero-cim">Mindent, amit az <em>MI</em> tud&#160;—<br>és amit <em>neked</em> kell tudnod.</h1>'
      '<p class="hero-leiras">Napi válogatott hírek magyarul, nyolcmodulos MI-mini-MBA, korosztályra szűrt tananyag és eszköztár.</p>'
      '<div class="hero-akciok"><a class="btn btn-primary" href="/tananyag/">Elkezdem az MI-mini-MBA-t</a>'
      '<a class="btn btn-ghost" href="/hirek/">Mai MI-hírek</a></div>'
      '<ul class="hero-statisztika" aria-label="A platform számokban">'
      '<li><b>8</b><span>modul</span></li>'
      '<li><b>36</b><span>lecke</span></li>'
      '<li><b>3</b><span>vizsgaszint</span></li>'
      '<li><b>3</b><span>nyelv</span></li>'
      '</ul></div></section>')
    body = hero + age_bar() + (
      folytatas_kartya() + napi_kviz() + (
      '<section class="szakasz"><div class="wrap">'
      '<h2>Mai MI-kiadás <span class="szakasz-megj">'+hu_date(mai["datum"])+' · '+weekday_hu(mai["datum"])+'</span></h2>'
      '<div class="news-racs">'+hirek+'</div>'
      '<p class="szakasz-labl"><a href="/hirek/">Összes hír és archívum →</a></p>'+sponsor_slot("Főoldal · hír-kivonat")+'</div></section>') + napi_tortenelem() + (
      '<section class="szakasz szakasz-kozep"><div class="wrap">'
      '<h2>Az MI-mini-MBA: nyolc modul, a nulláról a gyakorlatig</h2>'
      '<p class="szakasz-leiras">Nem szaladcímek, hanem tananyag: minden modul leckékből, gyorstesztből és „próbáld ki” feladatokból áll. Állítsd be a korosztályod, és indulás.</p>'
      '<div class="kartya-racs">'+mgrid+'</div></div></section>') + (
      '<section class="szakasz"><div class="wrap">'
      '<h2>Akitől érdemes tanulni: a MI-térkép vezetői</h2>'
      '<div class="kartya-racs kartya-4">'+leaders+'</div>'
      '<p class="szakasz-labl"><a href="/vezetok/">Összes vezető és forrás →</a></p></div></section>') + (
      '<section class="szakasz szakasz-kozep"><div class="wrap">'
      '<h2>Eszköztár: mit, mire, mennyiért?</h2>'
      '<div class="kartya-racs kartya-3">'+tools+'</div>'
      '<p class="szakasz-labl"><a href="/eszkozok/">Teljes eszköztár →</a></p></div></section>') + (
      '<section class="szakasz hirlevel-sav"><div class="wrap hirlevel-sor">'
      '<h2>Kapd meg reggelente: a mai MI-kiadás a hírfeledbe</h2>'
      '<p>Egy levél, amit tényleg elolvasol: a nap 6 legfontosabb MI-híre magyarul, kétperces összefoglalóval. Ingyenes, leiratkozhatsz bármikor.</p>'
      '<form class="hirlevel-urlap" action="https://buttondown.email/kimittud" method="post">'
      '<label class="vizualis-rejtett" for="nl-email">E-mail-cím</label>'
      '<input id="nl-email" name="email" type="email" required placeholder="nev@pelda.hu">'
      '<button class="btn btn-primary" type="submit">Feliratkozom</button></form>'
      '<p class="uj-sor">Ígértünk: nincs spam, hetente legfeljebb öt levél, és a leiratkozás egy kattintás.</p></div></section>'))
    return page("index.html", "Kimit tud? — MI-magazin és tanulóplatform magyarul", META["leiras"], body, akt=[""])

def build_tananyag():
    modulok = "".join(module_card(m) for m in MODULES)
    osszes = ""
    for m in MODULES:
        lecke = "".join(lesson_card(l, m) for l in LESSONS if l["mid"]==m["id"])
        osszes += ('<section class="szakasz szakasz-kicsi" id="'+m["id"]+'"><div class="wrap">'
          '<h2>'+esc(m["cim"])+'</h2><p class="szakasz-leiras">'+esc(m["rovid"])+'</p>'
          '<div class="kartya-racs">'+lecke+'</div></div></section>')
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">MI-mini-MBA</p><h1 class="hero-cim hero-kicsi-cim">'+L("A tananyag: nyolc modul,")+' '+str(len(LESSONS))+' '+L("lecke")+'</h1>'
      '<p class="hero-leiras">'+L("Minden lecke 5–8 perc, gyakorlati feladatokkal és gyorstesztel. Állítsd be a korosztályodat — a lista csak azt mutatja, ami neked való.")+'</p>'
      '</div></section>') + age_bar() + (
      '<section class="szakasz szakasz-kozep"><div class="wrap"><h2>Modulok</h2>'
      '<div class="kartya-racs">'+modulok+'</div></div></section>') + osszes
    return page("tananyag/index.html","MI-mini-MBA — a teljes tananyag","Nyolc modulos, gyakorlatias MI-tananyag magyarul: leckék, gyorsteszt, korosztály-szűrővel.", body, akt=["tananyag"])

def build_module(m, mod_leckek):
    lecke = "".join(lesson_card(l, m) for l in mod_leckek)
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Modul · '+esc(m["szint"])+'</p><h1 class="hero-cim hero-kicsi-cim">'+esc(m["cim"])+'</h1>'
      '<p class="hero-leiras">'+esc(m["rovid"])+'</p></div></section>') + age_bar() + (
      '<section class="szakasz"><div class="wrap"><h2>Leckék ('+str(len(mod_leckek))+' db)</h2>'
      '<div class="kartya-racs">'+lecke+'</div>'
      '<p class="szakasz-labl"><a href="/tananyag/">← Vissza a tananyaghoz</a></p></div></section>')
    return page("tananyag/"+m["id"]+"/index.html", m["cim"]+" — MI-mini-MBA", m["rovid"], body, akt=["tananyag"])

def _lecke_szekciok(l):
    """A törzs h3 szakaszaira bontva — a tartalomjegyzékhez és az anchorokhoz."""
    szek = []
    akt = {"cim": None, "blokkok": []}
    for kind, text in l["torzs"]:
        if kind == "h3":
            if akt["blokkok"]:
                szek.append(akt)
            akt = {"cim": text, "blokkok": []}
        else:
            akt["blokkok"].append((kind, text))
    if akt["blokkok"] or akt["cim"]:
        szek.append(akt)
    return szek

def _anchor(cim, i):
    return "sz-" + str(i) + "-" + slugify(cim)[:40].rstrip("-")

def build_lesson(l, m, elozo, kovetkezo):
    szekciok = _lecke_szekciok(l)
    van_toc = sum(1 for x in szekciok if x["cim"]) >= 2

    # --- törzs, szakasz-anchorokkal ---
    torzs = ""
    for i, sz in enumerate(szekciok):
        if sz["cim"]:
            torzs += '<h3 class="szakasz-anchor" id="' + _anchor(sz["cim"], i) + '">' + esc(sz["cim"]) + '</h3>'
        for kind, text in sz["blokkok"]:
            if kind == "p":
                torzs += "<p>" + fogalom_kotesek(esc(text)) + "</p>"
            elif kind == "ul":
                torzs += "<ul>" + "".join("<li>" + esc(x) + "</li>" for x in text.split("|")) + "</ul>"

    # --- tartalomjegyzék ---
    toc = ""
    if van_toc:
        elemek = "".join(
            '<li><a href="#' + _anchor(sz["cim"], i) + '">' + esc(sz["cim"]) + '</a></li>'
            for i, sz in enumerate(szekciok) if sz["cim"])
        toc = ('<nav class="toc" aria-label="Tartalomjegyzék"><h2>Tartalom</h2><ol>' + elemek + '</ol></nav>')

    quiz = ""
    for i, q in enumerate(l["quiz"]):
        opc = "".join('<label class="quiz-opcio"><input type="radio" name="q' + str(i) + '" value="' + str(j) +
                      '"><span>' + esc(o) + '</span></label>' for j, o in enumerate(q["o"]))
        quiz += ('<div class="quiz-kerdes" data-v="' + str(q["v"]) + '"><h4>' + esc(q["k"]) + '</h4>' + opc +
                 '<p class="quiz-eredmeny" role="status"></p></div>')
    proba = "".join("<li>" + esc(x) + "</li>" for x in l["proba"])
    kor = " · ".join(l["ages"])

    nav_lecke = ('<nav class="lecke-navi" aria-label="Leckék"><a href="/tananyag/' + m["id"] + '/">← ' + esc(m["cim"]) + '</a>'
      + ('<a href="/lecke/' + elozo["fajl"] + '">← Előző</a>' if elozo else '')
      + ('<a href="/lecke/' + kovetkezo["fajl"] + '">Következő →</a>' if kovetkezo else '') + '</nav>')

    # --- kapcsolódó leckék: a modul többi leckéje (max 3) ---
    testverek = [x for x in LESSONS if x["mid"] == m["id"] and x["id"] != l["id"]][:3]
    kapcsolodo = ""
    if testverek:
        kartya = "".join(
            '<a href="/lecke/' + x["fajl"] + '"><b>' + esc(x["cim"]) + '</b>'
            '<span>' + str(x["percb"]) + ' perc · ' + esc(x["szint"]) + '</span></a>'
            for x in testverek)
        kapcsolodo = ('<section class="kapcsolodo"><h2>Kapcsolódó leckék</h2>'
                      '<div class="kapcsolodo-lista">' + kartya + '</div></section>')

    # --- megosztás ---
    megosztas = ('<div class="megosztas"><span class="megosztas-cimke">Megosztás</span>'
      '<button type="button" data-megoszt="nativ">Megosztom</button>'
      '<button type="button" data-megoszt="link">Link másolása</button>'
      '<a href="https://twitter.com/intent/tweet" data-megoszt="x" rel="nofollow noopener">X</a>'
      '<a href="https://www.linkedin.com/" data-megoszt="linkedin" rel="nofollow noopener">LinkedIn</a>'
      '<a href="mailto:" data-megoszt="email">E-mail</a></div>')

    body = ('<article class="lecke"><header class="lecke-fej"><div class="wrap">'
      + morzs(("Kezdőlap", "/"), ("Tananyag", "/tananyag/"), (m["cim"], "/tananyag/" + m["id"] + "/"), (l["cim"], None))
      + '<p class="hero-cimke">' + esc(m["cim"]) + '</p><h1 class="lecke-cim">' + esc(l["cim"]) + '</h1>'
      '<p class="lecke-meta">' + badge_szint(l["szint"]) + '<span class="badge">' + str(l["percb"]) +
      ' perc olvasás</span><span class="badge">' + esc(kor) + ' korosztály</span></p></div></header>'
      '<div class="wrap lecke-grid"><div class="lecke-torzs">'
      '<p class="lecke-rovid">' + esc(l["rovid"]) + '</p>'
      + lecke_eszkozok(l) + toc + torzs +
      '<aside class="kulcsgondolat"><strong>Kulcsgondolat</strong><p>' + esc(l["kulcsgondolat"]) + '</p></aside>'
      '<h3 class="szakasz-anchor" id="probald">Próbáld ki ma</h3><ol class="proba-lista">' + proba + '</ol>'
      '<section class="gyorsteszt" id="gyorsteszt"><h3 class="szakasz-anchor">Gyorsteszt</h3>' + quiz +
      '<p class="gyorsteszt-eredmeny" role="status"></p></section>'
      '<div class="lecke-kesz"><button class="btn btn-primary kesz-gomb" data-lesson="' + l["id"] +
      '" type="button">Megcsináltam ✓</button><span class="kesz-uzenet" role="status"></span></div>'
      + megosztas + kapcsolodo +
      '</div><aside class="lecke-oldal"><div class="lecke-oldal-box"><h3>Haladásod</h3>'
      '<p class="kicsi" data-lecke-haladas="' + l["id"] + '">—</p>'
      + (('<p><a class="btn btn-ghost btn-sm" href="/lecke/' + kovetkezo["fajl"] + '">Következő lecke →</a></p>') if kovetkezo else '')
      + '<p class="kicsi">Korosztály: ' + esc(kor) + '</p>'
      '<p class="kicsi">Minden lecke végén gyorsteszt van — az tartja fejedben.</p></div>'
      + '<div class="lecke-oldal-box"><h3>Vizsgázz</h3>'
      '<p class="kicsi">A modul anyagából KiMitTud badge-et szerezhetsz.</p>'
      '<p><a class="btn btn-ghost btn-sm" href="/badges/">Badge-ek →</a></p></div>'
      + sponsor_slot("Lecke · oldalsáv") + '</aside></div>'
      '<div class="wrap">' + nav_lecke + '</div></article>')

    # --- strukturált adat: LearningResource + BreadcrumbList ---
    ld1 = {"@context": "https://schema.org", "@type": "LearningResource", "name": l["cim"],
           "description": l["rovid"], "inLanguage": {"hu": "hu-HU", "en": "en", "de": "de"}[LANG],
           "learningResourceType": "Lesson", "timeRequired": "PT" + str(l["percb"]) + "M",
           "educationalLevel": l["szint"],
           "isPartOf": {"@type": "Course", "name": m["cim"]},
           "url": canonical_url("lecke/" + l["fajl"])}
    ld2 = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": L("Kezdőlap"), "item": _nyelvi_ut("index.html", LANG)},
        {"@type": "ListItem", "position": 2, "name": L("Tananyag"), "item": _nyelvi_ut("tananyag/index.html", LANG)},
        {"@type": "ListItem", "position": 3, "name": m["cim"], "item": _nyelvi_ut("tananyag/" + m["id"] + "/index.html", LANG)},
        {"@type": "ListItem", "position": 4, "name": l["cim"]}]}
    ld = ld_json(ld1) + ld_json(ld2)
    return page("lecke/" + l["fajl"], l["cim"] + " — MI-mini-MBA lecke", l["rovid"], body, akt=["tananyag"], ld=ld)

def cikk_url_elokeszit(d):
    """Minden digest-tételhez beállítja a stabil helyi cikk-URL-t (nyelvfüggetlen, a prefixáló adja hozzá a /en|/de előtagot)."""
    for it in d["tetelek"]:
        # Nyelvenként ÚJ slug: a cím nyelvenként fordul, ezért a slug is nyelvenként más.
        it["cikk_slug"] = slugify(it["cim"])[:80].rstrip("-") or "cikk"
        it["helyi_url"] = "/hirek/" + d["datum"] + "/" + it["cikk_slug"] + ".html"
    return d

def build_hirek():
    dig = ""
    for d in digests_osszes():
        cikk_url_elokeszit(d)
        tetelek = "".join('<div class="news-kivonat">'+news_item(it, d["datum"], d.get("forras_tipus"))+'</div>' for it in d["tetelek"])
        dig += ('<section class="szakasz" id="h'+d["datum"]+'"><div class="wrap">'
          '<h2>'+hu_date(d["datum"])+' · '+weekday_hu(d["datum"])+' <span class="szakasz-megj">'+esc(d.get("forras_tipus","szerkesztői")=="automatikus" and "automatikus + gépi fordítású" or "szerkesztői kiadás")+'</span></h2>'
          '<div class="news-racs">'+tetelek+'</div></div></section>')
    katsor = sorted({it["kat"] for d in digests_osszes() for it in d["tetelek"]})
    chipek = ''.join('<button class="kat-cimke" data-katszuro="'+esc(k)+'" type="button">'+esc(k)+'</button>' for k in katsor)
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Napi hírkiadás</p><h1 class="hero-cim hero-kicsi-cim">Mai MI-hírek magyarul</h1>'
      '<p class="hero-leiras">Naponta a hat legfontosabb MI-tétel magyar összefoglalóval, forrásmegadással. Az élő frissítés automatikusan pótolja a legújabbakat.</p></div></section>') + dig + (
      '<section class="szakasz szakasz-kozep"><div class="wrap"><h2>Élő frissítés</h2>'
      '<p class="szakasz-leiras">A böngésződ most is megkísérli élőben letölteni és lefordítani a legfrissebb nemzetközi híreket — ha a hálózat engedi.</p>'
      '<div class="news-racs" data-elevo-hirek aria-live="polite"><p class="kicsi">Betöltés…</p></div></div></section>')
    return page("hirek/index.html","Napi MI-hírek magyarul","Naponta hat MI-tétel magyar összefoglalóval, forrásmegadással.", body, akt=["hirek"])

def build_digest(d):
    """Hírkiadás: minden tételhez ELŐBB kiszámítjuk a helyi cikk URL-jét, csak utána renderelünk."""
    helyi_cikkek = []
    cikk_url_elokeszit(d)
    tetelek = "".join(news_item(it, d["datum"], d.get("forras_tipus")) for it in d["tetelek"])
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Hírkiadás · '+hu_date(d["datum"])+' · '+weekday_hu(d["datum"])+' · '+esc(d.get('forras_tipus','szerkesztői'))+'</p>'
      '<h1 class="hero-cim hero-kicsi-cim">'+esc(d["cim"])+'</h1>'
      '<p class="hero-leiras">Minden tétel teljes, magyar nyelvű cikkben olvasható — a forrás a cikk alján.</p></div></section>'
      '<section class="szakasz"><div class="wrap news-racs">'+tetelek+'</div></section>'
      '<section class="szakasz szakasz-kicsi"><div class="wrap"><p class="szakasz-labl"><a href="/hirek/">← Összes hírkiadás</a></p></div></section>')
    html_out = page("hirek/"+d["datum"]+".html", d["cim"], "A nap MI-hírei teljes magyar cikkekben.", body, akt=["hirek"])
    for it in d["tetelek"]:
        helyi_cikkek.append((it["helyi_url"].lstrip("/"), build_helyi_cikk(d, it)))
    return html_out, helyi_cikkek

def _cikk_anchorok(paragrafusok):
    """Bekezdés-anchorok a becsült olvasási időhöz és a kapcsolódó tartalomhoz."""
    return ["bek-" + str(i) for i in range(len(paragrafusok))]

def build_helyi_cikk(d, it):
    """TELJES magyar cikk a Kimit tud?-n. Az eredeti forrás hivatkozása a cikk ALJÁN."""
    u = it.get("url", "")
    kulso = u.startswith("http")
    paragrafusok = it.get("torzs") or []
    if not paragrafusok:
        paragrafusok = [it.get("osszefoglalas") or it.get("osszefoglalat", "")]
    torzs = "".join("<p>" + fogalom_kotesek(esc(p)) + "</p>" for p in paragrafusok)
    slug = it.get("cikk_slug") or (slugify(it["cim"])[:80].rstrip("-") or "cikk")
    forras_link = ('<a href="' + esc(u) + '" rel="noopener noreferrer" target="_blank">' + esc(it["forras"]) + '</a>'
                   if kulso else esc(it["forras"]))

    szavak = sum(len(p.split()) for p in paragrafusok)
    perc = max(1, round(szavak / 200))

    # megosztás
    megosztas = ('<div class="megosztas"><span class="megosztas-cimke">Megosztás</span>'
      '<button type="button" data-megoszt="nativ">Megosztom</button>'
      '<button type="button" data-megoszt="link">Link másolása</button>'
      '<a href="https://twitter.com/intent/tweet" data-megoszt="x" rel="nofollow noopener">X</a>'
      '<a href="https://www.linkedin.com/" data-megoszt="linkedin" rel="nofollow noopener">LinkedIn</a>'
      '<a href="https://www.facebook.com/" data-megoszt="facebook" rel="nofollow noopener">Facebook</a>'
      '<a href="mailto:" data-megoszt="email">E-mail</a></div>')

    # kapcsolódó: ugyanabból a kategóriából, legfeljebb 3
    testverek = [x for x in d["tetelek"] if x is not it and x.get("helyi_url")][:3]
    kapcsolodo = ""
    if testverek:
        kartya = "".join(
            '<a href="' + fmt(x["helyi_url"]) + '"><b>' + esc(x["cim"]) + '</b>'
            '<span>' + esc(x.get("kat", "")) + '</span></a>' for x in testverek)
        kapcsolodo = ('<section class="kapcsolodo"><h2>Kapcsolódó hírek</h2>'
                      '<div class="kapcsolodo-lista">' + kartya + '</div></section>')

    body = ('<article class="cikk"><header class="cikk-fej"><div class="wrap">'
      + morzs(("Kezdőlap", "/"), ("Hírek", "/hirek/"), (it["cim"], None))
      + '<p class="hero-cimke">' + hu_date(d["datum"]) + ' · ' + esc(it["kat"]) + ' · ' + str(perc) + ' perc</p>'
      '<h1 class="cikk-cim">' + esc(it["cim"]) + '</h1>'
      '<p class="cikk-rovid">' + esc(it.get("osszefoglalas") or it.get("osszefoglalat", "")) + '</p>'
      '</div></header>'
      '<div class="wrap cikk-torzs">' + torzs + megosztas +
      '<div class="cikk-forras"><h2>Forrás</h2>'
      '<p>Ezt a cikket a Kimit tud? szerkesztősége fordította és dolgozta fel magyarul. '
      'Az eredeti anyag: ' + forras_link + '. A szerzői jogok az eredeti kiadót illetik.</p>'
      + ('<p><a class="btn btn-ghost btn-sm" href="' + esc(u) + '" rel="noopener noreferrer" target="_blank">Eredeti cikk megnyitása →</a></p>' if kulso else '') +
      '</div>'
      '<div class="cikk-cta"><h2>Tanuld tovább</h2>'
      '<p>Ez a hír egy tananyaghoz kapcsolódik. Az MI-mini-MBA 8 modulban visz végig a nulláról a gyakorlatig.</p>'
      '<p><a class="btn btn-primary" href="/tananyag/">MI-mini-MBA indítása →</a>'
      '<a class="btn btn-ghost" href="/badges/">Badge-et szerzek →</a></p></div>'
      + kapcsolodo +
      '</div></article>')

    ld1 = {"@context": "https://schema.org", "@type": "NewsArticle",
           "headline": it["cim"],
           "description": it.get("osszefoglalas", ""),
           "inLanguage": {"hu": "hu-HU", "en": "en", "de": "de"}[LANG],
           "datePublished": d["datum"],
           "articleSection": it.get("kat", ""),
           "publisher": {"@type": "Organization", "name": "Kimit tud?"},
           "url": canonical_url("hirek/" + d["datum"] + "/" + slug + ".html")}
    if kulso:
        ld1["isBasedOn"] = u
    ld2 = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": L("Kezdőlap"), "item": _nyelvi_ut("index.html", LANG)},
        {"@type": "ListItem", "position": 2, "name": L("Hírek"), "item": _nyelvi_ut("hirek/index.html", LANG)},
        {"@type": "ListItem", "position": 3, "name": it["cim"]}]}
    ld = ld_json(ld1) + ld_json(ld2)
    return page("hirek/" + d["datum"] + "/" + slug + ".html", it["cim"] + " — Kimit tud?",
                it.get("osszefoglalas", ""), body, akt=["hirek"], ld=ld)

def build_eszkozok():
    kartyak = "".join(tool_card(t) for t in TOOLS)
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Eszköztár</p><h1 class="hero-cim hero-kicsi-cim">Melyik MI-eszköz mire jó — és mennyibe kerül?</h1>'
      '<p class="hero-leiras">Válogatott eszközök kategorizálva, árjelzéssel. Az árak változhatnak — döntés előtt nézd meg a gyártó oldalán.</p></div></section>'
      + eszkosz_wizard() + '<section class="szakasz"><div class="wrap"><div class="kartya-racs kartya-3">'+kartyak+'</div>'
      '<p class="kicsi" style="margin-top:2rem">Néhány link partnerlink: ezzel tartjuk fenn az ingyenes tartalmat. Ez nem módosítja az árakat.</p></div></section>')
    return page("eszkozok/index.html","MI-eszköztár — melyik eszköz mire jó?","Válogatott MI-eszközök kategorizálva, árjelzéssel.", body, akt=["eszkozok"])

def build_vezetok():
    kartyak = "".join(leader_card(l) for l in LEADERS)
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Vezetők és gondolkodók</p><h1 class="hero-cim hero-kicsi-cim">Kit érdemes követni — és miért?</h1>'
      '<p class="hero-leiras">A világ MI-térképének tizenhárom alakja: ipar, kutatás, oktatás, etika. Nekik a híreik jönnek a napi kiadásban is.</p></div></section>'
      '<section class="szakasz"><div class="wrap"><div class="kartya-racs kartya-3">'+kartyak+'</div></div></section>')
    return page("vezetok/index.html","MI-vezetők és gondolkodók — kit érdemes követni?","A világ MI-térképének tizenhárom alakja.", body, akt=["vezetok"])

def build_fogalmak():
    sorok = "".join('<div class="foglalom-sor" id="'+slugify(k)+'"><dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd></div>' for k,v in GLOSSARY)
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Fogalomtár</p><h1 class="hero-cim hero-kicsi-cim">MI-fogalmak, közérthetően</h1>'
      '<p class="hero-leiras">Amikor egy leckében egy kifejezés nem világos, itt a helye. A fogalmak a leckékben is kiemelve vannak.</p></div></section>'
      '<section class="szakasz"><div class="wrap"><dl class="foglalom-lista">'+sorok+'</dl></div></section>')
    return page("fogalmak/index.html","MI-fogalomtár — közérthetően","MI-fogalmak magyar magyarázattal.", body, akt=["fogalmak"])

def build_premium():
    body = ('<section class="hero"><div class="wrap hero-sor">'
      '<p class="hero-cimke">Kimit+ · előfizetés</p><h1 class="hero-cim">A napi kiadásból több: <em>Kimit+</em></h1>'
      '<p class="hero-leiras">Ami az ingyenesben jön: a napi hat tétel és a teljes mini-MBA. Ami a Kimit+ban jön: a mélyanyag, a gyakorlás, a közösség és az élő kérdés-válasz.</p>'
      '<div class="hero-akciok"><a class="btn btn-primary" href="/hirlevel/">Még csak hírlevelet kérek</a></div></div></section>'
      '<section class="szakasz"><div class="wrap"><h2>Csomagok</h2><div class="kartya-racs kartya-3">'
      + '<article class="card ar-card"><h3 class="card-cim">Ingyenes</h3><p class="ar-ar">0 Ft</p><ul class="ar-lista">'
        '<li>Napi hat MI-tétel magyarul</li><li>A teljes MI-mini-MBA</li><li>Fogalomtár, eszköztár</li></ul>'
        '<a class="btn btn-ghost" href="/hirlevel/">Hírlelvél-feliratkozás</a></article>'
      + '<article class="card ar-card ar-card-kiemelt"><span class="ar-jelzes">Ajánlott</span><h3 class="card-cim">Kimit+</h3><p class="ar-ar">2 990 Ft <span class="kicsi">/ hó</span> · vagy 24 900 Ft <span class="kicsi">/ év</span></p><ul class="ar-lista">'
        '<li>Minden, ami az ingyenesben</li><li>Heti mélyanyag: egy téma alaposan</li><li>Lecke-jegyzetek és PDF-összefoglalók</li><li>Havi élő kérdés-válasz</li><li>Korai hozzáférés új modulokhoz</li></ul>'
        '<a class="btn btn-primary" href="#" data-hamarosan>Korai hozzáférést kérek</a></article>'
      + '<article class="card ar-card"><h3 class="card-cim">Céges</h3><p class="ar-ar">Egyeztetés alapján</p><ul class="ar-lista">'
        '<li>Cégméretű MI-képzés (munkaidőben)</li><li>Saját folyamatokra szabott anyag</li><li>Szponzorálás és egyedi kiadások</li></ul>'
        '<a class="btn btn-ghost" href="mailto:ceges@kimittud.example">Kérek ajánlatot</a></article>'
      + '</div></div></section>')
    return page("premium/index.html","Kimit+ — az MI-tanulás előfizetése","Kimit+: mélyanyag, jegyzetek, élő Q&A. 2 990 Ft/hó vagy 24 900 Ft/év.", body, akt=["premium"])

def build_hirlevel():
    body = ('<section class="hero"><div class="wrap hero-sor">'
      '<p class="hero-cimke">Hírlevél</p><h1 class="hero-cim">A mai MI-kiadás, <em>reggelente a fiókodban</em></h1>'
      '<p class="hero-leiras">Egy levél, két perc: a nap hat MI-tétele magyar összefoglalóval. Ingyenes, és a leiratkozás egy kattintás.</p></div></section>'
      '<section class="szakasz"><div class="wrap"><form class="hirlevel-urlap hirlevel-nagy" action="https://buttondown.email/kimittud" method="post">'
      '<label class="vizualis-rejtett" for="nl2">E-mail-cím</label>'
      '<input id="nl2" name="email" type="email" required placeholder="nev@pelda.hu">'
      '<button class="btn btn-primary" type="submit">Feliratkozom</button></form>'
      '<ul class="ar-lista"><li>Napi hat tétel, magyarul</li><li>Heti egy mélyanyag-kivonat</li><li>Nincs spam, nincs adateladás</li></ul></div></section>')
    return page("hirlevel/index.html","Hírlevél — a mai MI-kiadás reggelente","Ingyenes napi MI-hírlevél magyarul.", body, akt=["hirlevel"])

def build_mediaajanlat():
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Médiakínálat</p><h1 class="hero-cim hero-kicsi-cim">Hirdess ott, ahol a magyar MI-tanulók minden nap járnak</h1>'
      '<p class="hero-leiras">Napi hírkiadás, tananyag és eszköztár — egy közösség, ami naponta visszatér. Helyek és árak lent.</p></div></section>'
      '<section class="szakasz"><div class="wrap"><h2>Helyek és árak (induló lista)</h2>'
      '<table class="ar-tabla"><thead><tr><th>Hely</th><th>Formátum</th><th>Ár</th></tr></thead><tbody>'
      '<tr><td>Főoldal</td><td>Szponzorált kártya, napi</td><td>120 000 Ft / hét</td></tr>'
      '<tr><td>Napi hírkiadás</td><td>Egy szponzor a kiadás tetején</td><td>60 000 Ft / kiadás</td></tr>'
      '<tr><td>Leckék oldalsávja</td><td>Szöveges hirdetés</td><td>40 000 Ft / hét</td></tr>'
      '<tr><td>Eszköztár</td><td>Kiemelt eszköz-kártya</td><td>80 000 Ft / hónap</td></tr>'
      '<tr><td>Hírlevél</td><td>Szponzorált szekció</td><td>45 000 Ft / levél</td></tr></tbody></table>'
      '<p class="kicsi">Az árak induló lista, induló közönséggel; a magyar piacon a banner-árak a Bitport 2026-os árlistájánál (330 000 Ft / hét) vannak — mi kisebb, célzott közönséggel indítunk.</p></div></section>'
      '<section class="szakasz szakasz-kicsi"><div class="wrap"><h2>Kapcsolat</h2>'
      '<p><a class="btn btn-primary" href="mailto:media@kimittud.example">Médiakérdés</a></p></div></section>')
    return page("mediaajanlat/index.html","Médiakínálat — hirdetés a Kimit tud?-n","Hirdetési helyek és árak a magyar MI-közönséghez.", body, akt=["mediaajanlat"])

def build_rolunk():
    p1 = "A név egy szójáték: a Kimit tud? úgy is olvasható, hogy „K(i)mit tud?” — és a MI a mesterséges intelligencia magyar rövidítése. Tehát: mit tud az MI? Ezt a kérdést kérjük el naponta, magyarul."
    p2 = "Nem hírgép vagyunk: minden kiadást emberi kéz válogat és foglalja össze, a nemzetközi forrásokkal együtt. A tananyagot pedagógiai célra építettük: leckék, gyakorlás, gyorsteszt — és korosztályra szűrhető tartalom."
    p3 = "Az oldalon néhány link partnerlink; ez tartja fenn az ingyenes tartalmat, és nem módosítja az árakat."
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">'+L("Rólunk")+'</p><h1 class="hero-cim hero-kicsi-cim">'+L("Miért Kimit tud?")+'</h1></div></section>'
      '<section class="szakasz"><div class="wrap lecke-torzs">'
      '<p>'+L(p1)+'</p><p>'+L(p2)+'</p><p>'+L(p3)+'</p></div></section>')
    return page("rolunk/index.html","Rólunk — Kimit tud?","A Kimit tud? küldetése: magyar MI-tudás mindenki számára.", body, akt=["rolunk"])

def build_adatvedelem():
    p1 = "A Kimit tud? oldalán nincs kötelező regisztráció. A hírlevél-feliratkozásnál az e-mail-címet csak a hírlevél küldésére kezeljük, a leiratkozás egy kattintás. A korosztály-beállítás és a lecke-állapot kizárólag a saját böngésződben tárolódik (localStorage), nem kerül hozzánk."
    p2 = "A külső linkek (források, eszközök) a céges adatkezelésük alatt állnak; a partnerlinkek nem gyűjtenek több adatot, mint amennyi a normál oldal-látogatáshoz kell."
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">'+L("Adatvédelem")+'</p><h1 class="hero-cim hero-kicsi-cim">'+L("Adatkezelési tájékoztató")+'</h1></div></section>'
      '<section class="szakasz"><div class="wrap lecke-torzs">'
      '<p>'+L(p1)+'</p><p>'+L(p2)+'</p>'
      '<p>'+L("Adatkezelési kérdés:")+' <a href="mailto:adatvedelem@kimittud.example">adatvedelem@kimittud.example</a></p>'
      '</div></section>')
    return page("adatvedelem/index.html","Adatkezelési tájékoztató","Adatkezelés a Kimit tud?-n: minimális, átlátható.", body)

def build_404():
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">404</p><h1 class="hero-cim hero-kicsi-cim">'+L("Ez az oldal még nem tudja magát")+'</h1>'
      '<p class="hero-leiras">'+L("Nem baj: a MI is téved néha. Próbáld a főoldalt vagy a keresést.")+'</p>'
      '<div class="hero-akciok"><a class="btn btn-primary" href="/">'+L("Főoldal")+'</a></div></div></section>')
    return page("404.html", L("Nem találtuk az oldalt"), L("Ez az oldal nem létezik — próbáld a főoldalt."), body)

# ---------------------------------------------------------------- RSS / sitemap / keresés
def build_rss(digests):
    digests = digests_osszes()
    items = ""
    for d in digests:
        for it in d["tetelek"]:
            items += ('<item><title>'+esc(it["cim"])+'</title><link>'+esc(META["domen"]+PFX+"/hirek/"+d["datum"]+".html")+'</link><description>'+esc(it.get("osszefoglalas") or it.get("osszefoglalat",""))+'</description>'
              '<pubDate>'+datetime.date.fromisoformat(d["datum"]).strftime("%a, %d %b %Y %H:%M:%S +0100")+'</pubDate></item>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Kimit tud? — napi MI-hírek</title>'
      '<link>'+META["domen"]+PFX+'/</link><description>'+esc(META["leiras"])+'</description><language>hu-hu</language>'+items+'</channel></rss>')


def eszkosz_wizard():
    return ('<section class="szakasz szakasz-kozep" id="varazslo"><div class="wrap">'
      '<h2>Melyik MI-eszköz nekem való?</h2><p class="szakasz-leiras">Három kérdés, és a lista a te céljaidra szűkül.</p>'
      '<div class="varazslo" data-varazslo>'
      '<div class="varazslo-lepes"><p class="varazslo-kerd">1. Mit akarsz elérni?</p>'
      ''.join('<button class="age-pill varazslo-opcio" type="button" data-vk="cel" data-vj="'+c+'">'+c+'</button>' for c in ["Szövegeket írni és javítani","Kutatni és tájékozódni","Képet/videót alkotni","Folyamatokat automatizálni","Tanulni, jegyzetelni"]) +
      '</div><div class="varazslo-lepes"><p class="varazslo-kerd">2. Mennyire vagy bátor?</p>'
      ''.join('<button class="age-pill varazslo-opcio" type="button" data-vk="szint" data-vj="'+c+'">'+c+'</button>' for c in ["Kezdő vagyok","Haladó vagyok"]) +
      '</div><div class="varazslo-lepes"><p class="varazslo-kerd">3. Mennyit költenél?</p>'
      ''.join('<button class="age-pill varazslo-opcio" type="button" data-vk="ar" data-vj="'+c+'">'+c+'</button>' for c in ["Először ingyenes","Fizet is, ha jó"]) +
      '</div><div class="varazslo-eredmeny" role="status" aria-live="polite"></div></div></div></section>')

def build_teszt():
    kerdek = ""
    for i,q in enumerate(DIAGNOSTIC["kerdesek"]):
        opc = "".join('<label class="quiz-opcio"><input type="radio" name="d'+str(i)+'" value="'+str(j)+'" data-mod="'+q["mod"]+'"><span>'+esc(o)+'</span></label>' for j,o in enumerate(q["o"]))
        kerdek += '<div class="quiz-kerdes" data-diag data-v="'+str(q["v"])+'"><h4>'+str(i+1)+'. '+esc(q["k"])+'</h4>'+opc+'</div>'
    modulok = "".join('<div class="diag-modul" data-mod="'+m["id"]+'" hidden><span>'+esc(m["cim"])+'</span><span class="diag-pont"></span></div>' for m in MODULES)
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">MI-tudáspróba</p><h1 class="hero-cim hero-kicsi-cim">'+esc(DIAGNOSTIC["cim"])+'</h1>'
      '<p class="hero-leiras">'+esc(DIAGNOSTIC["leiras"])+'</p></div></section>'
      '<section class="szakasz"><div class="wrap lecke-torzs">'+kerdek+
      '<div class="diag-eredmeny" hidden><h3>Az eredményed</h3>'+modulok+
      '<p class="diag-ajanlas">Javaslat: <a data-diag-ajanlas href="/tananyag/">—</a></p>'
      '<p class="kicsi">Az eredmény csak a te böngésződben tárolódik.</p></div></div></section>')
    return page("teszt/index.html","MI-tudáspróba — hol állsz most?",DIAGNOSTIC["leiras"], body)

def build_hogyan():
    sz = "".join('<h3>'+L(c)+'</h3><p>'+L(t)+'</p>' for c,t in MOTHOD["szakaszok"])
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">'+L("Transzparencia")+'</p><h1 class="hero-cim hero-kicsi-cim">'+L(MOTHOD["cim"])+'</h1>'
      '<p class="hero-leiras">'+L(MOTHOD["leiras"])+'</p></div></section>'
      '<section class="szakasz"><div class="wrap lecke-torzs">'+sz+
      '<p class="kicsi">'+L("Kérdésed a módszertanról:")+' <a href="mailto:szerkesztoseg@kimittud.example">szerkesztoseg@kimittud.example</a></p></div></section>')
    return page("hogyan-dolgozunk/index.html", L("Hogyan dolgozunk — Kimit tud? módszertan"), L(MOTHOD["leiras"]), body)

def build_olvasnavalo():
    body = ('<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Olvasnivaló</p><h1 class="hero-cim hero-kicsi-cim">A te listád</h1>'
      '<p class="hero-leiras">A leckéknél az „Olvasnivalóra” gombbal mentett anyagok — csak a te böngésződben.</p></div></section>'
      '<section class="szakasz"><div class="wrap"><div class="kartya-racs" data-olvasnavalo-lista>'
      '<p class="kicsi">Még üres: nyisd meg bármelyik leckét, és nyomd meg az „Olvasnivalóra” gombot.</p></div></div></section>')
    return page("olvasnavalo/index.html","Olvasnivaló — Kimit tud?","A mentett leckéid listája.", body)

def fordit_adatok(lang):
    """Tartalom-struktúrák gépi fordítása (diszkelve) — build-globálok újrakötése."""
    import content_data as cd
    gyors_mod=__import__("os").environ.get("KIMITTUD_GYORS")=="1"
    gyujto=[]
    def G(x):
        if isinstance(x,str): gyujto.append(x)
        elif isinstance(x,list):
            for i in x: G(i)
        elif isinstance(x,tuple):
            for i in x: G(i)
        elif isinstance(x,dict):
            for v in x.values(): G(v)
    for ds in (MODULES,LESSONS,LEADERS,TOOLS,FACTS,SEED_DIGESTS,[[k,v] for k,v in GLOSSARY],[DIAGNOSTIC,QUIZ_BANK]):
        G(ds)
    egyedi=list(dict.fromkeys([t for t in gyujto if t.strip()]))
    if gyors_mod:
        # GYORS: a commitolt cache-ből dolgozunk, hálózat nélkül.
        # (Korábban identity map volt — az mindent magyarul hagyott a CI-ben!)
        fordit=i18n.fordit_cache_csak(egyedi,lang)
    else:
        fordit=i18n.fordit_tomeg(egyedi,lang)
    print(" fordítandó:",len(egyedi),"kifejezés;",len(fordit),"friss fordítás")
    ATUGROTT={"datum","url","link","id","mid","ages","percb","v","fajl","icona","tagok","kategoria"}
    def T(x):
        if isinstance(x,str):
            if not x.strip(): return x
            kulcs=i18n._kulcs(x)
            return fordit.get(kulcs,x)
        if isinstance(x,list): return [T(i) for i in x]
        if isinstance(x,tuple): return tuple(T(i) for i in x)
        if isinstance(x,dict): return {k:(v if k in ATUGROTT else T(v)) for k,v in x.items()}
        return x
    globals()["MODULES"]=[T(m) for m in MODULES_TARTALOM]
    globals()["LESSONS"]=[T(l) for l in LESSONS_TARTALOM]
    for m in MODULES: m["jelles"]=m.get("jelles","")
    for l in LESSONS: l["fajl"]=l["id"]+"-"+slugify(l["cim"])[:80].rstrip("-")+".html"
    globals()["LEADERS"]=[T(x) for x in LEADERS_TARTALOM]
    globals()["TOOLS"]=[T(x) for x in TOOLS_TARTALOM]
    globals()["GLOSSARY"]=[(T(k),T(v)) for k,v in GLOSSARY_TARTALOM]
    globals()["FACTS"]=[T(x) for x in FACTS_TARTALOM]
    globals()["SEED_DIGESTS"]=[T(x) for x in DIGESTS_TARTALOM]

def main():
    # Nyelvi őrásszer: a magyar szövegek automatikus lintje és javítása építés előtt.
    try:
        import automation.hu_lint as _hulint
        _hulint.futtat_fix()
    except Exception as _hhiba:
        print("watchguard kihagyva:",_hhiba)
    nyelvek=[("hu","",""),("en","en","English"),("de","de","Deutsch")]
    # eredeti tartalom megőrzése a fordításhoz
    globals()["MODULES_TARTALOM"]=list(MODULES); globals()["LESSONS_TARTALOM"]=list(LESSONS)
    globals()["LEADERS_TARTALOM"]=list(LEADERS); globals()["TOOLS_TARTALOM"]=list(TOOLS)
    globals()["GLOSSARY_TARTALOM"]=list(GLOSSARY); globals()["FACTS_TARTALOM"]=list(FACTS)
    globals()["DIGESTS_TARTALOM"]=list(SEED_DIGESTS)
    if len(sys.argv)>1 and sys.argv[1]=="--csak-hu": nyelvek=nyelvek[:1]
    gyors_mod="KIMITTUD_GYORS" in __import__("os").environ
    for lang,pfx,nev in nyelvek:
        globals()["LANG"]=lang; globals()["PFX"]=pfx
        if lang!="hu": fordit_adatok(lang)
        else: globals()["MODULES"]=MODULES_TARTALOM; globals()["LESSONS"]=LESSONS_TARTALOM; globals()["LEADERS"]=LEADERS_TARTALOM; globals()["TOOLS"]=TOOLS_TARTALOM; globals()["GLOSSARY"]=GLOSSARY_TARTALOM; globals()["FACTS"]=FACTS_TARTALOM; globals()["SEED_DIGESTS"]=DIGESTS_TARTALOM
        for l in LESSONS: l["fajl"]=l["id"]+"-"+slugify(l["cim"])[:80].rstrip("-")+".html"
        if lang != "hu":
            lef = forditas_lefedettseg(lang)
            print(f"  {lang} coverage: {lef*100:.0f}%")
            if lef < 0.85 and (OUT/(pfx or "")).exists():
                print(f"  !! {lang}: coverage {lef*100:.0f}% < 85% — previous build kept")
                continue
        globals()["URL_TERKEP"]={l["fajl"]:(pfx+"/lecke/"+l["fajl"]) for l in LESSONS}
        globals()["URL_TERKEP_HU"]={l2["fajl"]:(pfx+"/lecke/"+l["fajl"]) for l,l2 in zip(LESSONS_TARTALOM,LESSONS) if l["id"]==l2["id"]}
        globals()["URL_TERKEP_HU"]={l["fajl"]:(pfx+"/lecke/"+l2["fajl"]) for l,l2 in zip(LESSONS_TARTALOM,LESSONS) if l["id"]==l2["id"]}
        epites(OUT/(pfx if pfx else ""))
        print("nyelv kész:",lang)


def forditas_lefedettseg(lang):
    """Becsült fordítási lefedettség (override + cache) az EN/DE build előtti védőhálóhoz."""
    try:
        gyujto = []
        def g(x):
            if isinstance(x, str): gyujto.append(x)
            elif isinstance(x, (list, tuple)):
                for i in x: g(i)
            elif isinstance(x, dict):
                for v in x.values(): g(v)
        for ds in (MODULES_TARTALOM, LESSONS_TARTALOM, LEADERS_TARTALOM,
                   TOOLS_TARTALOM, FACTS_TARTALOM, DIGESTS_TARTALOM,
                   [[a, b] for a, b in GLOSSARY_TARTALOM],
                   [DIAGNOSTIC, QUIZ_BANK, MOTHOD],
                   [p for t in CIKK_TORZSEK.values() for p in t]):
            g(ds)
        def szoveg(t):
            t = t.strip()
            if len(t) < 2:
                return False
            if re.fullmatch(r"[a-z0-9_\-]+", t):     # m1, chip, home — azonosítók, nem szöveg
                return False
            if re.fullmatch(r"[\d\s.,:;%–—-]+", t):
                return False
            return bool(re.search(r"[A-Za-zÁÉÍÓÖŐÚÜŰáéíóöőúüű]", t))
        egyedi = list(dict.fromkeys([t for t in gyujto if szoveg(t)]))
        c = i18n._tolt(lang)
        jo = sum(1 for t in egyedi
                 if i18n._override(t, lang)
                 or (i18n._kulcs(t) in c and c[i18n._kulcs(t)].strip() != t.strip()))
        return jo / max(len(egyedi), 1)
    except Exception:
        return 0.0

def epites(OUT):
    # Minden digest-tétel helyi cikk-URL-jét ELŐRE kiszámítjuk, hogy az index is helyes linket kapjon.
    for _d in digests_osszes():
        cikk_url_elokeszit(_d)
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT/"assets").mkdir(parents=True)
    _mapn = lambda x: i18n.slug_fordit(x, LANG) if LANG != "hu" else x
    for _m in ("tananyag","lecke","hirek","eszkozok","vezetok","fogalmak",
               "premium","hirlevel","mediaajanlat","badges","fiok"):
        (OUT/_mapn(_m)).mkdir(parents=True, exist_ok=True)
    for _sz in build_badges.BADGE_SZINTEK:
        (OUT/"badges"/_sz["id"]).mkdir(parents=True, exist_ok=True)
    for _m in ("rolunk","adatvedelem","hogyan-dolgozunk","olvasnavalo","teszt"):
        (OUT/_mapn(_m)).mkdir(parents=True, exist_ok=True)
    # leckék: id+slug fájlnevek
    by_mod = {m["id"]: [] for m in MODULES}
    for i,l in enumerate(LESSONS):
        l["fajl"] = l["id"]+"-"+slugify(l["cim"][:60])+".html"
    for l in LESSONS:
        l["fajl"] = l["id"]+"-"+slugify(l["cim"])[:80].rstrip("-")+".html"
        by_mod[l["mid"]].append(l)
    mod_index = {m["id"]: m for m in MODULES}
    for i,m in enumerate(MODULES):
        m["jelles"] = "M"+str(i+1)
    # lapok
    pages = []
    pages.append(("index.html", build_index()))
    pages.append(("tananyag/index.html", build_tananyag()))
    for m in MODULES:
        pages.append(("tananyag/"+m["id"]+"/index.html", build_module(m, by_mod[m["id"]])))
    flat = []
    for m in MODULES:
        mod_leckek = by_mod[m["id"]]
        for j,l in enumerate(mod_leckek):
            elozo = mod_leckek[j-1] if j>0 else None
            kovetkezo = mod_leckek[j+1] if j+1<len(mod_leckek) else None
            flat.append(("lecke/"+l["fajl"], build_lesson(l, m, elozo, kovetkezo)))
    pages += flat
    pages.append(("hirek/index.html", build_hirek()))
    for d in digests_osszes():
        digest_html, helyi = build_digest(d)
        pages.append(("hirek/"+d["datum"]+".html", digest_html))
        pages.extend(helyi)
    pages.append(("eszkozok/index.html", build_eszkozok()))
    pages.append(("vezetok/index.html", build_vezetok()))
    pages.append(("fogalmak/index.html", build_fogalmak()))
    pages.append(("badges/index.html", build_badges.badges_oldal(page, LANG)))
    for _sz in build_badges.BADGE_SZINTEK:
        pages.append(("badges/"+_sz["id"]+"/index.html", build_badges.vizsga_oldal(_sz, page, LANG)))
    pages.append(("fiok/index.html", build_badges.fiok_oldal(page, LANG)))
    pages.append(("premium/index.html", build_premium()))
    pages.append(("hirlevel/index.html", build_hirlevel()))
    pages.append(("mediaajanlat/index.html", build_mediaajanlat()))
    pages.append(("rolunk/index.html", build_rolunk()))
    pages.append(("adatvedelem/index.html", build_adatvedelem()))
    pages.append(("teszt/index.html", build_teszt()))
    pages.append(("hogyan-dolgozunk/index.html", build_hogyan()))
    pages.append(("olvasnavalo/index.html", build_olvasnavalo()))
    pages.append(("404.html", build_404()))
    # írás
    for rel, html_text in pages:
        if LANG != "hu":
            rel = i18n.slug_fordit(rel, LANG)   # EN/DE: honosított útvonal (tananyag → curriculum)
        p = OUT/rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html_text, encoding="utf-8")
    # statikus host-fájlok (GitHub Pages / Cloudflare / Netlify)
    (OUT/".nojekyll").write_text("", encoding="utf-8")
    (OUT/"_headers").write_text(
        "/*\n"
        "  X-Frame-Options: SAMEORIGIN\n"
        "  X-Content-Type-Options: nosniff\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  Permissions-Policy: geolocation=(), microphone=(), camera=()\n"
        "\n"
        "/assets/*\n"
        "  Cache-Control: public, max-age=31536000, immutable\n"
        "\n"
        "/*.html\n"
        "  Cache-Control: public, max-age=0, must-revalidate\n", encoding="utf-8")
    # assets másolás
    shutil.copytree(ROOT/"assets", OUT/"assets", dirs_exist_ok=True)
    # keresési index — az útvonalak NYELVENKÉNT honosítva (különben az EN keresés a HU fába vitt)
    def _u(p):
        # a vezető perjelet LE KELL venni, különben a slug_fordit első eleme üres
        # marad és nem honosítja a szegmenst (tananyag -> curriculum).
        tiszta = p.lstrip("/")
        hp = i18n.slug_fordit(tiszta, LANG) if LANG != "hu" else tiszta
        return ((PFX + "/") if PFX else "") + hp.lstrip("/")
    idx = []
    for m in MODULES:
        idx.append({"t":L("Modul")+": "+m["cim"],"u":_u("/tananyag/"+m["id"]+"/"),"d":m["rovid"],"k":"modul"})
    for l in LESSONS:
        idx.append({"t":l["cim"],"u":_u("/lecke/"+l["fajl"]),"d":l["rovid"],"k":"lecke"})
    idx += [{"t":L("Fogalom")+": "+k,"u":_u("/fogalmak/"),"d":v,"k":"fogalom"} for k,v in GLOSSARY]
    for t in TOOLS: idx.append({"t":L("Eszköz")+": "+t["nev"],"u":_u("/eszkozok/"),"d":t["mit"],"k":"eszköz"})
    (OUT/"assets/search-index.json").write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
    (OUT/"assets"/("search-index-"+LANG+".json")).write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
    # legfrissebb digest a böngészőnek — a LEGFRISSEBB kiadás (nem a seed!)
    _osszes = digests_osszes()
    mai = _osszes[0] if _osszes else SEED_DIGESTS[0]
    (OUT/"assets/news-latest.json").write_text(json.dumps(mai, ensure_ascii=False), encoding="utf-8")
    # RSS + sitemap + robots
    (OUT/"kimit-tud.xml").write_text(build_rss(_osszes), encoding="utf-8")  # build_rss maga tölti az összeset
    sm = ['<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    _domen = META["domen"].rstrip("/")
    for rel, _ in pages:
        # az ÍRÁSKOR használt (honosított) útvonalat használjuk, nem a nyers magyar rel-t
        rel_h = i18n.slug_fordit(rel, LANG) if LANG != "hu" else rel
        u = rel_h[:-len("index.html")] if rel_h.endswith("index.html") else rel_h
        sm.append("<url><loc>" + _domen + "/" + ((PFX + "/") if PFX else "") + u.lstrip("/") + "</loc></url>")
    sm.append("</urlset>")
    (OUT/"sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
    # leckék térkép az Olvasnivalónak + llms.txt
    (OUT/"assets/tools.json").write_text(json.dumps([{"nev":t["nev"],"kat":t["kat"],"ar":t["ar"],"link":t["link"],"mit":t["mit"]} for t in TOOLS], ensure_ascii=False), encoding="utf-8")
    (OUT/"assets/modulok.json").write_text(json.dumps({m["id"]:{"cim":m["cim"],"u":"/tananyag/"+m["id"]+"/"} for m in MODULES}, ensure_ascii=False), encoding="utf-8")
    (OUT/"assets/pages-map.json").write_text(json.dumps({l["id"]:{"t":l["cim"],"u":"/lecke/"+l["fajl"],"m":l["mid"]} for l in LESSONS}, ensure_ascii=False), encoding="utf-8")
    llms = ["# Kimit tud? — magyar MI-magazin és tanulóplatform","",
      "- [Főoldal]("+META["domen"]+"/): napi kiadás, modulok",
      "- [MI-mini-MBA]("+META["domen"]+"/tananyag/): 8 modul, "+str(len(LESSONS))+" lecke",
      "- [Napi hírek]("+META["domen"]+"/hirek/): magyar összefoglalók, forrásokkal",
      "- [Eszköztár]("+META["domen"]+"/eszkozok/), [Vezetők]("+META["domen"]+"/vezetok/), [Fogalomtár]("+META["domen"]+"/fogalmak/)",
      "- [MI-tudáspróba]("+META["domen"]+"/teszt/), [Módszertan]("+META["domen"]+"/hogyan-dolgozunk/)",
      "- [Hírlevél]("+META["domen"]+"/hirlevel/), [Kimit+]("+META["domen"]+"/premium/)"]
    (OUT/"llms.txt").write_text("\n".join(llms)+"\n", encoding="utf-8")
    (OUT/"robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: "+META["domen"]+"/sitemap.xml\n")
    if LANG!="hu":
        kozos=ROOT/"site"/"assets"; kozos.mkdir(parents=True,exist_ok=True)
        (kozos/("search-index-"+LANG+".json")).write_text(json.dumps(idx,ensure_ascii=False),encoding="utf-8")
        (kozos/("news-latest-"+LANG+".json")).write_text(json.dumps(_osszes[0] if _osszes else SEED_DIGESTS[0],ensure_ascii=False),encoding="utf-8")
        (kozos/("pages-map-"+LANG+".json")).write_text(json.dumps({l["id"]:{"t":l["cim"],"u":_u("/lecke/"+l["fajl"]),"m":l["mid"]} for l in LESSONS},ensure_ascii=False),encoding="utf-8")
        (kozos/("tools-"+LANG+".json")).write_text(json.dumps([{"nev":t["nev"],"kat":t["kat"],"ar":t["ar"],"link":t["link"],"mit":t["mit"]} for t in TOOLS],ensure_ascii=False),encoding="utf-8")
        (kozos/("modulok-"+LANG+".json")).write_text(json.dumps({m["id"]:{"cim":m["cim"],"u":_u("/tananyag/"+m["id"]+"/")} for m in MODULES},ensure_ascii=False),encoding="utf-8")
    print("OK:", len(pages), "oldal a site/ mappába")

if __name__=="__main__":
    main()
