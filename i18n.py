# -*- coding: utf-8 -*-
"""Többnyelvűség: kézzel írt felületszövegek + gépi fordítás gyorsítótárral.
Nyelvek: hu (kanonikus), en, de. A tartalom-fordítás a Google gtx-végpontjával, diszken tárolva."""
import json, re, html, pathlib, urllib.request, urllib.error, time, hashlib

ROOT = pathlib.Path(__file__).parent
CACHE_DIR = ROOT/"content"/"translations"
CACHE_DIR.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) KimitTudBot/1.0"}

# ---------------- Felületi szövegek: HU kulcs -> (EN, DE) ----------------
STR = {
 "Tananyag": ("Curriculum","Lernpfad"),
 "Hírek": ("News","News"),
 "Eszköztár": ("Tool kit","Werkzeuge"),
 "Vezetők": ("Leaders","Vordenker"),
 "Fogalmak": ("Glossary","Glossar"),
 "Kimit+": ("Kimit+","Kimit+"),
 "Olvasnivaló": ("Read later","Später lesen"),
 "Tudáspróba": ("Skill check","Skill-Check"),
 "Hírlevél": ("Newsletter","Newsletter"),
 "Keresés": ("Search","Suche"),
 "Minden, amit az MI tud — és amit neked kell tudnod.":
   ("Everything AI knows — and what you need to know." ,"Alles, was KI weiß — und was du wissen musst."),
 "Napi válogatott hírek magyarul, egy nyolcmodulos MI-mini-MBA, korosztályra szűrt tananyag és eszköztár. Reggeltől estig: tudd, mit tud a gép — és mire vigyázz vele.":
   ("Daily curated news, an eight-module AI mini-MBA, age-filtered lessons and a tool kit. From morning to night: know what the machine can do — and where to double-check it.",
    "Täglich kuratierte News, ein Mini-MBA mit acht Modulen, altersgefilterte Lektionen und ein Werkzeugkasten. Früh bis spät: Wissen, was die KI kann — und wo Sie prüfen sollten."),
 "Elkezdem az MI-mini-MBA-t": ("Start the AI mini-MBA","Mini-MBA starten"),
 "Mai MI-hírek": ("Today's AI news","Heutige KI-News"),
 "Ingyenes · nincs regisztráció · magyar nyelven": ("Free · no sign-up · in Hungarian","Kostenlos · keine Anmeldung · auf Ungarisch"),
 "Korosztály:": ("Age group:","Altersgruppe:"),
 "Összes": ("All","Alle"),
 "Mai MI-kiadás": ("Today's AI edition","Heutige KI-Ausgabe"),
 "szerkesztői kiadás": ("editorial edition","redaktionelle Ausgabe"),
 "automatikus + gépi fordítású": ("automated + machine-translated","automatisch + maschinell übersetzt"),
 "Összes hír és archívum →": ("All news & archive →","Alle News & Archiv →"),
 "Az MI-mini-MBA: nyolc modul, a nulláról a gyakorlatig":
   ("The AI mini-MBA: eight modules, from zero to practice","Das KI-Mini-MBA: acht Module, von null bis Praxis"),
 "Nem szaladcímek, hanem tananyag: minden modul leckékből, gyorstesztből és „próbáld ki” feladatokból áll. Állítsd be a korosztályod, és indulás.":
   ("Not headlines but a course: every module is built of lessons, quick tests and try-it tasks. Set your age group and go.",
    "Keine Schlagzeilen, sondern ein Kurs: jedes Modul besteht aus Lektionen, Schnelltests und Aufgaben. Altersgruppe wählen und los."),
 "Modul megnyitása →": ("Open module →","Modul öffnen →"),
 "Akitől érdemes tanulni: a MI-térkép vezetői": ("Learn from the people worth following","Lernen von denen, die man verfolgen sollte"),
 "Összes vezető és forrás →": ("All leaders & sources →","Alle Vordenker & Quellen →"),
 "Eszköztár: mit, mire, mennyiért?": ("Tool kit: what, for what, at what price?","Werkzeugkasten: was, wofür, zu welchem Preis?"),
 "Teljes eszköztár →": ("Full tool kit →","Ganzer Werkzeugkasten →"),
 "Kapd meg reggelente: a mai MI-kiadás a hírfeledbe":
   ("Get it every morning: today's AI edition in your inbox","Jeden Morgen: die heutige KI-Ausgabe im Postfach"),
 "Egy levél, amit tényleg elolvasol: a nap 6 legfontosabb MI-híre magyarul, kétperces összefoglalóval. Ingyenes, leiratkozhatsz bármikor.":
   ("One email you actually read: the day's 6 key AI stories, two-minute briefs. Free, unsubscribe anytime.",
    "Eine E-Mail, die man wirklich liest: die 6 wichtigsten KI-Stories des Tages. Kostenlos, jederzeit abbestellbar."),
 "Feliratkozom": ("Subscribe","Abonnieren"),
 "Ígértünk: nincs spam, hetente legfeljebb öt levél, és a leiratkozás egy kattintás.":
   ("Promise: no spam, max 5 emails a week, one-click unsubscribe.","Versprechen: kein Spam, max. 5 Mails pro Woche, Abmeldung mit einem Klick."),
 "A nap MI-kérdése": ("Today's AI question","Frage des Tages zur KI"),
 "Minden nap új kérdés — a válasz mögött a magyarázat, forrással.":
   ("A new question every day — with the explanation behind the answer.","Jeden Tag eine neue Frage — mit Erklärung."),
 "Mai MI-pulzusok": ("Today's AI pulses","Heutige KI-Pulse"),
 "perc olvasás": ("min read","Min. Lesezeit"),
 "korosztály": ("age group","Altersgruppe"),
 "Kulcsgondolat": ("Key idea","Kerngedanke"),
 "Próbáld ki ma": ("Try it today","Heute ausprobieren"),
 "Gyorsteszt": ("Quick test","Schnelltest"),
 "Megcsináltam ✓": ("Done ✓","Erledigt ✓"),
 "Ez a lecke a mini-MBA része": ("This lesson is part of the mini-MBA","Diese Lektion ist Teil des Mini-MBA"),
 "Tipp: minden lecke végén van gyorsteszt — az tartja fejedben.":
   ("Tip: every lesson ends with a quick test — that's what sticks.","Tipp: jede Lektion endet mit einem Schnelltest — das bleibt."),
 "Felolvasom": ("Read aloud","Vorlesen"),
 "Megosztom": ("Share","Teilen"),
 "Hasznos volt?": ("Was this useful?","War das hilfreich?"),
 "Igen": ("Yes","Ja"),
 "Nem annyira": ("Not really","Eher nicht"),
 "Olvasnivalóra": ("Save for later","Später lesen"),
 "A te listád": ("Your list","Deine Liste"),
 "Melyik MI-eszköz nekem való?": ("Which AI tool is right for me?","Welches KI-Tool passt zu mir?"),
 "Három kérdés, és a lista a te céljaidra szűkül.":
   ("Three questions, and the list narrows to your goals.","Drei Fragen, und die Liste passt sich an."),
 "Hirdetés · Szponzorált hely": ("Ad · Sponsored slot","Werbung · Gesponserter Platz"),
 "Ide kerülhet a te márkád — napi több ezer magyar MI-tanuló látja.":
   ("Your brand could be here — seen daily by thousands of AI learners.","Hier könnte Ihre Marke stehen — täglich von tausenden KI-Lernenden gesehen."),
 "Médiakínálat": ("Media kit","Mediakit"),
 "Ugrás a tartalomra": ("Skip to content","Zum Inhalt springen"),
 "Menü megnyitása": ("Open menu","Menü öffnen"),
 "Keresés: leckék, fogalmak, hírek…": ("Search: lessons, terms, news…","Suche: Lektionen, Begriffe, News…"),
 "Írj legalább két betűt…": ("Type at least two letters…","Mindestens zwei Buchstaben…"),
 "Nincs találat erre:": ("No results for:","Keine Treffer für:"),
 "A magyar MI-magazin és tanulóplatform: napi hírösszefoglalók, gyakorlatias MI-mini-MBA és korosztályhoz igazított tartalom.":
   ("The Hungarian AI magazine and learning platform: daily briefs, a hands-on AI mini-MBA, age-adaptive content.",
    "Das ungarische KI-Magazin und Lernportal: tägliche Briefs, praxisnahes KI-Mini-MBA, altersangepasste Inhalte."),
 "A magyar MI-tudástár": ("The Hungarian AI knowledge base","Die ungarische KI-Wissensbasis"),
}


# Címsorok tagekkel (a i18n_prefixal >HU< mintáinak kiegészítése)
TAG_CIMEK = {
 "Mindent, amit az <em>MI</em> tud — és amit <em>neked</em> kell tudnod.":
   ("Everything AI knows — and what <em>you</em> need to know.","Alles, was KI weiß — und was <em>du</em> wissen musst."),
 "A nap MI-kérdése": ("Today's AI question","Frage des Tages zur KI"),
 "Az MI-mini-MBA: nyolc modul, a nulláról a gyakorlatig":
   ("The AI mini-MBA: eight modules, from zero to practice","Das KI-Mini-MBA: acht Module, von null bis Praxis"),
 "Akitől érdemes tanulni: a MI-térkép vezetői": ("Learn from the people worth following","Lernen von den Besten"),
 "Eszköztár: mit, mire, mennyiért?": ("Tool kit: what, for what, at what price?","Werkzeugkasten: was, wofür, zu welchem Preis?"),
 "Mai MI-pulzusok": ("Today's AI pulses","Heutige KI-Pulse"),
 "Leckék (": ("Lessons (","Lektionen ("),
 "Modulok": ("Modules","Module"),
 "Melyik MI-eszköz nekem való?": ("Which AI tool is right for me?","Welches KI-Tool passt zu mir?"),
 "Élő frissítés": ("Live update","Live-Update"),
}


STR["MI-magazin és tanulóplatform · magyarul"] = ("AI magazine & learning platform · in Hungarian","KI-Magazin und Lernplattform · auf Ungarisch")
STR["Olvasnivaló "] = ("Read later ","Später lesen ")
STR["Korosztály:"] = ("Age group:","Altersgruppe:")
STR["Mai MI-kiadás"] = ("Today's AI edition","Heutige KI-Ausgabe")
STR["Mai MI-pulzusok"] = ("Today's AI pulses","Heutige KI-Pulse")
STR["A nap MI-kérdése"] = ("Today's AI question","Frage des Tages zur KI")
STR["Hírkiadás · "] = ("News edition · ","News edition · ")
STR["Ugrás a tartalomra"] = ("Skip to content","Zum Inhalt springen")
STR["Keresés"] = ("Search","Suche")
STR["Hírlevél"] = ("Newsletter","Newsletter")
STR["Melyik MI-eszköz nekem való?"] = ("Which AI tool is right for me?","Welches KI-Tool passt zu mir?")
STR["Három kérdés, és a lista a te céljaidra szűkül."] = ("Three questions, and the list narrows to your goals.","Drei Fragen, und die Liste passt sich an.")
STR["1. Mit akarsz elérni?"] = ("1. What do you want to achieve?","1. Was willst du erreichen?")
STR["2. Mennyire vagy tapasztalt?"] = ("2. How experienced are you?","2. Wie erfahren bist du?")
STR["3. Mennyit költenél?"] = ("3. What's your budget?","3. Wie ist dein Budget?")
STR["Fizetek, ha jó"] = ("I'll pay if it's good","Ich zahle, wenn es gut ist")
STR["Először ingyenes"] = ("Free first","Kostenlos zuerst")
STR["Kezdő vagyok"] = ("I'm a beginner","Ich bin Anfänger")
STR["Haladó vagyok"] = ("I'm advanced","Ich bin fortgeschritten")

def chrome(hu, lang):
    if lang=="hu" or hu not in STR: return hu
    return STR[hu][0 if lang=="en" else 1]

# ---------------- Gépi fordítás, diszkelve ----------------

# ---- márkanév-védelem: a "Kimit tud?" / "KiMitTud" soha ne forduljon le ----
_BRAND_TOKEN = "KIMITBRANDX"
_BRAND_MINTak = [
    "Kimit tud?", "Kimit tud", "KiMitTud", "KIMITTUD", "Kimit+", "MI-mini-MBA",
]


try:
    from content_i18n_overrides import OVERRIDES as _OVR
except Exception:
    _OVR = {}


# ---- URL-szegmens honosítás: a magyar útvonalak EN/DE megfelelői ----
SLUG_MAP = {
    "tananyag":         ("curriculum",        "lehrplan"),
    "lecke":            ("lesson",            "lektion"),
    "hirek":            ("news",              "nachrichten"),
    "eszkozok":         ("toolkit",           "werkzeuge"),
    "vezetok":          ("leaders",           "vordenker"),
    "fogalmak":         ("glossary",          "glossar"),
    "teszt":            ("skill-check",       "skill-check"),
    "badges":           ("badges",            "badges"),
    "fiok":             ("account",           "konto"),
    "hirlevel":         ("newsletter",        "newsletter"),
    "mediaajanlat":     ("media-kit",         "mediakit"),
    "adatvedelem":      ("privacy",           "datenschutz"),
    "rolunk":           ("about",             "ueber-uns"),
    "hogyan-dolgozunk": ("how-we-work",       "wie-wir-arbeiten"),
    "olvasnavalo":      ("read-later",        "spaeter-lesen"),
    "premium":          ("premium",           "premium"),
}

def slug_fordit(utvonal, lang):
    """Egy oldal-útvonal honosítása: 'tananyag/index.html' -> 'curriculum/index.html'."""
    if lang == "hu":
        return utvonal
    i = 1 if lang == "en" else 2
    darabok = utvonal.split("/")
    if darabok and darabok[0] in SLUG_MAP:
        darabok[0] = SLUG_MAP[darabok[0]][i-1]
    return "/".join(darabok)

def utvonal_honosit(htmlsz, lang):
    """A generált HTML belső hivatkozásait is honosítja (nem csak az oldal saját útvonalát)."""
    if lang == "hu":
        return htmlsz
    i = 1 if lang == "en" else 2
    def csere(m):
        elotag, ut = m.group(1), m.group(2)
        if ut.startswith(("assets/", "en/", "de/", "mailto:")):
            return m.group(0)
        elso = ut.split("/")[0].split(".")[0]
        if elso in SLUG_MAP:
            ut2 = SLUG_MAP[elso][i-1] + ut[len(elso):]
            return elotag + "/" + ut2      # a perjelet vissza kell tenni!
        return m.group(0)
    return re.sub(r'(href="|src="|action=")/([^/][^"]*)', csere, htmlsz)

def _override(text, lang):
    """Kézzel írt fordítás, ha van — elsőbbséget élvez a gépi fordítással szemben."""
    o = _OVR.get(text)
    if not o:
        return None
    return o[0] if lang == "en" else (o[1] if lang == "de" else None)

def _brand_ved(text):
    """Márkanevek helyettesítése tokennel fordítás előtt."""
    v = text
    for i, b in enumerate(_BRAND_MINTak):
        v = v.replace(b, _BRAND_TOKEN + str(i) + "X")
    return v

def _brand_vissza(text):
    v = text
    for i, b in enumerate(_BRAND_MINTak):
        v = v.replace(_BRAND_TOKEN + str(i) + "X", b)
        v = v.replace(_BRAND_TOKEN + str(i), b)   # ha a fordító levágta az X-et
    return v

def _kulcs(text):
    """STABIL cache-kulcs. A Python hash() folyamat-szinten randomizált,
    ezért sha256-ot használunk — különben a cache sosem talál."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:24]

def _cache_fajl(lang):
    return CACHE_DIR/("gtx-"+lang+".json")

def _tolt(lang):
    f=_cache_fajl(lang)
    if f.exists():
        try: return json.loads(f.read_text(encoding="utf-8"))
        except Exception: return {}
    return {}

def _ment(lang,d):
    try: _cache_fajl(lang).write_text(json.dumps(d,ensure_ascii=False,indent=0),encoding="utf-8")
    except Exception: pass



ARGOS_URL = "http://127.0.0.1:8071/translate"

def _argos(text, lang):
    """Helyi, FOSS fordítómotor (Argos Translate) — nincs kvóta, nincs hálózat.
    Ha a szerver nem fut, azonnal hibát dob, hogy a lánc továbblépjen."""
    darabok = re.split(r"\s*@@KIM@@\s*", text) if "@@KIM@@" in text else [text]
    adat = json.dumps({"q": darabok, "from": "hu", "to": lang}).encode("utf-8")
    req = urllib.request.Request(ARGOS_URL, data=adat,
                                 headers={"Content-Type": "application/json"})
    valasz = urllib.request.urlopen(req, timeout=90).read().decode("utf-8", "replace")
    ob = json.loads(valasz)
    if not ob.get("ok"):
        raise ValueError("argos: " + str(ob.get("hiba"))[:80])
    ford = ob.get("ford") or []
    if len(ford) != len(darabok):
        raise ValueError(f"argos: {len(ford)} válasz / {len(darabok)} bemenet")
    return "\n@@KIM@@\n".join(ford)

def _gtx2(text, lang):
    """Google clients5 endpoint — külön kvóta, kötegelt (több q paraméter)."""
    if "\n@@KIM@@\n" in text:
        darabok = [d for d in re.split(r"\s*@@KIM@@\s*", text)]
    else:
        darabok = [text]
    parok = [("client", "dict-chrome-ex"), ("sl", "hu"), ("tl", lang)]
    for d in darabok:
        parok.append(("q", d))
    url = "https://clients5.google.com/translate_a/t?" + urllib.parse.urlencode(parok)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    nyers = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
    adat = json.loads(nyers)
    if isinstance(adat, str):
        adat = [adat]
    if len(adat) != len(darabok):
        raise ValueError(f"gtx2: {len(adat)} válasz / {len(darabok)} bemenet")
    return "\n@@KIM@@\n".join(str(x) for x in adat)

def _gtx(text, lang):
    u="https://translate.googleapis.com/translate_a/single?client=gtx&sl=hu&tl="+lang+"&dt=t&q="+urllib.parse.quote(text)
    ker=urllib.request.Request(u,headers=UA)
    with urllib.request.urlopen(ker,timeout=15) as r:
        d=json.loads(r.read().decode("utf-8"))
    return "".join(x[0] for x in d[0] if x and x[0])

def _lingva(text, lang):
    u="https://lingva.ml/api/v1/hu/"+lang+"/"+urllib.parse.quote(text)
    ker=urllib.request.Request(u,headers=UA)
    with urllib.request.urlopen(ker,timeout=20) as r:
        d=json.loads(r.read().decode("utf-8"))
    return d.get("translation") or text

def _mymemory(text, lang):
    u="https://api.mymemory.translated.net/get?q="+urllib.parse.quote(text[:480])+"&langpair=hu|"+lang
    ker=urllib.request.Request(u,headers=UA)
    with urllib.request.urlopen(ker,timeout=20) as r:
        d=json.loads(r.read().decode("utf-8"))
    return d.get("responseData",{}).get("translatedText") or text

def _darabok(text, limit=460):
    """Hosszú szöveget mondat-határokon darabolja ≤limit-karakteres részekre."""
    if len(text)<=limit: return [text]
    darab, aktual=[], ""
    for mondat in re.split(r"(?<=[.!?…])\s+", text):
        if len(aktual)+len(mondat)+1<=limit: aktual=(aktual+" "+mondat).strip()
        else:
            if aktual: darab.append(aktual)
            while len(mondat)>limit:
                darab.append(mondat[:limit]); mondat=mondat[limit:]
            aktual=mondat
    if aktual: darab.append(aktual)
    return darab

_HIBA_SOR=0  # megszakító: ennyi egybefüggő szolgáltatói hiba után átugorjuk a fordítást
NINCS_HALADAS=0  # ha a fordítás az eredetit adta vissza, számláljuk; 40 után kikapcsol

def _fordit_lancban(text, lang):
    """Három szolgáltató, 429-re visszaléptetéssel; hosszú szöveg mondat-darabokban.
    Megszakító: ha a szolgáltatók sorban elhalnak, azonnal az eredetivel térünk vissza."""
    global _HIBA_SOR
    if _HIBA_SOR>=8: return text
    if len(text)>460 and "\n@@KIM@@\n" not in text:
        return " ".join(_fordit_lancban(d,lang) for d in _darabok(text))
    kiserletek=[0,4,10,20]
    for provider in (_gtx2,_gtx,_argos,_lingva,_mymemory):
        for keses in kiserletek:
            try:
                ered=provider(text,lang)
                _HIBA_SOR=0          # SIKER esetén nullázunk — különben a megszakító felhalmozódik
                if ered and ered.strip() and ered.strip()!=text.strip():
                    return ered
                return ered or text
            except urllib.error.HTTPError as h:
                if h.code in (429,503) and keses<20:
                    import time; time.sleep(keses); continue
                _HIBA_SOR+=1; break
            except Exception:
                _HIBA_SOR+=1; break
    # NEM nullázunk itt: a számláló a hívások KÖZÖTT halmozódik, hogy a megszakító
    # tényleg működjön. Sikeres fordítás nullázza (feljebb).
    return text

ELVALASZTO = "@@KIMIT@@"


def fordit_cache_csak(szovegek, lang):
    """CSAK a lemezen lévő fordítás-cache-t használja, hálózat nélkül.
    A GYORS build ezt hívja: nem találgat, hanem a commitolt cache-ből dolgozik.
    Ami nincs a cache-ben, az eredeti marad (és a következő teljes futás pótolja)."""
    if lang == "hu":
        return {}
    cache = _tolt(lang)
    talalt = {}
    hiany = 0
    for t in szovegek:
        if not t.strip():
            continue
        k = _kulcs(t)
        if k in cache:
            talalt[k] = cache[k]
        else:
            hiany += 1
    if hiany:
        print(f"  {lang}: {hiany} kifejezés nincs a cache-ben (marad eredeti)")
    return talalt

def fordit_tomeg(szovegek, lang, keret_masodperc=1500):
    """Több szöveg kevés kéréssel: 10-es kötegek, egy gtx-hívás kötegenként. Vissza: {hash: forditas}.
    Időkeret: ha a szolgáltatók nem elérhetők, a maradék eredeti marad — az építés mindig befejeződik."""
    if lang=="hu": return {}
    global _HIBA_SOR, NINCS_HALADAS
    _HIBA_SOR = 0            # tiszta lappal indul minden kötegelt futás
    NINCS_HALADAS = 0
    cache=_tolt(lang)
    import time as _time
    hatar=_time.time()+keret_masodperc
    cache=_tolt(lang)
    hianyos=[]
    for t in szovegek:
        t=t.strip()
        if not t: continue
        k=_kulcs(t)
        if k not in cache: hianyos.append((k,t))
    # kötegelés: max 8 szöveg/kérés, '\n@@KIM@@\n elválasztóval
    ELV="\n@@KIM@@\n"
    ELV = "\n@@KIM@@\n"
    koteglista = []
    aktual = []; hossz = 0
    for kt in hianyos:
        h = len(kt[1]) + len(ELV)
        if aktual and (len(aktual) >= 8 or hossz + h > 1200):
            koteglista.append(aktual); aktual = []; hossz = 0
        aktual.append(kt); hossz += h
    if aktual: koteglista.append(aktual)

    for koteg in koteglista:
        if _time.time()>hatar:
            print("  időkeret lejárt — a maradék kötegek a következő futásra maradnak")
            break
        bef="\n@@KIM@@\n".join(_brand_ved(t) for _,t in koteg)
        try:
            ered=_fordit_lancban(bef,lang)
            darab=[_brand_vissza(x.strip()) for x in re.split(r"\s*@@KIM@@\s*", ered)]
            if len(darab)!=len(koteg):
                darab=[t for _,t in koteg]  # szét nem esett: eredeti marad
            for (k,t),ford in zip(koteg,darab):
                if ford and ford.strip() and ford.strip() != t.strip():
                    cache[k]=ford          # csak a VALÓDI fordítást mentjük
                # ha egyezik az eredetivel: nem mentjük, hogy a következő futás újrapróbálja
        except Exception:
            pass   # NE mentsük az eredetit — hagyjuk hiányzónak, hogy a következő futás újrapróbálja
        _ment(lang,cache)  # inkrementális mentés kötegenként — félbeszakításbiztos
    return cache

def fordit(text, lang):
    global NINCS_HALADAS
    """HU szöveg -> cél nyelv; diszk-cache. Hiba esetén visszatér az eredetivel."""
    text=text.strip()
    if not text or lang=="hu": return text
    ov=_override(text, lang)
    if ov: return ov
    if NINCS_HALADAS>=40: return text
    cache=_tolt(lang)
    kulcs=_kulcs(text)
    if kulcs in cache: return cache[kulcs]
    try:
        ered=_brand_vissza(_fordit_lancban(_brand_ved(text),lang))
        if ered and ered.strip() and ered.strip()!=text.strip():
            # CSAK a valódi fordítást mentjük. Ha az eredeti jött vissza,
            # nem cache-elünk — különben örökre magyar maradna (nem lenne újrapróbálva).
            cache[kulcs]=ered
            NINCS_HALADAS=0
            _ment(lang,cache)
            return ered
        NINCS_HALADAS+=1
        if NINCS_HALADAS>=40:
            print("MEGSZAKITO: a fordítók nem elérhetők — a maradék szövegek eredetiek maradnak.",file=__import__('sys').stderr)
        return text
    except Exception:
        NINCS_HALADAS+=1
        return text
