# Website 2.0 — QA report (16 Dec 2026, branch redesign/website-2.0)

Rollback: branch `rollback/pre-website-2.0` = current live `main` (db541be). Live site untouched; no DNS/domain change; Formspree still off (mailto).

## Tools (vetted, nothing installed globally, no accounts or secrets)
- Anthropic frontend-design skill: used (already available).
- Taste Skill (Leonxlnx/taste-skill, MIT): read as reference only; its scripts (Node, live photo fetching) not run.
- Vercel Web Interface Guidelines (vercel-labs, MIT): used as the audit checklist.
- Awesome DESIGN.md (VoltAgent): format reference only; no brand system copied.
- Screenshot to Code: not used (needs third-party AI API keys and a server; nothing to convert).
- Playwright: existing Python Playwright + system Chrome used for screenshots and tests (Playwright CLI not needed). axe-core and Lighthouse via npm in a scratch folder.

## Results
| Check | Result |
|---|---|
| URL parity | Same 31 files/URLs as before (diff empty); sitemap, canonical, hreflang kept |
| Internal links + anchors | 65 checked, 0 broken |
| JS errors | 0 |
| Accessibility (axe, WCAG 2.1 AA + best practice, 29 pages) | 0 violations after 2 fixes (heading order, focusable scroll region) |
| Lighthouse mobile, home IT | Performance 99, Accessibility 100, Best practices 100, SEO 100; LCP 2.0 s, CLS 0, TBT 10 ms |
| Lighthouse mobile, EN service page | 100 / 100 / 100 / 100; LCP 1.9 s, CLS 0 |
| Viewports | 1440, 1100, 390: no horizontal overflow (fixed on service pages) |
| Interactions | Mobile menu open/close; tabs by click and arrow keys with URL hash; quote tool updates live; form focuses the first invalid field and hands over to the mail app |
| Content truth | Prices, times and legal text unchanged; sample data labelled "invented"; no clients, partners, certificates or results claimed |

## Known limits / next steps
- No photographs yet (stock hosts blocked in the build environment). Best next asset: real photos of Shaya and of inspection work.
- Print button disabled inside the claude.ai preview frame (works on the real site).
- Release = merge `redesign/website-2.0` into `main` after Shaya's approval; rollback = reset `main` to `rollback/pre-website-2.0`.
