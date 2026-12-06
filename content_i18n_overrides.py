# -*- coding: utf-8 -*-
"""Kézzel írt EN/DE fordítások a legfontosabb oldalszövegekhez.
Ezek elsőbbséget élveznek a gépi fordítással szemben."""

OVERRIDES = {
# ---------------- Rólunk ----------------
"Rólunk": ("About", "Über uns"),
"Miért Kimit tud?": ('Why "Kimit tud?"', 'Warum „Kimit tud?"'),
"A név egy szójáték: a Kimit tud? úgy is olvasható, hogy „K(i)mit tud?” — és a MI a mesterséges intelligencia magyar rövidítése. Tehát: mit tud az MI? Ezt a kérdést kérjük el naponta, magyarul.": (
 "The name is a pun: <strong>Kimit tud?</strong> can also be read as <em>\"K(i)mit tud?\"</em> (\"who knows what?\") — and <strong>MI</strong> is the Hungarian abbreviation for <em>mesterséges intelligencia</em> (artificial intelligence). So: what does AI know? We ask that question every day, in Hungarian.",
 "Der Name ist ein Wortspiel: <strong>Kimit tud?</strong> lässt sich auch als <em>„K(i)mit tud?“</em> („wer weiß was?“) lesen — und <strong>MI</strong> ist die ungarische Abkürzung für <em>mesterséges intelligencia</em> (künstliche Intelligenz). Also: Was weiß die KI? Diese Frage stellen wir jeden Tag, auf Ungarisch."),
"Nem hírgép vagyunk: minden kiadást emberi kéz válogat és foglalja össze, a nemzetközi forrásokkal együtt. A tananyagot pedagógiai célra építettük: leckék, gyakorlás, gyorsteszt — és korosztályra szűrhető tartalom.": (
 "We are not a news machine: every edition is curated and summarised by a human editor, together with the international sources. The curriculum is built for teaching: lessons, practice, quick tests — and content filtered by age group.",
 "Wir sind keine Nachrichtenmaschine: jede Ausgabe wird von einem menschlichen Redakteur kuratiert und zusammengefasst, gemeinsam mit den internationalen Quellen. Der Lehrplan ist für den Unterricht gebaut: Lektionen, Übungen, Schnelltests — und altersgefilterte Inhalte."),
"Az oldalon néhány link partnerlink; ez tartja fenn az ingyenes tartalmat, és nem módosítja az árakat.": (
 "Some links on this site are affiliate links; they keep the content free and do not change the prices.",
 "Einige Links auf dieser Seite sind Affiliate-Links; sie halten die Inhalte kostenlos und verändern die Preise nicht."),

# ---------------- Adatvédelem ----------------
"Adatvédelem": ("Privacy", "Datenschutz"),
"Adatkezelési tájékoztató": ("Privacy notice", "Datenschutzhinweis"),
"A Kimit tud? oldalán nincs kötelező regisztráció. A hírlevél-feliratkozásnál az e-mail-címet csak a hírlevél küldésére kezeljük, a leiratkozás egy kattintás. A korosztály-beállítás és a lecke-állapot kizárólag a saját böngésződben tárolódik (localStorage), nem kerül hozzánk.": (
 "There is no mandatory registration on Kimit tud?. If you subscribe to the newsletter, your email address is used only to send it, and unsubscribing takes one click. Your age setting and lesson progress are stored only in your own browser (localStorage) and never reach us.",
 "Auf Kimit tud? gibt es keine Pflichtregistrierung. Wenn Sie den Newsletter abonnieren, wird Ihre E-Mail-Adresse nur zum Versand verwendet, und die Abmeldung ist ein Klick. Alterseinstellung und Lektionsfortschritt werden ausschließlich in Ihrem eigenen Browser (localStorage) gespeichert und erreichen uns nie."),
"A külső linkek (források, eszközök) a céges adatkezelésük alatt állnak; a partnerlinkek nem gyűjtenek több adatot, mint amennyi a normál oldal-látogatáshoz kell.": (
 "External links (sources, tools) are governed by their own companies' data policies; affiliate links collect no more data than a normal page visit requires.",
 "Externe Links (Quellen, Werkzeuge) unterliegen den Datenschutzrichtlinien der jeweiligen Unternehmen; Affiliate-Links erheben nicht mehr Daten als ein normaler Seitenbesuch."),
"Adatkezelési kérdés:": ("Data protection questions:", "Datenschutzfragen:"),

# ---------------- Módszertan ----------------
"Hogyan dolgozunk — a Kimit tud? módszertana": (
 "How we work — the Kimit tud? methodology", "Wie wir arbeiten — die Methodik von Kimit tud?"),
"Amit minden hírkiadás és lecke mögött vállalunk: szerkesztési elvek, forráskezelés, MI-átláthatóság.": (
 "What we stand behind in every news edition and lesson: editorial principles, source handling, AI transparency.",
 "Wofür wir bei jeder Nachrichtenausgabe und Lektion stehen: redaktionelle Prinzipien, Quellenumgang, KI-Transparenz."),
"Válogatás: ember dönt, gép gyűjt": ("Curation: humans decide, machines collect", "Kuratierung: Menschen entscheiden, Maschinen sammeln"),
"A napi kiadást automatikus gyűjtés készíti elő (nemzetközi AI-források, gépi fordítással), de a végső válogatás, a magyar összefoglalók és a besorolás emberi szerkesztői munka. Az automatikus tételek mindenhol jelölve vannak — ez nem hátrány, hanem átláthatóság.": (
 "The daily edition is prepared by automatic collection (international AI sources, machine-translated), but the final selection, the Hungarian summaries and the classification are human editorial work. Automatic items are labelled everywhere — that is not a weakness, it is transparency.",
 "Die Tagesausgabe wird durch automatische Sammlung vorbereitet (internationale KI-Quellen, maschinell übersetzt), aber die endgültige Auswahl, die ungarischen Zusammenfassungen und die Einordnung sind menschliche Redaktionsarbeit. Automatische Beiträge sind überall gekennzeichnet — das ist kein Nachteil, sondern Transparenz."),
"Forráskezelés: minden tételhez forrás": ("Source handling: every item has a source", "Quellenumgang: jeder Beitrag hat eine Quelle"),
"Minden hírnek megadjuk a forrást (ki, hol), és a címre kattintva az eredeti anyag jön. Ha egy állítás csak a forrásnál ellenőrizhető, azt írjuk, nem magyarázzuk túl.": (
 "Every news item states its source (who, where), and the original material is linked. If a claim can only be verified at the source, we say so instead of over-explaining.",
 "Jeder Nachrichtenbeitrag nennt seine Quelle (wer, wo), und das Originalmaterial ist verlinkt. Wenn eine Aussage nur an der Quelle überprüfbar ist, sagen wir das, statt zu überinterpretieren."),
"A tananyag: nem szalaccsík, hanem folyamat": ("The curriculum: not a news ticker but a process", "Der Lehrplan: kein Nachrichtenticker, sondern ein Prozess"),
"A leckék tananyagnak íródtak: rövid, gyakorlatias, gyorsteszttel. A modulok egymásra épülnek, de önállóan is olvashatók. Minden leckénél megadjuk a korosztályi javaslatot — a szülői becsülés helyett ez a kiinduló.": (
 "The lessons are written as teaching material: short, practical, with a quick test. The modules build on each other but can also be read on their own. Each lesson states its recommended age group — a starting point rather than a guess by parents.",
 "Die Lektionen sind als Lehrmaterial geschrieben: kurz, praktisch, mit Schnelltest. Die Module bauen aufeinander auf, sind aber auch einzeln lesbar. Jede Lektion nennt die empfohlene Altersgruppe — ein Ausgangspunkt statt elterlicher Vermutungen."),
"MI-átláthatóság": ("AI transparency", "KI-Transparenz"),
"Ott jelöljük, ahol MI volt a folyamatban: gépi fordítás, generált kép, automatikus összefoglaló. A szerkesztői tartalmaknál ez mindig látható — mert a bizalom a mi fő mérőnk.": (
 "We label everywhere AI was involved in the process: machine translation, generated image, automatic summary. For editorial content this is always visible — because trust is our main measure.",
 "Wir kennzeichnen überall, wo KI im Prozess beteiligt war: maschinelle Übersetzung, generiertes Bild, automatische Zusammenfassung. Bei redaktionellen Inhalten ist das immer sichtbar — denn Vertrauen ist unser wichtigstes Maß."),
"Üzleti modell: tiszta szekciók": ("Business model: clean sections", "Geschäftsmodell: klare Bereiche"),
"A hirdetés mindig címkézett, a partnerlinkek jelölve. Nem keverjük a szerkesztőségi tartalmat a reklámmal — lásd a médiakínálatot és az adatvédelmi tájékoztatót.": (
 "Advertising is always labelled, affiliate links are marked. We never mix editorial content with advertising — see the media kit and the privacy notice.",
 "Werbung ist immer gekennzeichnet, Affiliate-Links sind markiert. Wir vermischen redaktionelle Inhalte niemals mit Werbung — siehe Mediakit und Datenschutzhinweis."),
"Módszertan": ("Methodology", "Methodik"),
"Transzparencia": ("Transparency", "Transparenz"),
"A módszertanról": ("About the methodology", "Zur Methodik"),

# ---------------- 404 ----------------
"Ez az oldal még nem tudja magát": ("This page doesn't know itself yet", "Diese Seite kennt sich noch nicht"),
"Nem baj: a MI is téved néha. Próbáld a főoldalt vagy a keresést.": (
 "No problem: AI is wrong sometimes too. Try the homepage or the search.",
 "Kein Problem: auch KI irrt sich manchmal. Versuchen Sie die Startseite oder die Suche."),
"Nem találtuk az oldalt": ("Page not found", "Seite nicht gefunden"),

# ---------------- Premium / Kimit+ ----------------
"Kimit+ · előfizetés": ("Kimit+ · subscription", "Kimit+ · Abo"),
"A napi kiadásból több: Kimit+": ("More than the daily edition: Kimit+", "Mehr als die Tagesausgabe: Kimit+"),
"Ami az ingyenesben jön: a napi hat tétel és a teljes mini-MBA. Ami a Kimit+ban jön: a mélyanyag, a gyakorlás, a közösség és az élő kérdés-válasz.": (
 "The free tier gives you the six daily items and the full mini-MBA. Kimit+ adds the deep dives, exercises, the community and live Q&A.",
 "Das kostenlose Angebot umfasst die sechs Tagesbeiträge und das vollständige Mini-MBA. Kimit+ bietet die Deep Dives, Übungen, die Community und Live-Q&A."),
"Csomagok": ("Plans", "Tarife"),
"Ingyenes": ("Free", "Kostenlos"),
"Felnőtt": ("Adult", "Erwachsener"),
"Céges": ("Company", "Firma"),
"Egyeztetés alapján": ("By arrangement", "Nach Vereinbarung"),
"Ajánlott": ("Recommended", "Empfohlen"),
"Korai hozzáférést kérek": ("Request early access", "Frühen Zugang anfragen"),
"Kérek ajánlatot": ("Request a quote", "Angebot anfragen"),
"Napi hat MI-tétel magyarul": ("Six AI items daily in Hungarian", "Sechs KI-Beiträge täglich auf Ungarisch"),
"A teljes MI-mini-MBA": ("The full AI mini-MBA", "Das vollständige KI-Mini-MBA"),
"Fogalomtár, eszköztár": ("Glossary, tool kit", "Glossar, Werkzeugkasten"),
"Hírlevél-feliratkozás": ("Newsletter signup", "Newsletter-Anmeldung"),
"Minden, ami az ingyenesben": ("Everything in Free", "Alles aus Kostenlos"),
"Heti mélyanyag: egy téma alaposan": ("Weekly deep dive: one topic in depth", "Wöchentlicher Deep Dive: ein Thema gründlich"),
"Lecke-jegyzetek és PDF-összefoglalók": ("Lesson notes and PDF summaries", "Lektionsnotizen und PDF-Zusammenfassungen"),
"Havi élő kérdés-válasz": ("Monthly live Q&A", "Monatliches Live-Q&A"),
"Korai hozzáférés új modulokhoz": ("Early access to new modules", "Früher Zugang zu neuen Modulen"),
"Cégméretű MI-képzés (munkaidőben)": ("Company-wide AI training (during work hours)", "KI-Schulung fürs ganze Unternehmen (Arbeitszeit)"),
"Saját folyamatokra szabott anyag": ("Material tailored to your processes", "Auf Ihre Prozesse zugeschnittenes Material"),
"Szponzorálás és egyedi kiadások": ("Sponsorship and custom editions", "Sponsoring und Sonderausgaben"),

# ---------------- Hírlevél ----------------
"Hírlevél": ("Newsletter", "Newsletter"),
"A mai MI-kiadás, reggelente a fiókodban": ("Today's AI edition, in your inbox every morning", "Die heutige KI-Ausgabe, jeden Morgen im Postfach"),
"Egy levél, két perc: a nap hat MI-tétele magyar összefoglalóval. Ingyenes, egy kattintás a leiratkozás.": (
 "One email, two minutes: the day's six AI stories with Hungarian summaries. Free, one-click unsubscribe.",
 "Eine E-Mail, zwei Minuten: die sechs KI-Stories des Tages mit ungarischen Zusammenfassungen. Kostenlos, Abmeldung mit einem Klick."),
"E-mail-cím": ("Email address", "E-Mail-Adresse"),
"Feliratkozom": ("Subscribe", "Abonnieren"),
"Heti egy mélyanyag-kivonat": ("One weekly deep-dive excerpt", "Ein wöchentlicher Deep-Dive-Auszug"),
"Nincs spam, nincs adateladás": ("No spam, no data selling", "Kein Spam, kein Datenverkauf"),

# ---------------- Médiaajánlat ----------------
"Médiakínálat": ("Media kit", "Mediakit"),
"Hirdess ott, ahol a magyar MI-tanulók minden nap járnak": (
 "Advertise where Hungarian AI learners come every day", "Werben Sie dort, wo ungarische KI-Lernende täglich sind"),
"Napi hírkiadás, tananyag és eszköztár — egy közösség, ami naponta visszatér. Helyek és árak lent.": (
 "Daily news edition, curriculum and tool kit — a community that returns every day. Placements and prices below.",
 "Tägliche Nachrichtenausgabe, Lehrplan und Werkzeugkasten — eine Community, die täglich zurückkehrt. Platzierungen und Preise unten."),
"Helyek és árak (induló lista)": ("Placements and prices (launch list)", "Platzierungen und Preise (Startliste)"),
"Hely": ("Placement", "Platzierung"),
"Formátum": ("Format", "Format"),
"Ár": ("Price", "Preis"),
"Főoldal": ("Homepage", "Startseite"),
"Napi hírkiadás": ("Daily news edition", "Tägliche Nachrichtenausgabe"),
"Leckék oldalsávja": ("Lesson sidebar", "Lektions-Seitenleiste"),
"Eszköztár": ("Tool kit", "Werkzeugkasten"),
"Kapcsolat": ("Contact", "Kontakt"),
"Médiakérdés": ("Media enquiry", "Medienanfrage"),
"Szponzorált kártya, napi": ("Sponsored card, daily", "Gesponserte Karte, täglich"),
"Egy szponzor a kiadás tetején": ("One sponsor at the top of the edition", "Ein Sponsor oben in der Ausgabe"),
"Szöveges hirdetés": ("Text ad", "Textanzeige"),
"Kiemelt eszköz-kártya": ("Featured tool card", "Hervorgehobene Werkzeugkarte"),
"Szponzorált szekció": ("Sponsored section", "Gesponserter Bereich"),

# ---------------- META / márkanarratíva ----------------
"Mindent, amit az MI tud – magyarul.": (
 "Everything AI knows — in Hungarian.",
 "Alles, was KI weiß — auf Ungarisch."),
"A Kimit tud? magyar nyelvű MI-magazin és tanulóplatform: napi hírösszefoglalók, gyakorlatias MI-mini-MBA és korosztályhoz igazított tartalom.": (
 "Kimit tud? is a Hungarian-language AI magazine and learning platform: daily news summaries, a practical AI mini-MBA and age-appropriate content.",
 "Kimit tud? ist ein ungarischsprachiges KI-Magazin und eine Lernplattform: tägliche Nachrichtenzusammenfassungen, ein praktisches KI-Mini-MBA und altersgerechte Inhalte."),
"AI-magazin és tanulóplatform": ("AI magazine and learning platform", "KI-Magazin und Lernplattform"),
"magyar olvasók és tanulók": ("Hungarian readers and learners", "ungarische Leser und Lernende"),
"Indulj el az MI-mini-MBA-n": ("Start the AI mini-MBA", "Starte das KI-Mini-MBA"),

# ---------------- 404 ----------------
"Ez az oldal még nem tudja magát": (
 "This page doesn't know itself yet", "Diese Seite kennt sich noch nicht"),
"Nem baj: a MI is téved néha. Próbáld a főoldalt vagy a keresést.": (
 "No problem: AI gets it wrong sometimes too. Try the homepage or the search.",
 "Kein Problem: auch KI irrt sich manchmal. Versuch es mit der Startseite oder der Suche."),
"Nem találtuk az oldalt": ("Page not found", "Seite nicht gefunden"),
"Ez az oldal nem létezik — próbáld a főoldalt.": (
 "This page does not exist — try the homepage.", "Diese Seite existiert nicht — versuche die Startseite."),
"Főoldal": ("Home", "Startseite"),

"Transzparencia": ("Transparency", "Transparenz"),
"Kérdésed a módszertanról:": ("Questions about the methodology:", "Fragen zur Methodik:"),

# ---------------- Tananyag ----------------
"A tananyag: nyolc modul,": ("The curriculum: eight modules,", "Der Lehrplan: acht Module,"),
"lecke": ("lessons", "Lektionen"),
"Minden lecke 5–8 perc, gyakorlati feladatokkal és gyorstesztel. Állítsd be a korosztályodat — a lista csak azt mutatja, ami neked való.": (
 "Every lesson takes 5–8 minutes, with practical tasks and a quick test. Set your age group — the list shows only what suits you.",
 "Jede Lektion dauert 5–8 Minuten, mit praktischen Aufgaben und einem Schnelltest. Stelle deine Altersgruppe ein — die Liste zeigt nur, was zu dir passt."),

"Kezdőlap": ("Home", "Startseite"),
"Tananyag": ("Curriculum", "Lehrplan"),
"Hírek": ("News", "Nachrichten"),
"Modul": ("Module", "Modul"),
"Fogalom": ("Term", "Begriff"),
"Eszköz": ("Tool", "Werkzeug"),
}
