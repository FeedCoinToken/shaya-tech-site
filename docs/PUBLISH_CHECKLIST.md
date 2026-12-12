# Publication checklist — shaya-tech.com redesign (PR #2)

Status key: [x] done · [ ] open · (S) needs Shaya · (C) Claude

## Content and legal
- [x] Crypto services, unverified figures, testimonial and old portfolio removed (C)
- [x] Services split: direct vs independent partners; referral fee stated as a fact, no promised process (C)
- [x] Phone +39 351 558 1732 approved for display (S, 2026-12-12)
- [x] Visual identity approved (S, 2026-12-12)
- [x] Partita IVA in the footer of every page (C)
- [ ] Commercialista answers: professional address (D.Lgs. 70/2003), referral fees vs ATECO 74.90.99 and the forfettario regime, other mandatory information (S)
- [ ] Final approval of the IT/EN texts (S)

## Contact form (Formspree)
- [ ] Shaya creates a free Formspree account and a form that delivers to info@shaya-tech.com (S)
- [ ] Check Formspree's DPA availability and terms in the account; confirm the data processing note in the privacy notice (S/C)
- [ ] Set `formspree_id` in build.py, rebuild, push to PR #2 (C)
- [ ] Real test: one submission → delivery checked in Aruba (IMAP) → reply-to = sender's email (C)
- [ ] Spam: Formspree's default filter + `_gotcha` honeypot + client-side honeypot. No reCAPTCHA, to avoid Google cookies (C)
- [x] Error path tested (simulated 422 → error message with direct email) (C)

## Search and analytics (free, cookieless)
- [ ] Google Search Console: Shaya adds the property "https://shaya-tech.com" (URL prefix) and chooses the "HTML tag" method; Claude puts the code in `gsc_verification`, then submits sitemap.xml after go-live (S/C)
- [ ] Cloudflare Web Analytics (optional): Shaya creates a free account and adds the site **without** changing DNS (JS beacon); Claude sets `cf_analytics_token`; the privacy notice then switches to the analytics text automatically (S/C)

## Technical QA (re-run after any change: `qa.py` in ops repo notes)
- [x] 9 pages × 3 viewports: no overflow, no JS errors
- [x] axe-core WCAG 2 A/AA + best practices: 0 violations
- [x] Internal links/anchors, canonical, hreflang reciprocity, language switch, mobile menu
- [x] Meta titles 10–65 chars, descriptions 50–165 chars, one h1 per page, OG image

## Go-live (only after explicit approval)
- [ ] Merge PR #2 → GitHub Pages builds main (C, after S approval)
- [ ] Verify live https://shaya-tech.com and /en/ on desktop and mobile; real form submission; sitemap in Search Console (C)
- [ ] Rollback plan: revert the merge commit on main (Pages rebuilds in about 1 minute) (C)
