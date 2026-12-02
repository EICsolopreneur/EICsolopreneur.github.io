# Kimit tud? — hosting options (researched 2026-12-03)

Site: **5.6 MB, 346 files, largest file 42 KB, 300 HTML pages**. Pure static — no server, no database.
Every option below serves it comfortably; the choice is about price, commercial terms and CDN.

## Recommendation

### 1. Cloudflare Pages — FREE, commercial OK  ← start here
| | |
|---|---|
| Price | $0 forever |
| Bandwidth | unlimited (static assets) |
| Builds | 500 / month |
| Files | 20,000 per site (we use 346) |
| Max file | 25 MiB (we use 42 KB) |
| Custom domains | 100 per project |
| SSL | automatic |
| Commercial use | **allowed** |

Deploy: `npx wrangler pages deploy site --project-name kimittud`
(First run opens a browser login. Or connect a Git repo for auto-deploy on push.)

### 2. Netlify Free — FREE, commercial OK
| | |
|---|---|
| Price | $0 forever |
| Custom domain + SSL | included |
| Global CDN | included |
| Commercial use | allowed |

Deploy: `npx netlify-cli deploy --dir=site --prod`
Paid tiers: Personal $9/mo, Pro $20/mo (credit-based, 2026 pricing).

### 3. Hetzner Cloud — best bang for the buck if you outgrow free
| | |
|---|---|
| Price | from **€5.49 / month** excl. VAT (Regular Performance, shared vCPU) |
| Location | Germany / Finland (GDPR) |
| What you get | full VPS — nginx, cron, the daily build, Argos translation, everything |

Use when you want the *whole pipeline* (news pull + translation + build) on a server instead of your desk.

### 4. Self-host on the home rig — FREE, FOSS
You already have the EPYC 7763 and a public IP. Add Cloudflare Tunnel (free) to avoid port-forwarding
and get automatic TLS:

    cloudflared tunnel --url http://localhost:8062     # quick test URL
    # or a named tunnel bound to kimittud.com for production

Downside: your home uplink and uptime become the site's uptime.

## ⚠ Avoid for this project: GitHub Pages
Free and FOSS-friendly, BUT the docs state it is
"not intended for or allowed to be used as a free web-hosting service to run your online business".
Kimit tud? is monetized (sponsors, Kimit+), so GitHub Pages is a ToS risk.
Its limits are also lower: 1 GB site, 100 GB/month soft bandwidth.

## Comparison

| Option | Cost | Bandwidth | Commercial | CDN | Effort |
|---|---|---|---|---|---|
| **Cloudflare Pages** | $0 | unlimited | ✅ | global | 1 command |
| Netlify Free | $0 | generous | ✅ | global | 1 command |
| Hetzner VPS | €5.49/mo | your NIC | ✅ | none (add CF) | server setup |
| Home rig + CF Tunnel | $0 | home uplink | ✅ | via Cloudflare | tunnel setup |
| GitHub Pages | $0 | 100 GB/mo | ❌ prohibited | global | 1 push |

## Notes
- The site is fully static: no build step needed at the host. You can upload `site/` as-is.
- `site/_headers` is included for Cloudflare/Netlify security + cache headers.
- Rebuild locally with `KIMITTUD_GYORS=1 python3 build.py` (fast) or `python3 build.py` (full translation).
- The daily 05:30 timer only runs while this machine is on. On a VPS it runs always.
