# Kimit tud? — a magyar MI-magazin és tanulóplatform

**Domain:** kimittud.com · **Nyelv:** magyar · **Stack:** statikus HTML (build.py) + egy CSS + egy JS + Python automatizálás

## Futtatás
```bash
python3 build.py          # a site/ mappába generál ~59 oldalt
python3 automation/daily_pull.py   # napi hírfutás + fordítás (cron/Actions)
```
A `site/` mappa deployolható Cloudflare Pages, GitHub Pages vagy bármilyen statikus tárhelyre.
A `.github/workflows/daily.yml` minden nap 05:30-kor lefuttatja a hírfutást és újragenerálja az oldalt.

## Struktúra
- `content_data.py` — tartalom-adatbázis (8 modul, 36 lecke, 13 vezető, 14 eszköz, 28 fogalom, 20 tény)
- `automation/daily_pull.py` — RSS → gépi fordítás (hu) → pontozás → napi kiadás JSON
- `assets/kimit.css` / `kimit.js` — dizájntokok és klienst réteg (téma, korosztály, keresés, kvíz, haladás, élő hírek)
- `design-system/kimit-tud/MASTER.md` — a generált dizájntokok (ui-ux-pro-max)
- `docs/competitive-analysis.md` — nemzetközi aggregátorok elemzése, mit javítottunk
- `docs/monetization.md` — bevételi terv

## Monetizáció
Szponzorált helyek (címkézve), partnerlinkek (jelölve), Kimit+ előfizetés, céges képzés — lásd `docs/monetization.md` és a `/mediaajanlat/` oldalt.
