# -*- coding: utf-8 -*-
"""Badge-, vizsga- és fiók-oldalak generátora (a build.py-ból hívva)."""
import json, html, urllib.parse
from content_badges import BADGE_SZINTEK, VIZSGAK, BADGE_LEIRAS

def esc(x): return html.escape(str(x), quote=True)
def slugify(s):
    m={"á":"a","é":"e","í":"i","ó":"o","ö":"o","ő":"o","ú":"u","ü":"u","ű":"u"}
    o=[]
    for ch in s.lower():
        if ch in m: o.append(m[ch])
        elif ch.isalnum(): o.append(ch)
        elif ch.isspace() or ch in "-–—,.:;!?/()": o.append("-")
    t="".join(o)
    while "--" in t: t=t.replace("--","-")
    return t.strip("-")

IKONOK = {
 "bronz":'<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-2.5L17 22l-1.5-8"/></svg>',
 "ezust":'<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-2.5L17 22l-1.5-8"/><path d="M12 5l1.2 2.4 2.6.4-1.9 1.8.5 2.6L12 11l-2.4 1.2.5-2.6L8.2 7.8l2.6-.4z"/></svg>',
 "arany":'<svg viewBox="0 0 24 24" width="46" height="46" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 2l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 15.3 6.8 18l1-5.8L3.6 8.1l5.8-.8z"/><circle cx="12" cy="10" r="2.2"/></svg>',
}

def vizsga_oldal(szint, page_fn, L):
    sid = szint["id"]
    kerdesek = VIZSGAK[sid]
    # a helyes válaszokat NEM tesszük a HTML-be — csak a kérdés-azonosítót
    kerdes_html = ""
    for i, q in enumerate(kerdesek):
        opc = "".join(
          '<label class="vizsga-opcio"><input type="radio" name="q%d" value="%d"><span>%s</span></label>' % (i, j, esc(o))
          for j, o in enumerate(q["o"]))
        kerdes_html += ('<div class="vizsga-kerdes" data-q="%d" role="group" aria-labelledby="kv%d">'
                        '<p class="vizsga-kerdes-cim" id="kv%d"><span class="vizsga-szam">%d.</span> %s</p>'
                        '<div class="vizsga-opciok">%s</div></div>'
                        % (i, i, i, i+1, esc(q["k"]), opc))
    body = (
      '<section class="hero hero-kicsi"><div class="wrap">'
      '<a class="cikk-vissza" href="/badges/">← Badges</a>'
      '<p class="hero-cimke">KiMitTud vizsga · %s szint</p>'
      '<h1 class="hero-cim hero-kicsi-cim">%s</h1>'
      '<p class="hero-leiras">%s</p>'
      '<p class="vizsga-meta"><span class="badge">%d kérdés</span><span class="badge">%d%% a sikeres vizsga</span><span class="badge">kb. %d perc</span><span class="badge">%s</span></p>'
      '</div></section>'
      '<section class="szakasz"><div class="wrap vizsga-wrap">'
      '<form class="vizsga-urlap" data-vizsga="%s" data-kuszob="%d" novalidate>'
      '%s'
      '<div class="vizsga-vegeredmeny" role="status" aria-live="polite" hidden></div>'
      '<div class="vizsga-akciok"><button class="btn btn-primary" type="submit">Vizsga beküldése</button>'
      '<a class="btn btn-ghost" href="/badges/">Mégsem</a></div>'
      '</form>'
      '<aside class="vizsga-info"><h2>Mi történik beküldés után?</h2>'
      '<ol><li>Azonnal kiértékeljük (%d%% felett sikeres).</li>'
      '<li>Sikeres vizsga esetén megkapod a <strong>%s</strong> badge-et.</li>'
      '<li>Ha van fiókod, a badge a profilodra kerül és letölthető.</li>'
      '<li>Főképp: a vizsga a tanulást méri — nem a szerencsét. Egy próbálkozás ingyenes.</li></ol>'
      '<p class="kicsi">A válaszok a böngésződben értékelődnek ki; a helyes megoldásokat nem küldjük a HTML-be.</p>'
      '</aside></div></section>'
    ) % (esc(szint["nev"].replace("KiMitTud ","")), esc(szint["nev"]), esc(BADGE_LEIRAS[sid]),
          len(kerdesek), szint["kuszob"], szint["idotartam"], esc(szint["hiv"]),
          esc(sid), szint["kuszob"], kerdes_html, szint["kuszob"], esc(szint["nev"]))
    return page_fn("badges/"+sid+"/index.html", szint["nev"]+" vizsga — KiMitTud", szint["leiras"], body, akt=["badges"])

def badges_oldal(page_fn, L):
    kartyak = ""
    for sz in BADGE_SZINTEK:
        kartyak += (
          '<article class="card badge-kartya badge-%s">'
          '<span class="badge-ikon">%s</span>'
          '<h2 class="card-cim">%s</h2>'
          '<p class="badge-szint-jel">%s szint</p>'
          '<p class="card-leiras">%s</p>'
          '<ul class="ar-lista"><li>%s</li><li>%d kérdés · %d%% küszöb</li><li>Kb. %d perc</li></ul>'
          '<a class="btn btn-primary" href="/badges/%s/">Vizsga indítása →</a>'
          '<p class="badge-allapot" data-badge="%s"></p>'
          '</article>') % (esc(sz["id"]), IKONOK.get(sz["ikon"], ""), esc(sz["nev"]),
                            esc(sz["nev"].replace("KiMitTud ","")), esc(sz["leiras"]), esc(sz["hiv"]),
                            len(VIZSGAK[sz["id"]]), szz_kuszob(sz), sz["idotartam"],
                            esc(sz["id"]), esc(sz["id"]))
    body = (
      '<section class="hero"><div class="wrap hero-sor">'
      '<p class="hero-cimke">KiMitTud badges</p>'
      '<h1 class="hero-cim">Tudd, hogy tudod — <em>és bizonyítsd is.</em></h1>'
      '<p class="hero-leiras">Három szint, három vizsga, három badge. Az MI-mini-MBA anyagából vizsgázhatsz, '
      'és a sikeres vizsgáról ellenőrizhető, letölthető KiMitTud badge-et kapsz. '
      'Az Alap szinttel kezdd — a vizsga ingyenes.</p>'
      '<div class="hero-akciok"><a class="btn btn-primary" href="/badges/alap/">Alapvizsga indítása</a>'
      '<a class="btn btn-ghost" href="/tananyag/">Előbb tanulok</a></div></div></section>'
      '<section class="szakasz"><div class="wrap"><h2>A három szint</h2>'
      '<div class="kartya-racs kartya-3">'+kartyak+'</div></div></section>'
      '<section class="szakasz szakasz-kozep"><div class="wrap"><h2>Hogyan működik?</h2>'
      '<div class="grid12">'
      '<div class="g-3"><h3>1. Tanulj</h3><p>A 36 leckés MI-mini-MBA adja az anyagot. A vizsgák a modulokra épülnek.</p></div>'
      '<div class="g-3"><h3>2. Vizsgázz</h3><p>20 kérdés szintenként, 70–75% küszöb. Az értékelés azonnali.</p></div>'
      '<div class="g-3"><h3>3. Kapd meg a badge-et</h3><p>Sikeres vizsga után megkapod a badge-et a neveddel és a dátummal.</p></div>'
      '<div class="g-3"><h3>4. Oszd meg</h3><p>A badge-nek publikus ellenőrző oldala van — linkkel, tanúsítvánnyal.</p></div>'
      '</div></div></section>'
      '<section class="szakasz szakasz-kozep" id="sajat"><div class="wrap">'
      '<h2>A te badge-eid</h2>'
      '<p class="szakasz-leiras">Itt jelennek meg a megszerzett KiMitTud badge-ek — a vizsga eredményével és a dátummal. '
      'A tanúsítvány PNG-ként letölthető.</p>'
      '<div class="kartya-racs kartya-3" data-sajat-badge-ek>'
      '<p class="kicsi">Még nincs badge-ed ezen az eszközön. <a href="/badges/alap/">Kezdd az Alapvizsgával →</a></p>'
      '</div></div></section>'
      '<section class="szakasz"><div class="wrap"><h2>Főképp</h2>'
      '<p class="szakasz-leiras">A KiMitTud badge nem helyettesít egyetemi diplomát, és nem állítja, hogy az. '
      'Azt igazolja, hogy elvégezted a tananyagot és sikeres vizsgát tettél az adott szinten — '
      'a vizsga a mi tananyagunkra épül, a tudás pedig a tiéd.</p>'
      '<p><a class="btn btn-ghost" href="/fiok/">Fiók létrehozása a badge-ekhez →</a></p></div></section>'
    )
    return page_fn("badges/index.html", "KiMitTud badges — MI-vizsgák és tanúsítványok",
                   "Három szint, három vizsga, ellenőrizhető KiMitTud badge.", body, akt=["badges"])

def szz_kuszob(sz): return sz["kuszob"]

def fiok_oldal(page_fn, L):
    body = (
      '<section class="hero hero-kicsi"><div class="wrap">'
      '<p class="hero-cimke">Fiók</p>'
      '<h1 class="hero-cim hero-kicsi-cim">A te tanulási fiókod</h1>'
      '<p class="hero-leiras">A fiók tárolja a haladásodat, a vizsgaeredményeidet és a badge-eidet — '
      'így nem vesznek el, ha másik eszközre váltasz.</p></div></section>'
      '<section class="szakasz"><div class="wrap fiok-racs">'
      '<form class="fiok-urlap" data-fiok="regisztracio">'
      '<h2>Regisztráció</h2>'
      '<label class="mezo"><span>Név (a badge-en ez jelenik meg)</span><input name="nev" type="text" required minlength="2" autocomplete="name" placeholder="Kovács Anna"></label>'
      '<label class="mezo"><span>E-mail</span><input name="email" type="email" required autocomplete="email" placeholder="nev@pelda.hu"></label>'
      '<label class="mezo"><span>Jelszó (min. 8 karakter)</span><input name="jelszo" type="password" required minlength="8" autocomplete="new-password"></label>'
      '<label class="mezo"><span>Korosztály</span><select name="kor"><option value="">— válassz —</option>'
      '<option>6-10</option><option>11-14</option><option>15-18</option><option>18+</option></select></label>'
      '<p class="mezo-hiba" role="alert" hidden></p>'
      '<button class="btn btn-primary" type="submit">Fiók létrehozása</button>'
      '<p class="kicsi">A fiók ingyenes. A tanulás fiók nélkül is működik — a fiók a megőrzéshez kell.</p>'
      '</form>'
      '<aside class="fiok-info"><h2>Miért érdemes?</h2>'
      '<ul class="ar-lista"><li>Haladás megőrzése eszközök között</li><li>Vizsgaeredmények és badge-ek egy helyen</li>'
      '<li>Letölthető tanúsítvány a badge-ről</li><li>Kimit+ előfizetés kezelése</li></ul>'
      '<div class="fiok-profil" data-fiok-profil hidden><h2>A fiókod</h2><p data-fiok-nev></p><p data-fiok-badge-ek></p></div>'
      '</aside></div></section>'
    )
    return page_fn("fiok/index.html", "Fiók — regisztráció és bejelentkezés",
                   "Kimit tud? fiók: haladás, vizsgaeredmények, badge-ek.", body, akt=["fiok"])
