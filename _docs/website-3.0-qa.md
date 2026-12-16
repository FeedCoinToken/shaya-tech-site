# Website 3.0 — Technology & Global Business: QA report (16 Dec 2026)

Branch `redesign/website-3.0` (from `redesign/website-2.0`). `main` and the public site untouched. Rollback: `rollback/pre-website-2.0`.

## What changed
- Identity: logo colours (route teal #0B7A6E, node amber #E9B92E, navy #13243A), self-hosted Schibsted Grotesk + Figtree (OFL, @fontsource 5.3.1). No external font or CDN requests.
- Home: practice router in the hero (5 practices → active services and prices), facts strip, five practices with generated conceptual art, standalone AI & automation section with a live time-saving estimate, AI + engineer review method, services grouped by practice, commission partnerships section, 5 sample deliverables (2.0 evaluation sheet kept), quote comparison tool (kept, localStorage), markets, founder timeline, insights, mailto contact form.
- Architecture: `_tools/v3.py` PRACTICES lists only active services; a future service is added in `services_content.py` and listed under its practice. Same 28 URLs, IT default + EN.
- Kept: S1–S7 titles, prices, times, legal note on S7, privacy texts, P.IVA in footer, Formspree off (`formspree_id` empty), Cloudflare cookieless analytics token unchanged.
- New social preview image (og-image.png).

## Tests (Playwright + Chrome, local build)
- Viewports 1440×900, 834×1112, 390×844 on home IT/EN, services index, two service pages, privacy, an article, 404: no horizontal page overflow, no JS errors (only the blocked analytics beacon).
- axe-core (wcag2a/aa, 2.1aa, best-practice) on 27 pages: 0 violations after fixes (contrast of teal text on the grey band fixed).
- Links: 78 internal links + anchors checked, 0 broken.
- Lighthouse mobile: home IT 98/100/100/100 (perf/a11y after fix/BP/SEO), home EN 99, AI service page 100/100/100/100; LCP 1.8–2.1 s, CLS 0.
- Vercel Web Interface Guidelines: skip link, visible focus, labels/autocomplete, aria-live, reduced motion, tabular numbers, Intl number formatting, theme-color, touch-action applied.
- Tools: practice router (click, keyboard arrows/Home/End), AI estimate (sliders), sample tabs with hash, quote tool, mobile menu: verified.

## Known limits
- No real photography (no licensed photos available offline); art is generated SVG.
- Live domain cannot be tested from the workspace proxy; tests run on the identical local build.

## Rebuild "Night route" (16 Dec 2026, 19:40) — after Shaya's feedback that the visual change was too small
- New structure: full-bleed 3D route hero (canvas 2D perspective, glow passes, spiralling strands, particles, perspective floor grid, pointer + scroll camera, poster first, starts on idle, pauses off-screen, static under reduced motion), oversized h1 with one live word cycling the five practices (two rounds then rest; linked to the glowing node), scroll-lit statement, sticky practice stage with 3D tilt and light grid + five chapters, AI lab console, outlined-number method pipeline, filterable price index, amber-lit partnerships, giant footer wordmark. Dark/paper rhythm.
- Type: Bricolage Grotesque (display, 500) + Figtree; two font files (98 KB). DESIGN-3.0.md documents the system (Awesome DESIGN.md format; Taste Skill layout and type rules applied).
- Tests: 27 pages axe 0 violations; 78 internal links 0 broken; no page overflow at 1440/834/390; Lighthouse mobile home IT 98/100/100/100, EN 95/100/100/100, service pages 99/100/100/100; CLS 0; hero 59–60 fps desktop/mobile; live word causes no layout shift.
- Before/after full-page comparisons produced (desktop and mobile).

## Final pre-approval round (16 Dec 2026, 21:30) — Shaya 21:08
- Headline/lede per Shaya; engineering background as trust line; no signature/approval/guarantee wording (grep checked IT/EN home).
- Conversion: "Come iniziare" (free call → form with topic preset, buy a service → prices, partnership → mailto); hero primary CTA = free first call; mobile action bar (services, prices, contact) after the hero.
- Mobile: home 24,230 → 17,083 px at 390 wide (−30%): repeated practice art, map, long descriptions and timeline details hidden on phones; quote tool opens on demand.
- Founder photo: rendered only when assets/img/founder.jpg exists; nothing visible until then.
- Tests: axe 0 on 27 pages, 0 broken links, no overflow at 1440/834/390, Lighthouse mobile home IT 97/100/100/100, EN 98/100/100/100, CLS 0.
