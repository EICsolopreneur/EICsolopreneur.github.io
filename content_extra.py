# -*- coding: utf-8 -*-
"""Bővítő tartalom: tudáspróba, napi kvízbank, módszertan."""

# ---- MI-tudáspróba: 10 kérdés, mindegyik egy modulhoz mér
# v: helyes index; mod: modul-id
DIAGNOSTIC = {
 "cim": "MI-tudáspróba — hol állsz most?",
 "leiras": "Tíz kérdés, öt perc. A végén megmondjuk, melyik modullal érdemes kezdened — és miben vagy már erős.",
 "kerdesek": [
  {"k":"Mit jelent, hogy egy LLM „szókövetkezőket jósol”?","o":["Hibát keres a szövegben","A tanult minták alapján folytatja a szöveget","Szótárban keresgézik"],"v":1,"mod":"m1"},
  {"k":"Mit ne írj be soha egy chatbe?","o":["Hosszú szöveget","Céges titkot vagy személyes azonosítót","Kérdést a főzésről"],"v":1,"mod":"m6"},
  {"k":"Mi a hallucináció ellenszere?","o":["Rövidebb kérés","Tények ellenőrzése + forrás olvasása","Új modell vásárlása"],"v":1,"mod":"m1"},
  {"k":"A jó prompt négy eleme:","o":["Szerep, feladat, kontextus, formátum","Hangulat, hossz, nyelv, téma","Csak a téma számít"],"v":0,"mod":"m1"},
  {"k":"Melyik eszköz a SAJÁT jegyzeteidből dolgozik?","o":["Képgenerátor","NotebookLM-típusú dokumentum-asszisztens","Zene-generátor"],"v":1,"mod":"m2"},
  {"k":"A heti irodai írásnál az MI legjobb szerepe:","o":["Első szerző, aki mindenről ír","Második szerkesztő: élesít, rövidít","Helyetted dönt"],"v":1,"mod":"m3"},
  {"k":"Melyik feladatot automatizáld előbb?","o":["A heti ismétlődő 15 percest","A évente egy órásat","A legszebbet"],"v":0,"mod":"m4"},
  {"k":"A generált képen mi szokott hibázni?","o":["A színjátszó","A felirat szövege","A háttér"],"v":1,"mod":"m5"},
  {"k":"Mi a deepfake elleni védekezés magja?","o":["Jobb szem","Második csatorna + ellenőrző kérdés","Csak videókat nézni"],"v":1,"mod":"m7"},
  {"k":"Mi az MI-ügynök lényege a chatbothoz képest?","o":["Hosszabb válasz","Lépéseket tesz: keres, olvas, eszközt használ","Csak gyorsabb"],"v":1,"mod":"m8"},
 ]}

# ---- Napi kvíz (dátum szerint forgatva)
QUIZ_BANK = [
 {"k":"Honnan származik a transformer-architektúra?","o":["A 2017-es „Attention Is All You Need” cikkből","Az 1958-as Perceptronból","Egy 2019-es YouTube-videóból"],"v":0,"magyar":"A transformer a 2017-es Google-kutatásból jön; ma a legtöbb LLM ezen alapul."},
 {"k":"Mi a „token” egy nyelvi modellben?","o":["Egy jelszó","A feldolgozott szöveg egysége (kb. szó vagy szócske)","Egy GPU típusa"],"v":1,"magyar":"A token a modell szöveg-egysége; a kontextusablak mérete tokenben mért."},
 {"k":"Mit csinál a RAG?","o":["Visszakeres a SAJÁT dokumentumaidból, és abból válaszol","Csak fordít","Zajt ad a képhez"],"v":0,"magyar":"A RAG a saját anyagból hivatkozik — kevesebb hallucináció."},
 {"k":"Melyik állítás igaz az EU AI Actre?","o":["2024 augusztusa óta hatályos, lépcsősen érvényesül","Csak a nagy cégeket köti","Tiltja az MI-t"],"v":0,"magyar":"Az AI Act 2024 augusztusa óta hatályos; a kötelezettségek ütemezve lépnek életbe."},
 {"k":"Mi a „nyílt súlyú modell” előnye?","o":["Mindig okosabb","A saját szerveren is futtatható — az adat nálad marad","Nem kell áram"],"v":1,"magyar":"A súlyok letölthetők; cserébe hardver és karbantartás kell."},
 {"k":"Hogy ismered fel a mélyhamisítást?","o":["A szememmel","Folyamattal: második csatorna, ellenőrző kérdés","Csak app-pal"],"v":1,"magyar":"A folyamat véd: vissza-hívás, ellenőrző kérdés, sürgősség-gyanú."},
 {"k":"Mennyi a napi naprakészség receptje?","o":["Minden hír, egész nap","15 perc válogatott + heti és havi gyakorlás","Csak konferencia"],"v":1,"magyar":"Rendszer > mennyiség: a válogatott összefoglaló és a kis gyakorlás győz."},
 {"k":"Mit nézel meg egy MI-eszköznél üzleti használat előtt?","o":["A logó színét","A felhasználási feltételeket és az adatkezelést","A felhasználók számát"],"v":1,"magyar":"A kereskedelmi használat feltételei eszközenként eltérnek."},
 {"k":"Mi az „embedding”?","o":["Egy fájlformátum","Szöveg/kép vektoros ábrázolása — hasonlóság-kereséshez","Egy gyártónév"],"v":1,"magyar":"A beágyazások teszik lehetővé a „hasonló tartalom” keresést."},
 {"k":"Miért van a fogalomtár a leckékben kiemelve?","o":["Hogy ne kelljen keresni — egy kattintás a magyarázat","Hogy hosszabb legyen","Hogy szép legyen"],"v":0,"magyar":"Minden kifejezés egy kattintással magyarázható — így nem szakad meg a tanulás."},
 {"k":"Mi a multimodális modell hétköznapi haszna?","o":["Csak szép képek","Fotót mutatsz, és kérdezel — nem kell leírni","Csak játékhoz jó"],"v":1,"magyar":"Kép+hang+szöveg együtt: a „előbb leírom” lépés elhagyható."},
 {"k":"Mi az első lépés az automatizálásnál?","o":["Megvenni a legdrágább szoftvert","Egy heti ismétlődő feladat kiválasztása","Mindent egyszerre"],"v":1,"magyar":"Egy folyamat, tesztelve, dokumentálva — ez skálázható."},
 {"k":"Mi az „edge AI”?","o":["Az eszközön futó MI — az adat nálad marad","Csak széles képernyőn fut","Egy modell neve"],"v":0,"magyar":"Telefonon/gepen futó modell: gyors és adattakarékos."},
 {"k":"Mit ér a „magabiztos hangnem” a modell válaszában?","o":["Mindenképp bizonyíték","Semmit — az ellenőrzés a te dolgod","Azt, hogy igaz"],"v":1,"magyar":"A hangnem nem bizonyíték; a tények ellenőrzése kötelező."},
 {"k":"Mi a legjobb mód, ha egy témában mélyen akarsz elmenni?","o":["Tíz cím átfutása","Egy mélyanyag + gyakorlás (Kimit+ heti)","Csak videók"],"v":1,"magyar":"A mélységhez válogatott anyag és gyakorlás kell — a címek felszínsek."}
]

# ---- Hogyan dolgozunk (transzparencia)
MOTHOD = {
 "cim": "Hogyan dolgozunk — a Kimit tud? módszertana",
 "leiras": "Amit minden hírkiadás és lecke mögött vállalunk: szerkesztési elvek, forráskezelés, MI-átláthatóság.",
 "szakaszok": [
  ("Válogatás: ember dönt, gép gyűjt",
   "A napi kiadást automatikus gyűjtés készíti elő (nemzetközi AI-források, gépi fordítással), de a végső válogatás, a magyar összefoglalók és a besorolás emberi szerkesztői munka. Az automatikus tételek mindenhol jelölve vannak — ez nem hátrány, hanem átláthatóság."),
  ("Forráskezelés: minden tételhez forrás",
   "Minden hírnek megadjuk a forrást (ki, hol), és a címre kattintva az eredeti anyag jön. Ha egy állítás csak a forrásnál ellenőrizhető, azt írjuk, nem magyarázzuk túl."),
  ("A tananyag: nem szalacsík, hanem folyamat",
   "A leckék tananyagnak íródtak: rövid, gyakorlatias, gyorsteszttel. A modulok egymásra épülnek, de önállóan is olvashatók. Minden leckénél megadjuk a korosztályi javaslatot — a szülői becsülés helyett ez a kiinduló."),
  ("MI-átláthatóság",
   "Ott jelöljük, ahol MI volt a folyamatban: gépi fordítás, generált kép, automatikus összefoglaló. A szerkesztői tartalmaknál ez mindig látható — mert a bizalom a mi fő mérőnk."),
  ("Üzleti modell: tiszta szekciók",
   "A hirdetés mindig címkézett, a partnerlinkek jelölve. Nem keverjük a szerkesztőségi tartalmat a reklámmal — lásd a médiakínálatot és az adatvédelmi tájékoztatót."),
 ]}
