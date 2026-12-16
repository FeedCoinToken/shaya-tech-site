# Shaya-Tech — DESIGN.md (Website 2.0, Dec 2026)

## Brief
- Subject: an independent industrial consultancy run by a mechanical engineer with 8 years in quality control, inspection, mechanical design and production management (2016–2023).
- Audience: purchasing, quality and export managers at manufacturing SMEs in Italy and Europe; buyers in the Gulf and Turkey looking for Italian suppliers.
- Job of the site: make a buyer trust the method in 30 seconds, show the real deliverable, and turn the visit into a written request (RFQ / project description).
- What is sold: S1–S7 at the approved starting prices, plus introductions under written commission agreements. Nothing else.

## Research notes (principles, nothing copied)
- Siemens, ABB, Bosch Rexroth: navigation by the buyer's task, specifications stated plainly, one strong brand colour, product and application first, a persistent "contact" route.
- Apple: one idea per screen, typography carries hierarchy, generous space, the object itself is the hero.
- Linear: precise detail, crisp 1px structure, restrained motion that explains state, the product UI shown live.
- Common thread: show the real artefact, say exactly what is delivered, keep one primary action visible.

## Three directions considered
1. **Drawing sheet (chosen).** The language of a technical drawing and an inspection report: cool paper, navy ink, measured values, revision marks, tolerance callouts. The hero is a live supplier-evaluation sheet that fills in once. Proof is the deliverable itself. Fits the founder's real QC background and every service.
2. **Corridor map.** A dark map with routes Italy → Europe, Gulf, Turkey and animated flows. Strong for international development but says little about quality, risks looking like logistics or a generic "global" template, and needs heavier graphics.
3. **Lab bench.** A dark graphite interface with instrument readouts. Feels technical, but dark-plus-bright-accent is a common generated look and is less readable for long service pages.
Review against the brief: direction 1 is the only one whose signature element (the evaluation sheet) is also the product. The map survives as a small markets diagram; the dark ground survives only in the footer band.

## Colour (cool, not cream; brand green and node amber kept from the logo)
| Token | Hex | Use |
|---|---|---|
| paper | #F2F4F5 | page ground |
| sheet | #FFFFFF | documents, cards, form |
| ink | #10233F | headings, body text, primary buttons |
| steel | #52627A | secondary text (AA on paper and sheet) |
| rule | #D3DAE0 | 1px structure, table lines |
| signal | #0B7A6E | links, actions, "in tolerance" |
| node | #E9B92E | the one highlight: callouts, focus ring, "check" |
| flag | #B4441C | "out of tolerance" in sample reports only (always with an icon/word, never colour alone) |
| night | #0D1B30 | footer and one contrast band |

## Type
- One family: **Archivo** variable (OFL, self-hosted, width 62–125, weight 100–900). Contrast by width, not by a second face.
- Display: width 118, weight 620, tracking −0.022em, `text-wrap: balance`. Body: width 100, weight 420, 17px/1.62. Data: `tabular-nums`, width 92.
- Scale (px, clamp between mobile and desktop): 13 · 15 · 17 · 20 · 24 · 30 · 40 · 52 · 72.
- Sentence case everywhere. No all-caps labels, no monospace labels, no arrow glyphs in button text.
- Line length ≤ 72ch for body; serif-free.

## Layout and spacing
- 12-column grid, max 1240px, 24px gutter, side margin clamp(20px, 5vw, 64px). Left aligned.
- Spacing scale (px): 4 · 8 · 12 · 16 · 24 · 32 · 48 · 72 · 112. Sections: 112 desktop, 72 mobile.
- Radii: 2px on tables and inputs (drawing feel), 10px on cards and the sheet, 999px only on small status pills. Nested radii child ≤ parent.
- Structure by 1px rules; shadows only on the hero sheet (ambient + direct, tinted navy).

## Components
- Header: logo, 4 links, language switch, one primary button. Sticky, translucent paper, 1px rule on scroll.
- Buttons: primary (ink fill), secondary (1px ink outline). Hover: background steps darker; active: 1px press. Focus: 3px node ring.
- Evaluation sheet (hero): title block (document, revision, scope), 3 supplier rows × 5 checks, values appear once on load, a summary line. Labelled as an illustrative example.
- Service rows: name, one-line outcome, delivery time and starting price aligned in tabular columns; industrial services first (S3, S7, S2, S4), digital services second (S1, S5, S6).
- Sample outputs: tabs (real `<button role="tab">`, URL hash) showing the S3 shortlist, the S7 report, the S2 comparison and the S4 distributor list, each marked "invented data".
- Free tool: quote comparison — up to 3 quotes, the checklist of rows a buyer must compare, gaps highlighted, printable. Runs in the browser; nothing is sent.
- Timeline: real roles and years, no employer names.
- Markets: Italy, Europe, Gulf, Turkey as a small route diagram with words, not a map illustration.
- Contact: the existing form (mailto until Formspree's DPA is settled), plus email, phone, LinkedIn.

## Imagery
- No stock imagery until licensed photos are available locally (photo hosts are not reachable from the build environment). Visuals are the real artefacts: report excerpts, comparison tables, drawing details drawn in SVG.
- Later: real photographs of Shaya (portrait, inspection tools) supplied by Shaya; licensed Commons/Unsplash industrial photos self-hosted with one credit line in the footer.

## Motion
- One orchestrated moment: the hero sheet fills its values (≈1.6 s) once.
- Hover: linked cards lift 2px, underlines draw, buttons step. Tabs cross-fade 160ms.
- Only `transform` and `opacity`; no `transition: all`; all motion off under `prefers-reduced-motion`.

## Standards
- Vercel Web Interface Guidelines and WCAG 2.2 AA: skip link, visible focus, hit targets ≥ 44px on mobile, labels on every input, `aria-live` for form status, `font-size ≥ 16px` on mobile inputs, no zoom lock.
- Performance: no framework, one CSS, one small JS, one font file preloaded; images with width/height; Lighthouse ≥ 95 on all four categories.
- SEO: every existing URL kept, canonical + hreflang, JSON-LD (ProfessionalService, Service, FAQPage, Article, BreadcrumbList), sitemap regenerated.
- Truth: no invented clients, partners, certificates, results or reviews; sample data always labelled as invented; prices and legal limits exactly as approved.
