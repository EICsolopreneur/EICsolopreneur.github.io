# Top 10 AI-hír-forrás — mintafelítés (2026. november, ellenőrzött alapokkal)

Módszer: élő oldalak letöltése ebben a sessionben [V] + a projekt korábbi, ellenőrzött kutatása. Ahol a web_search megbízhatatlan volt, ott közvetlen fetchre támaszkottunk.

| # | Forrás | Modell | Amit átveszünk |
|---|---|---|---|
| 1 | **Techmeme** (techmeme.com) [V: teljes 45 KB HTML] | Szerkesztett link-aggregátor: forrás + EGY saját mondat + „More: 15 forrás” | A szerzői jogbiztonság aranyszabálya: sosem másol szöveget — saját egy-mondatos összefoglaló + forráslinkek sorban. Ezt követi a napi motorunk. |
| 2 | **TLDR AI** [V: 8M+ heti nyitó, korábbi kutatás] | Multi-listás hírlevél, rövid tételek | Tételenként 2 mondat maximum; több függőleges lista (AI, tech, karrier). |
| 3 | **The Rundown** [V: 3,5M feliratkozó] | Egy téma, mélyen, napi | A „mélyanyag” heti ritmus (Kimit+ heti ajánlat). |
| 4 | **Ben's Bites** [V] | Közösségi kuráció | Olvasói beküldés + szerkesztői válogatás kettőssége. |
| 5 | **Hacker News (Algolia)** [V: élő API] | Közösségi pontszám mint jel | A napi motorunk pontozza a közösségi visszhangot (pontszám + kommentek). |
| 6 | **The Verge – AI** [V: RSS] | Gyors, címszintű, RSS-barát | A gépi fordításos csatornák forráslistája. |
| 7 | **MIT Technology Review** [R] | Elemző mélység | „Hosszabb olvasnivaló” szekció: csak link + szerkesztői note. |
| 8 | **Ars Technica – AI** [R] | Technikai pontosság | Fogalomtár-hivatkozás minden szakzsargonra. |
| 9 | **Stanford AI Index** [V: 2026 riport élő] | Éves, adatvezérelt állásfoglalás | Évi egyszeri „állásfoglalás” modulfrissítés a tananyagban. |
| 10 | **EU AI Act timeline** (artificialintelligenceact.eu) [V: 2026-08-31-i frissítés] | Határidő-vezérelt szabályozási figyelés | „Határidő-naptár” szekció a hírekben (GPAI: 2027-08-02). |

## A beépített legjobb gyakorlatok (implementálva)
1. **Techmeme-minta a hírmotorban:** link + max. 2 saját mondat + forrássor. Sosem másolt bekezdés. (→ `automation/daily_pull.py`)
2. **Kétsebességű kiadás:** automatikus gyűjtés (gépi fordítással, jelölve) + szerkesztői válogatás.
3. **Közösségi jel mint rangsor:** HN-pontszám a forráskutatásban.
4. **Határidő-naptár:** EU AI Act mérföldkövek saját szekcióban.
5. **Többnyelvű kiadás:** HU kanonikus + EN/DE gépi, jelölt fordítással.
6. **Tananyag-hírevény:** évi egyszeri Index-alapú frissítés a modulokban (2026-os AI Index már be van dolgozva a tények közé).

## Forrás-frissességi szabály (a tulajdonos Ground rule-ja)
- Történeti építkezéshez („hogyan jutottunk ide”) 2025 és korábbi források hivatkozva ok.
- **Aktuális állítás, statisztika, következtetés: csak legfrissebb, dátumozott forrás** — a tényeknél dátum + forrás kötelező.
