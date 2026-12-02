# -*- coding: utf-8 -*-
"""Teljes cikktörzsek a szerkesztői (seed) hírkiadásokhoz.
Minden cikk 4-6 bekezdés, saját fogalmazás, forrásmegjelöléssel a build rakja alá."""

CIKK_TORZSEK = {
"Ügynökök a munkafolyamatban: mi az, ami már ma rábízható?": [
 "Az MI-ügynök már nem csak válaszol: lépéseket tesz. Keres az interneten, megnyit dokumentumokat, eszközöket használ, fájlokat rendez, és több lépésből álló feladatot futtat végig. Ez a legfontosabb különbség a chatbotokhoz képest, és ez az, amiért 2026-ban a vállalati MI-projektek középpontjába került.",
 "A gyakorlati kérdés nem az, hogy „tud-e az ügynök”, hanem hogy mi az a határ, ameddig egyedül dolgozhat. A használható induló szabály egyszerű: olvasási és tervezési lépéseket rá lehet bízni, írási, küldési és törlési lépéseket nem. Egy kutatási feladatnál az ügynök összegyűjtheti a forrásokat és megírhatja a vázlatot — de a végső e-mailt emberi jóváhagyás után küldi el.",
 "A második szabály a naplózás. Ha az ügynök lépéseket tesz, akkor tudni kell, mit tett: melyik fájlhoz nyúlt, melyik oldalt nyitotta meg, hol hibázott. A napló nem csak hibakereséshez kell — ez az, ami miatt egy vezető egyáltalán engedélyezi az ügynök használatát.",
 "A harmadik szabály a hibatűrés. Az ügynök hibája nem egyetlen rossz válasz, hanem egy rossz lépés, ami a folyamat végén is megjelenik: ha a második lépésben rossz adatot olvasott be, a hatodik lépésben kész eredmény is hibás lesz. Ezért érdemes a folyamatot kis lépésekre bontani, és a lépések között ellenőrzési pontokat tartani.",
 "Hol tart ez ma? A kutatás, az összefoglalás, a jegyzetelés és a dokumentum-előkészítés az a terep, ahol az ügynök már most is megbízhatóan használható. A pénzügyi tranzakció, a törlés és a külső rendszerbe való beírás az, ahol még mindig emberi jóváhagyás kell. A kettő közötti határ pedig félévente mozdul — érdemes negyedévente felülvizsgálni.",
 "A Kimit tud? tananyagában a MI-ügynökök a nyolcadik modulban kapnak helyet, de a gyakorlati alapok már a harmadik modulban (munkahelyi MI) előkerülnek. Ha most kezded, ne az ügynökkel kezdd: előbb azt tanuld meg, hogyan kérdezz jól, és hogyan ellenőrizd a választ.",
],
"Nyílt és zárt modellek: a teljesítmény-eltérés csökken": [
 "A nyílt súlyú modell olyan modell, amelynek a paraméterei letölthetők: a saját gépeden vagy a saját szervereden is futtatható. A zárt modell felhőben fut, a szolgáltató infrastruktúráján. Sokáig a zárt modellek voltak egyértelműen jobbak, 2026-ra viszont ez a különbség feladatonként változik.",
 "A döntés ezért nem az, hogy „melyik a jobb modell”, hanem hogy melyik futtatási mód illik a feladathoz. Három kérdés dönt: mennyire érzékeny az anyag, mekkora a terhelés, és ki tartja karban a rendszert.",
 "Érzékeny anyagnál — ügyféladat, szerződés, egészségügyi információ — a nyílt modell előnye, hogy az adat nem hagyja el a saját infrastruktúrát. Cserébe hardver kell, és a modell frissítését neked kell megoldanod. A felhő ezzel szemben kényelmes és friss, de az adat átmegy a szolgáltató rendszerén.",
 "A költségeknél érdemes az összképet nézni: a felhő modell API-ára alacsony lehet, de a nagy volumenű, ismétlődő feladatoknál a saját GPU-s futtatás néhány hónap alatt megtérülhet. A nyílt modell viszont mérnöki időt kér — ez a legtöbbször kimarad a számításból.",
 "A gyakorlati javaslat: kezdd felhőben, mert ott nincs belépési költség. Amint egy feladat stabilan ismétlődik és az adat érzékennyé válik, mérd fel a saját futtatás lehetőségét. A modellválasztás így nem hit kérdése, hanem folyamaté.",
],
"EU AI Act: mire figyeljen egy magyar cég most?": [
 "Az EU AI Act 2024 augusztusában lépett hatályba, de a kötelezettségek lépcsősen válnak érvényessé. 2025 augusztusa óta az általános célú MI-modellek (GPAI) szolgáltatóira vonatkozó szabályok élnek; a magas kockázatú rendszerekre vonatkozó kötelezettségek később lépnek életbe.",
 "A magyar vállalkozások nagy része nem modellfejlesztő, hanem MI-t használó cég. Ez fontos különbség: a GPAI-szolgáltatói kötelezettségek a modellek fejlesztőit terhelik, nem azt a céget, amelyik egy kész MI-eszközt bevezet a saját folyamataiba.",
 "A használó céget viszont két dolog terheli. Egyrészt az átláthatóság: tudni kell, milyen MI-rendszert hol használ a cég, milyen célra, és ki felel érte. Másrészt a magas kockázatú felhasználás: ha az MI döntést befolyásol emberekről (toborzás, hitelbírálat, egészségügy), akkor szigorúbb követelmények jönnek.",
 "A legkézenfekvőbb első lépés nem a jogi elemzés, hanem egy egyszerű MI-eszköz-leltár: milyen eszközöket használunk, milyen adatot adunk be nekik, ki a felelős, és hol van emberi felülvizsgálat. Ez a dokumentum önmagában is hasznos, és ez az alapja a későbbi megfelelésnek.",
 "A határidőkkel érdemes tisztában lenni: a GPAI-kötelezettségek 2025 augusztusa óta élnek, a piacon lévő modellek szolgáltatóinak 2027 augusztusáig kell megfelelniük. A teljes kép országonként és ágazatonként változhat — jogi tanácsadás nélkül ne hozz végleges döntést.",
],
"Multimodalitás a hétköznapokban: fotó → táblázat": [
 "A multimodális modell egyszerre ért szöveget, képet és hangot. Ez a hétköznapi használatban egyetlen nagy változást hoz: megszűnik az „előbb leírom” lépés. Nem kell begépelni, amit látsz — lefotózod, és kérdezel.",
 "A leggyakoribb felhasználás a dokumentum-feldolgozás: számla, blokk, kézzel írt jegyzet, étlap, szerelési útmutató. A modell kiolvassa a képet, és táblázatot vagy összefoglalót készít belőle. Ahol eddig tíz percet töltöttél a gépeléssel, ott most egy perc alatt megvan a szerkezet.",
 "A második felhasználás a hibafelismerés: lefotózod a gépet, a kábelkötést, a nyomtatási hibát, és megkérdezed, mi lehet a baj. Ez nem helyettesíti a szakembert, de segít megfogalmazni a kérdést, és segít eldönteni, hogy egyáltalán hívni kell-e valakit.",
 "A harmadik felhasználás a nyelvtanulás: felolvasol egy szöveget, és a modell leírja, lefordítja, kijavítja. A hangalapú gyakorlás azért fontos, mert a beszéd más készség, mint az olvasás — és eddig ez volt a legnehezebben gyakorolható rész.",
 "A szabály ugyanaz, mint a szövegnél: a kép is adat. Érzékeny képet (személyi igazolvány, szerződés, egészségügyi lelet) csak engedélyezett eszközbe adj be. És a kiolvasott számot, összeget, dátumot mindig kézzel ellenőrizd — a modell a képen is „kitalálhat”.",
],
"Model-árak: ami drága volt, ma beépül a napi eszközökbe": [
 "A nagy nyelvi modellek használati ára 2023 és 2026 között nagyságrendekkel csökkent. Ez nem piaci pletyka, hanem a termékekben látszik: a levelezőben, a táblázatkezelőben, a jegyzetelőben és a fájlkeresőben ma természetes módon jelen van az MI, mert a mögötte futó modell-hívás már nem drága.",
 "A gyakorlati következmény az, hogy az MI egyre inkább „beépül” a meglévő eszközökbe, és egyre kevésbé külön „MI-eszköz”. Ez a felhasználónak jó: kevesebb fiók, kevesebb másolás-illesztés. A cégnek viszont új kérdés: melyik szolgáltatónál landol az adat, és ki látja?",
 "A második következmény az árverseny. Ahol korábban egy modell volt elérhető, ma több hasonló képességű versenyez. Ez a felhasználónak árcsökkenést és gyorsabb fejlődést hoz, de megnehezíti a hosszú távú tervezést: ami ma a legjobb ár-érték arány, az fél év múlva lehet, hogy nem az.",
 "A harmadik következmény a felhasználói szokások átrendeződése. Ha az MI ingyen van a meglévő eszközben, akkor kevesebben fognak külön fizetni egy MI-előfizetésért — kivéve, ha a külön eszköz valami olyat tud, amit a beépített nem: hosszabb dokumentum, saját anyag, csapatmunka, vagy éppen a helyi futtatás.",
 "Ez a Kimit tud? szempontjából is fontos: nem az a kérdés, hány MI-eszközt tudsz felsorolni, hanem hogy melyik feladatra melyik a legjobb. A tananyag harmadik és negyedik modulja pontosan ezt a döntést tanítja meg.",
],
"Tanulás MI-vel: a saját anyagodból kérdezz, ne csak olvass": [
 "A tanulásnál az MI akkor a legerősebb, amikor a saját anyagaidból dolgozik. Ha a tankönyvedet, jegyzeteidet, cikkeidet adod be neki, akkor nem általános válaszokat kapsz, hanem a saját anyagodra vonatkozó kérdéseket, tesztet és magyarázatot.",
 "A gyakorlati forma egyszerű: tölted fel a fejezetet, majd kérd, hogy készítsen tíz gyakorló kérdést megoldással. A második körben kérd, hogy magyarázza el a fogalmat két szinten — egy 12 évesnek és egy egyetemistának. A harmadik körben kérd, hogy a fejezetek közötti kapcsolatokat rajzolja fel.",
 "A határ ott van, ahol a saját agyadnak kellene dolgoznia. Ha a modell olvassa el helyetted az anyagot, akkor te csak hatékonyabban felejtesz. A szabály: a modell kérdezzen és teszteljen, de az anyagot neked kell elolvasnod legalább egyszer.",
 "A leggyakoribb hiba a passzív használat: összefoglaltatok egy hosszú szöveget, elolvassátok, és azt hiszitek, megtanultátok. A tesztnél derül ki, hogy nem. Ezért érdemes a napi tíz percet gyakorló kérdésre fordítani, nem újabb összefoglaló olvasására.",
 "A Kimit tud? tananyaga ezt a munkaformát követi: minden lecke végén gyorsteszt van, és a leckék között van egy „Próbáld ki ma” rész, ami tényleges gyakorlást kér. A cél nem az, hogy minél többet elolvass, hanem hogy minél többet tudj felidézni.",
],
"Hallucináció: három szokás, ami csökkenti a kockázatot": [
 "Hallucinációnak hívjuk, amikor a modell nem létező tényt, forrást vagy számot ad meg — mégis tökéletesen hihetően hangzik. Ez nem rosszindulat és nem hiba a szó hétköznapi értelmében, hanem a jósló működés velejárója: néha a legvalószínűbb folytatás pont a tény mellett telibe.",
 "Az első szokás: tényeknél kérj forrást, és ellenőrizd magát a forrást is. A modell gyakran olyan forrást nevez meg, amely létezik, de nem azt mondja, amit a modell állít róla. Ezért a forrás megnyitása legalább olyan fontos, mint a forrás kérése.",
 "A második szokás: kritikus döntésnél kérj második véleményt. Ugyanaz a kérdés egy másik modellnek — vagy ugyanaz a modell új beszélgetésben — másképp válaszol. Ha a két válasz ellentmond, akkor legalább tudod, hogy ott ellenőrizni kell.",
 "A harmadik szokás: számok, dátumok, jogcímek mindig kézi ellenőrzés. A modell a szövegmintákból „számol”, és nagy számoknál, dátumoknál, határidőknél rendszeresen téved. Egy jogszabályi határidőt soha ne a modell válaszából vegyél át.",
 "A magabiztos hangnem nem bizonyíték. A modell ugyanolyan magabiztosan mond igazat és hamisat — a különbség csak az ellenőrzésben derül ki. A jó munkafolyamat ezért két rétegből áll: a modell fogalmaz, az ember ellenőriz.",
],
"Mélyhamisítás: felismerés és védekezés": [
 "A mélyhamisítás (deepfake) valódi személyről készült, mesterségesen előállított hang vagy kép. 2026-ra ez nem stúdiótechnológia: telefonról elérhető minőségben készül, és a leggyakoribb felhasználás nem a szórakoztatás, hanem a csalás.",
 "A felismerés nem a szemre megy, hanem a kontextusra. Három kérdés segít: váratlan-e a kérés? Ellenőrizhető-e más csatornán? Van-e sürgősségi nyomás? Ha mindhárom igaz, akkor valószínűleg nem az van a vonal másik végén, akinek mondja magát.",
 "A legjobb védekezés a folyamat. Pénz, adat vagy jelszó kérésénél hívd vissza a személyt a szokásos csatornán — ne a bejövő híváson vagy üzeneten keresztül. Ez a szabály akkor is működik, ha a hang tökéletes.",
 "A családon belül érdemes egy előre megbeszélt ellenőrző kérdés: valami, amit csak ti tudtok. Ez nem technológia, hanem megállapodás — és pont ezért működik akkor is, amikor a technológia éppen téved.",
 "Cégeknél a folyamat ugyanez, csak dokumentálni kell: milyen csatornán lehet pénzügyi utasítást adni, ki hagyhatja jóvá, és hogyan lehet visszahívni. A mélyhamisítás nem új típusú támadás — a régi csalás új köntöse, ezért a régi védekezés is működik.",
],
"Gyorsul a GPU-piac: a hardver alakítja az MI ütemét": [
 "A GPU a MI aranyszáma: a nagy modellek tanítása és futtatása grafikus processzorokon történik. Ezért a hardver-kínálat és az árak közvetlenül befolyásolják, milyen gyorsan fejlődnek a modellek, és mennyibe kerül a használatuk.",
 "A felhasználó ezt közvetve érzi. Amikor egy modell ára csökken vagy egy új képesség megjelenik, akkor a háttérben gyakran egy hardver-generáció váltás áll. Amikor pedig egy eszköz lassú vagy drága lesz, akkor is gyakran a számítási kapacitás a szűk keresztmetszet.",
 "A piac szerkezete 2026-ban még mindig koncentrált: néhány gyártó adja a képzési kapacitás nagy részét. Ez azt jelenti, hogy a kínálati döntések (mennyit gyártanak, kinek adják el) hatással vannak arra, ki tud modellt tanítani.",
 "A válasz erre részben a hatékonyság: a modellek egyre jobban használják ki a hardvert, és egyre kisebb modellek is elég jók sok feladatra. A másik rész a diverzifikáció: a felhős GPU mellett a saját hardver és az alternatív chipek is szerepet kapnak.",
 "A tanulónak ebből az a gyakorlati haszna, hogy a „melyik a legjobb modell” kérdés helyett érdemes a „melyik futtatási mód illik a feladatomhoz” kérdést feltenni. A hardver nem a felhasználó dolga — de a költség és a sebesség igen.",
],
"Nyelvtanulás MI-vel: a gyakorlás nem delegálható": [
 "Az MI páratlan nyelvtanuló-társ: magyaráz, lefordít, ellenőrzi a nyelvtant, és gyakoroltathat is veled. A határ ott van, ahol a saját agyadnak kellene dolgoznia: a kimondás és a kitartás nem delegálható.",
 "A jó recept három részből áll. Első a magyarázat: kérj szabályt három példával, a saját hibáidból. Második a javítás: írj öt mondatot, és kérd meg, hogy javítsa ki, indoklással. Harmadik a gyakorlás: beszélj vele egyszerű nyelven, és kérd, hogy lassítson, ha nem érted.",
 "A leggyakoribb hiba az, hogy a tanuló az MI-t szótárként használja. Az szótár is hasznos, de a nyelvet beszélni kell tanulni. A modell akkor segít igazán, ha hajlandó vagy hibázni előtte — és utána elolvasni a javítást.",
 "A második hiba: a fordítást kész tényként kezelni. Az MI fordítása sokszor jó, de jogi vagy orvosi szövegnél nem elég pontos. Ilyenkor a Fordítás után is marad munka — és ezt tudni kell, mielőtt aláírsz valamit.",
 "A Kimit tud? nyelvtanulás-leckéje a második modulban van. A gyakorlat egyszerű: fordíts le egy rövid szöveget, majd kérd vissza magyarra, és nézd meg, hol csúszik el a jelentés. Ez a legjobb nyelvtanulási gyakorlat, amit MI-vel lehet csinálni.",
],
"Adatvédelem: az utcára tennéd-e, amit a chatbe írsz?": [
 "A chatbe beírt szöveg elhagyja a gépedet: a szolgáltatóhoz kerül, és a beállításoktól függően tárolódhat, felhasználható modellek javítására is. A kérdés nem az, hogy „biztonságos-e az MI”, hanem hogy „mit adok ki ebből az anyagból”.",
 "Az egyszerű döntési teszt: ha az anyagot kinyomtatnád és az utcára tennéd, mit szólnál hozzá? Ha bármi bajod lenne vele, akkor ne írd be a chatbe sem. Ez a teszt nem jogi, de meglepően jól működik.",
 "A legfontosabb adatkategóriák: név, e-mail, telefon, személyi szám, béradat, szerződéses adat, ügyféladat. Ezeket vagy nem adod be, vagy lecsupaszítva adod be — nevek és számok nélkül. A modell a szerkezetet így is látja.",
 "Cégnél egy plusz réteg van: az engedélyezett eszközök listája. Ha a munkaadó engedélyezett egy MI-eszközt, akkor a céges adat azon keresztül mehet — de csak azon, és csak a meghatározott célra. Ez a lista 2026-ban alapelvárás, nem extra.",
 "A harmadik réteg a törlés. A „törlés” nem mindig törlés: a naplók és a mentések élettartama gyártónként más. Ha valóban törölni akarsz, akkor a fiók szintjén kell törölni — nem csak a beszélgetést.",
],
"Karrier és MI: a rutin gépiesül, a döntés értéke nő": [
 "A munkaerőpiacon az MI nem „elveszi a munkát”, hanem átrendezi: a rutin-szöveg és rutin-adat munka automatizálódik, a folyamat-irányítás, a szakmai döntés és az emberi kapcsolás értéke nő. Ez nem vigasz, hanem tervezési alap.",
 "A felkészülés első lépése egy egyszerű lista: a heti feladataidat oszd két csoportba — rutin és döntés. A rutinra lehet MI-folyamatot építeni; a döntésre szakmai mélység és tapasztalat kell. Aki ezt a két csoportot összekeveri, az vagy túl sokat automatizál, vagy túl keveset.",
 "A második lépés a folyamat-gondolkodás. Nem az a kérdés, hogy „tudom-e használni az eszközt”, hanem hogy „meg tudom-e tervezni a folyamatot, amiben az eszköz dolgozik”. Ez a képesség lassabban avul, mint bármelyik konkrét eszköz.",
 "A harmadik lépés a szakmai mélység. Az MI használata szakmai tudás nélkül felületes eredményt ad: a modell fogalmaz, de nem felel a szakmai döntésért. A szakma a te értéked — az MI csak gyorsítja.",
 "A Kimit tud? tananyaga ezt a munkaformát tanítja: minden leckénél megkérdezi, mi a rutin és mi a döntés. Ha ezt a kérdést rendszeresen felteszed magadnak, akkor a karrier-tervezés is könnyebb lesz.",
],
"Kutatók a világszinten: magyar vonatkozású élmezőny": [
 "A magyar MI-közösség nem csak fogyasztó: kutatói is vannak a világtérképnek. Szepesvári Csaba az erősítéses tanulás egyik vezető szakértője — ez az a terület, ahol a gép próbálgatással tanul, és amelyik a játékprogramoktól a robotikáig sok helyen megjelenik.",
 "Az erősítéses tanulás azért fontos, mert más, mint a nyelvi modellek: itt nem szöveget jósol a rendszer, hanem döntéseket hoz, és a döntésekért jutalmat kap. Ez a megközelítés áll a legtöbb játékmester és az önvezető rendszerek egy része mögött.",
 "A magyar kutatói jelenlét haszna gyakorlati: aki magyarul tanul MI-t, annak vannak magyar nyelvű előadások, kurzusok és kutatói előadások, amelyekre támaszkodhat. Ez nemzeti büszkeség kérdése, hanem tanulási lehetőség.",
 "A második haszon a minta. Ha egy magyar kutató a világ élmezőnyében dolgozik, akkor az pályaorientációs minta a fiataloknak: nem kell feltétlenül külföldre menni ahhoz, hogy valaki komoly MI-kutatást végezzen.",
 "A Kimit tud? vezetők oldalán tizenhárom alak szerepel, köztük Szepesvári Csaba. A cél nem az, hogy mindenkit kövess, hanem hogy lásd: a terület széles, és többféle szerep létezik benne — kutató, mérnök, oktató, etikus, üzletember.",
],
"MI-fogalmak ABC: mit jelent a token, RAG, embedding?": [
 "A MI-vel kapcsolatos legtöbb félreértés nem a technológiából jön, hanem a szavakból. A token, a RAG és az embedding olyan kifejezések, amelyeket mindenki használ, de kevesen magyaráznak el. Pedig ezek nélkül nehéz megérteni, mit tud és mit nem tud egy modell.",
 "A token a modell szöveg-egysége: nagyjából egy szó vagy szócske. A modell nem betűket lát, hanem tokeneket — ezért van az, hogy a hosszú szavak és a ritka nyelvek több tokent fogyasztanak. A kontextusablak mérete is tokenben van megadva.",
 "A RAG (visszakeresésen alapuló válaszadás) azt jelenti, hogy a modell a saját dokumentumaidból keres, és abból válaszol — nem fejből találgat. Ez a hallucináció egyik fő ellenszere: a válasz forrása megmutatható.",
 "Az embedding a szöveg vagy kép vektoros (számszerű) ábrázolása. Ez teszi lehetővé a hasonlóság-keresést: két szöveg embeddingje közel van egymáshoz, ha a jelentésük hasonló. A vektoradatbázisok erre épülnek.",
 "A Kimit tud? fogalomtára huszonnyolc ilyen kifejezést magyaráz el közérthetően, és minden leckében egy kattintással elérhető. Ha egy szót nem értesz, ott a helye — nem kell külön keresned.",
],
"Prompt-aranyszabály: szerep + feladat + kontextus + formátum": [
 "A prompt a modellnek adott kérés. A jó prompt nem hosszú, hanem pontos: megmondja, ki legyen a modell (szerep), mit csináljon (feladat), mire figyeljen (kontextus) és milyen alakban adja a választ (formátum). Ez a négy elem a legtöbb hétköznapi feladathoz elég.",
 "A szerep azért számít, mert beállítja a hangnemet és a szempontot. „Legyél tapasztalt szerkesztő” más választ ad, mint „legyél türelmes tanár” — ugyanarra a szövegre. A szerep nem kód, hanem irány.",
 "A feladat és a kontextus együtt adja a tartalmat. A leggyakoribb hiba, hogy a felhasználó csak a feladatot adja meg, a kontextust nem: „fogalmazd át ezt az e-mailt” — de nem mondja meg, kinek megy, és mi a cél. A modell ilyenkor találgat.",
 "A formátum a válasz alakja: három változat, 60 szó, felsorolás, táblázat. Ha nem adod meg, a modell a saját alapértelmezését használja — és az gyakran hosszú.",
 "A Kimit tud? első moduljában ez a négy elem részletesen szerepel, gyakorlattal. A lecke végén a gyorsteszt pontosan azt kéri számon, hogy a négy elemet felismerd — mert ez a legtöbb hétköznapi feladat alapja.",
],
"Képkérés öt eleme: tárgy, stílus, fény, kompozíció, tilalmak": [
 "A képgenerátor nem olvas gondolkodást: a kérésed szavait váltja ismert képmintákra. Az öt elem — tárgy, stílus, fény, kompozíció, tilalmak — a legtöbbet adja, és ezzel az öttel irányítod a képet, nem reménykedsz.",
 "A tárgy a legfontosabb: mit lássunk. A stílus a második: vízfestmény, fotó, rajz, 3D. A fény a harmadik: reggeli fény, neonfény, derűs ég. A kompozíció a negyedik: széles látószög, közelkép, középre rendezett. A tilalmak az ötödik: felirat nélkül, emberek nélkül, szöveg nélkül.",
 "A gyakorlati tanács: ne egyszerre próbálj mindent. Először a tárgyat és a stílust állítsd be, és nézd meg az eredményt. Utána a fényt, aztán a kompozíciót. A tilalmakat utoljára tedd hozzá — és csak azt, ami tényleg zavar.",
 "A leggyakoribb hiba a szöveg a képen. A generált felirat gyakran hibás betűket ad — ezért a feliratot külön, utólag tedd rá egy szerkesztőben. Ez nem esztétikai kérdés, hanem olvashatósági.",
 "A jogi rész: a generált képek használatának feltételei eszközenként különböznek. Kereskedelmi használat előtt olvasd el a feltételeket — és ha egy élő művész stílusát kéred, az etikailag szürke zóna. A Kimit tud? kreatív MI modulja ezt is végigveszi.",
],

"Deepfake a családban: az ellenőrző kérdés menta meg a vacsort": [
 "A mélyhamisítás a családi csalások legújabb eszköze: egy rövid hangüzenet, amely úgy hangzik, mint a gyerek vagy az unoka, és pénzt kér. 2026-ban ehhez nem kell stúdió — elég egy pár másodperces hangminta a közösségi médiából.",
 "A védekezés legegyszerűbb formája egy előre megbeszélt ellenőrző kérdés. Valami, amit csak a család tud — egy régi utca neve, egy becenév, egy emlék. Ha a hívó nem tudja, akkor nem ő az, akinek mondja magát.",
 "A második szabály: pénzt és adatot soha nem a bejövő csatornán keresztül adunk. Ha a hívás gyanús, tedd le, és hívd vissza a személyt a mentett számon. Ez a trükk minden esetben működik, mert a csaló nem tudja átvenni a hívott telefonszámát.",
 "A harmadik szabály a sürgősség. A csalás mindig sürget: „most azonnal”, „ne szólj senkinek”. Ha a kérés sürgős, az már önmagában gyanús jel. A valódi segítségkérés általában türelmesebb.",
 "A családban érdemes ezt egyszer megbeszélni, és nem válsághelyzetben kitalálni. Egy ötperces beszélgetés a vacsoraasztalnál többet ér, mint bármilyen alkalmazás. És ha valaki mégis bedől, akkor sem a technológiát kell hibáztatni, hanem a folyamatot kell megerősíteni.",
],
"Így készül a heti menü a hűtő tartalmából": [
 "A heti menü az egyik legjobb hétköznapi MI-feladat: megmondod, mi van a hűtőben, milyen az időkeret, van-e allergia — és kérsz egy heti menüt. A modell nem varázsol, de a kombinálásban gyors, és meglepően jó ötleteket ad.",
 "A jó kérés három feltételt tartalmaz. Első a készlet: mi van otthon. Második a korlát: mennyi idő áll rendelkezésre, van-e laktózérzékenység, van-e olyan, amit senki nem eszik meg. Harmadik a forma: hány főre, hány napra, kell-e ebéd is.",
 "A második lépés a B-terv. A menü akkor jó, ha van helyettesítés: mi legyen, ha valamelyik alapanyag elfogy, vagy ha több idő van. Ezt is meg lehet kérdezni — a modell szívesen ad két változatot.",
 "A harmadik lépés a bevásárlólista. A menüből kérj listát, és ellenőrizd: ami már van otthon, az ne kerüljön fel. Ez a lépés az, ahol a legtöbb időt megspórolod, mert a lista kézzel írása a legunalmasabb rész.",
 "Az egészségügyi határ itt is él: a menü ötlet, nem orvosi tanács. Allergiánál és gyógyszernél kézzel ellenőrizd az összetevőket, és ha bizonytalan vagy, kérdezz szakembert. A Kimit tud? második modulja pontosan ezt a határt tanítja.",
],
"Automatizálás: egy folyamat, egy hétvége, dokumentálva": [
 "Az automatizálásnál a legnagyobb nyereség a heti ismétlődő munka kivezetése: riport, e-mail-szűrés, fájl-áthelyezés. A no-code eszközök (Zapier, Make, n8n) és az MI-jelzések ma délután megtanulhatók — a nehézség nem a technológia, hanem a folyamat kiválasztása.",
 "Az első lépés a választás: egy feladat, amit hetente legalább kétszer csinálsz, és tizenöt percig tart. Ne a legérdekesebbet válaszd, hanem a leginkább ismétlődőt. A megtérülés a gyakoriságból jön, nem a bonyolultságból.",
 "A második lépés a tervezés MI-vel: írd le a folyamatot lépésekre, és kérd meg a modellt, hogy javasoljon automatizálási tervet lépésenként. A legtöbb esetben a válasz nem kód, hanem egy folyamatábra — és ez éppen elég.",
 "A harmadik lépés a tesztelés kis téten. Az automatizálás hibája hetente ismétlődik, ezért az első héten figyelni kell: mi ment át, mi nem, hol akadt el. A dokumentáció nem extra — ez az, ami miatt fél év múlva is tudni fogod, mit csinál.",
 "A negyedik lépés a karbantartás. Az automatizálás elavul: az API változik, a fájlformátum változik, a folyamat változik. Érdemes negyedévente átnézni — és ha egy automatizálás már nem hasznos, kikapcsolni. A Kimit tud? negyedik modulja ezt a ciklust tanítja.",
],
}


def torzs_hozzaadas(digests):
    """A digest-tételekhez hozzáadja a teljes cikktörzset, ha van hozzá (cím szerint)."""
    n = 0
    for d in digests:
        for it in d.get("tetelek", []):
            if it.get("torzs"):
                continue
            t = CIKK_TORZSEK.get(it.get("cim", ""))
            if t:
                it["torzs"] = list(t)
                n += 1
    return n
