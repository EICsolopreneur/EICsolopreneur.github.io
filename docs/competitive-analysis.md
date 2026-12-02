# Versenytárs-elemzés — mit vettünk át, mit javítottunk
*(A reverse-engineer-anything keretében: élő oldalak strukturált elemzése. A REA bináris-vizsgáló rétege weboldalakra nem alkalmazandó — az élő oldalakat közvetlen HTTP-lehívással, a korábbi kutatási korpuszsal [V] elemeztük.)*

## Elemeztek
| Oldal | Eredmény | Tanulság |
|---|---|---|
| TLDR (tldr.tech/ai) | 2 KB, JS-shell [V] | Ismert modell: multi-listás hírlevél, szponzorált szekciók, mélység nélküli címek |
| The Rundown (subscribe) | 300 B, JS-shell [V] | Ismert: egy téma, mélyen — napi e-mail függőség |
| Ben's Bites | 280 B, JS-shell [V] | Ismert: közösségi kuráció, kibocsátói hírek |
| Bitport.hu (HU) | teljes 2026-os árlista [V, korábbi kutatás] | HU banner-piaci horgony: 330 000 Ft/hét főoldali roadblock |
| HWSW (HU) | élő, AI-hírek + „AI másképpen" meetup [V] | A magyar AI-olvasói kereslet igazolt, de általános tech-oldalon |

## Mi a közös bennük — és mit javítunk
1. **Napi címek, nincs mélység.** Mindenki címet ad, senki nem tanít. → **Mi:** a hír a mini-MBA-leckékre hivatkozik, a lecke a hírekben él.
2. **Angol-monopólium.** A nemzetközi hírek magyarul csak gépi szalagcímeken jönnek. → **Mi:** napi automatikus fordítás (gtx) + emberi szerkesztés.
3. **Nincs korosztály.** Egyetlen hang, mindenkihez. → **Mi:** korosztály-szűrő (6–10 / 11–14 / 15–18 / 18+), localStorage-ben.
4. **Nincs tanulási folyamat.** Hírlevél nem képzés. → **Mi:** 8 modul, 36 lecke, gyorsteszt, haladás-mérés, „Megcsináltam".
5. **Zakaszatlan monetizáció.** Szponzor + affiliate kavar. → **Mi:** tiszta szekciók: szponzorált hely (címkézve), partnerlinkek (jelölve), Kimit+ előfizetés, médiakínálat lap.

## A „$1M-os" megjelenés forrásai
- Dizájntokok: `design-system/kimit-tud/MASTER.md` (ui-ux-pro-max generálta) — prémium fekete-arany, Cormorant + Montserrat.
- Háziszabályok (design-taste-frontend): kép-címek nélküli vizuálok, szekciónként egy képernyő, egyenlő élek, hover-lift 2 px, hero egyszeri belépés, ciklus 2,5–4 s szünetgombbal, reduced-motion tisztelet, 44 px érintőcél, 4,5:1 kontraszt, nem lila.
