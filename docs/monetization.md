# Monetizációs terv — kimittud.com
## Bevételi csatornák (sorrend: indulási sebesség szerint)
1. **Hírlevél + web szponzorálás.** Napi kiadás top-szekció: egy szponzor/kiadás. Induló ár: 60 000 Ft/kiadás (horgony: Bitport 330 000 Ft/hét [V]). Két heti kiadás már 480 000 Ft/hó bevételt jelent 16 szponzorált nappal.
2. **Partnerlinkek az Eszköztárban.** Minden eszköz-kártya `rel="sponsored"` + lábjegyzet. A MI-eszközök affiliate-kifizetései 20–30%.
3. **Kimit+ előfizetés.** 2 990 Ft/hó vagy 24 900 Ft/év. Tartalom: heti mélyanyag, lecke-jegyzetek, PDF, havi élő Q&A. 300 előfizető ≈ 900 000 Ft/hó.
4. **Céges MI-képzés.** A `/premium/` céges kártya `ceges@kimittud.example` — napjainkban a leggyorsabban növő B2B-szegmens (Eurostat: 70,89% „szakértelem hiánya" akadály).
5. **Később:** tanfolyam-értékesítés, szponzorált modul, álláshirdetés-sáv.

## Helyfoglalások a kódban
- `.sponsor` — szponzor-kártya (főoldal, lecke-oldalsáv) — címkézve: „Hirdetés · Szponzorált hely"
- `.tool-card` — `rel="sponsored"` + lábjegyzet az eszköztárban
- `premium/index.html` — előfizetési csomagok (a fizetés gomb placeholder, a Stripe-kapcsolás külön feladat)

## Első 30 nap cél
- 3 szponzori beszélgetés a médiaajánlattal
- 100 hírlevél-feliratkozó
- 10 Kimit+ korai hozzáférés-kérés
