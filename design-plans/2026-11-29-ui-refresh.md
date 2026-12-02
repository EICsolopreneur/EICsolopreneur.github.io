# UI-frissítési terv — Kimit tud? (2026-11-29)

## Design language
- Audited surface: teljes generált oldalcsalád (főoldal, tananyag, leckék, hírek, eszköztár, premium; HU/EN/DE)
- Design sources: `design-system/kimit-tud/MASTER.md` (ui-ux-pro-max, prémium fekete-arany), design-taste-frontend háziszabályok, WCAG 2.1 AA
- Documented decisions: világos téma mint alap; mélykék (#16305B) + kék interakció (#1E5ED2); arany mint megőrzött kiemelő akcent (#8A6A12/#D9A521); 4,5:1 kontraszt; 44 px érintőcél; reduced-motion
- Governing owners and consumers: `assets/kimit.css` token-táblái; minden generált oldal
- Explicit exceptions: nincs dokumentált kivétel

## Findings
| # | Problem | Evidence | Proposed change | Scope | Confidence |
| --- | --- | --- | --- | --- | --- |
| 1 | A sötét téma volt az alapértelmezett, a tartalom-olvasás (hosszú magyar szöveg) világos felületen olvashatóbb — és a felhasználó világosat kért | `build.py` page(): `data-tema="sotet"` alapértelmezett; felhasználói utasítás 2026-11-29 | Alapértelmezett téma → `vilagos`; a sötét marad választhatóként | Minden oldal | High |
| 2 | A forgó MI-pulzus 2025-es adatokat mutatott aktuális tényként (a felhasználó ground rule-ja: aktuális állítás csak legfrissebb forrásból) | `content_data.py` FACTS — pl. Eurostat 2025, AI Index 2025 hivatkozások dátumjelölés nélkül | FACTS újraírása: 2026-i, dátumozott tételek + a történeti tételek explicit „történeti” jelölése | Főoldal ticker + MI-pulzus kártyák | High |
| 3 | Magyar felületi szöveg angolszász szerkezeti kalkükusokat tartalmazott (pl. „Mit tegyél egy chatbe SOHA?”, „elolvastad”, „cégméretű sebességgel”) | felhasználói visszajelzés 2026-11-29 + `automation/hu_lint.py` illeszkedések | 12 kézzel lektorált csere + tartós lint a jövőbeni tartalomhoz | Minden magyar szöveg | High |

## Improve first
Az 1-es (világos alapértelmezett téma) — ez hatja át az egész olvasási élményt; a 2–3-as ugyanitt, ugyanabban a kiadásban implementálva.

## Státusz
A felhasználó explicit „improve it substantially / lighter theme” kérésére a fenti három találálat **implementálva** lett ebben a kiadásban (nem csak tervként): `assets/kimit.css` token-csere, `content_data.py` FACTS-frissítés, `automation/hu_lint.py` bevezetése + 12 szövegjavítás.

## Kontraszt-mérés (WCAG, a beállított tokenekből)
- Test/háttér világosban: **12,45:1** · halvány: **7,58:1** · link-kék: **5,51:1** · arany kiemelés: **4,76:1**
- CTA (fehér/mélykék): **13,06:1** · sötét téma test: **15,77:1** · arany sötétben: **8,46:1**
- Minden páros átmegy a 4,5:1-en.
