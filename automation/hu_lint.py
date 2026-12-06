# -*- coding: utf-8 -*-
"""Magyar szövegminőség-passz a Kimit tud? tartalomhoz.
1) FIXEK: kézzel lektorált csere-tábla (angolszász szerkezetek, elütések).
2) LINTEK: mintaalapú gyanús minták (szórendi kalkük, dupla szóköz, hiányzó névelő…).
Futtatás: python3 automation/hu_lint.py [--fix]"""
import re, sys, pathlib, os, tempfile

ROOT = pathlib.Path(__file__).parent.parent
# A build.py és az i18n.py KI VAN ZÁRVA: a build közben fut a lint, és a
# forrás önátírása nem-atomi írással crash esetén kárt tenne. Csak tartalom.
CELU = ["content_data.py","content_extra.py","content_cikkek.py"]

# — Kézzel lektorált javítások (pontos, egyező csere) —
FIXEK = {
 "Mit tegyél egy chatbe SOHA?": "Mit ne írj be soha egy chatbe?",
 "Egy e-mail, ami tényleg elolvastad:": "Egy levél, amit tényleg elolvasol:",
 "egy kattintás a leiratkozás.": "és a leiratkozás egy kattintás.",
 "Hűségígéret: nincs spam, hetente legfeljebb 5 levél,": "Ígértünk: nincs spam, hetente legfeljebb öt levél,",
 "nem szalaccímek, hanem tananyag": "nem csupán címsorok, hanem tananyag",
 "Így spórolj órákat a hét leggyakoribb irodai feladataiból": "Így nyerj vissza órákat a hét leggyakoribb irodai feladataiból",
 "egyedül is cégméretű sebességgel": "egyedül is olyan tempóban, mint egy egész csapat",
 "Ez nem módosítja az áradat.": "Ez nem módosítja az árakat.",
 "az MI-támogartott döntéseknél": "az MI-támogatott döntéseknél",
 "Az MI-et érdemes követőktől tanulni": "Akitől érdemes tanulni: a MI-térkép vezetői",
 "cégnek méretű": "cégméretű",
 "Hírfutás": "Hírgyűjtés",
 "felületi szövegek": "felületszövegek",
}

# — Csak jelző minták (angolszász kalkükek, tipográfia) —
MINTAK = [
 (r"  +", "dupla szóköz (csak HTML-re futtatva)"),
 (r"\? \?", "dupla kérdőjel"),
 (r" [!?,\.;]", "szóköz írásjel ELŐTT"),
 (r"\bSOHA\b", "csúcsos kiemelés (SOHA) — fogalmazás"),
 (r"\bvan egy\b", "angolszász „there is/has” gyanús"),
 (r"\bmennyibe kerül\b", "helyesen: „mennyibe kerül”→„mennyibe kerül”? ellenőrizd: „mennyibe kerül” helyesen: mennyibe kerül"),
 (r"\btegyél\b", "„tegyél” ellenőrzése — gyakori kalküveszerkezet"),
 (r"\bdelegálható\b", "idegen szó: közérthetőbb lehet („átruházható”)"),
 (r"\bmonitor\b", "idegen szó: „figyelés” javasolt"),
 (r"\bcommit\b", "idegen szó technikai szövegben elfogadható"),
]

def fajlok():
    for nev in CELU:
        p=ROOT/nev
        if p.exists(): yield p

def main():
    fix = "--fix" in sys.argv
    ossz_fix, ossz_jel = 0, 0
    for p in fajlok():
        t = p.read_text(encoding="utf-8")
        eredeti = t
        for a,b in FIXEK.items():
            if a in t:
                t = t.replace(a,b); ossz_fix += 1
        jelek = []
        for i,sor in enumerate(t.splitlines(),1):
            for minta,miert in MINTAK:
                if minta==r"  +" and p.suffix==".py": continue  # kód-behúzás nem hiba
                if re.search(minta,sor) and not sor.lstrip().startswith("#"):
                    jelek.append((p.name,i,miert,sor.strip()[:90]))
        if fix and t!=eredeti: p.write_text(t,encoding="utf-8")
        ossz_jel += len(jelek)
        for j in jelek[:12]: print("JEL:",*j)
    print(f"Összefoglaló: {ossz_fix} kézi javítás alkalmazva (fix móda), {ossz_jel} jelzés.")
    if not fix: print("Tipp: futtasd --fix módban a javítások érvényesítéséhez.")

def futtat_fix():
    """Futtatja a javításokat build-elés előtt (watchguard-hívás)."""
    main_fix()

def _atomir(ut, tartalom):
    """Atomikus fájlírás: temp fájl ugyanabban a mappában, majd os.replace.
    Így félbeszakítás esetén sem marad félig írt forrás."""
    ut = pathlib.Path(ut)
    fd, tmp = tempfile.mkstemp(dir=str(ut.parent), prefix=ut.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(tartalom)
        os.replace(tmp, ut)
    except Exception:
        try: os.unlink(tmp)
        except Exception: pass
        raise

def main_fix():
    fix=True; ossz_fix=0
    for p in fajlok():
        t=p.read_text(encoding="utf-8"); eredeti=t
        for a,b in FIXEK.items():
            if a in t: t=t.replace(a,b); ossz_fix+=1
        if t!=eredeti:
            _atomir(p,t)
    return ossz_fix

if __name__=="__main__":
    main()
