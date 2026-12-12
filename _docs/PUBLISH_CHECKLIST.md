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
- [x] Formspree account (Shaya) + form `xgayajak` → info@shaya-tech.com; archive OFF, Formshield ON, CAPTCHA OFF (C, 2026-12-12)
- [ ] DPA: Formspree states GDPR compliance with SCCs as processor (formspree.io/security), but no signable DPA is published and the privacy policy dates from 2022. Request a DPA from team@formspree.io before go-live, or switch to Tally (EU, DPA included in its Terms) (S)
- [x] `formspree_id` set and privacy notice updated (archive off; technical logs) (C)
- [x] Real test 2026-12-12 15:14 UTC: IT + EN test submissions delivered to the Aruba Inbox (uids 762, 763), all fields correct (C). The Reply-To header was not visible through the read-only IMAP tool; check it on the first real reply.
- [x] Spam: Formshield (ML) + `_gotcha` honeypot + client-side honeypot; no CAPTCHA (no Google cookies) (C)
- [x] Error path tested (simulated 422 → error message with direct email) (C)

## Search and analytics (free, cookieless)
- [x] Search Console: the existing **Domain** property `shaya-tech.com` is unverified (it needs a DNS TXT record, which is out of scope). A URL-prefix property `https://shaya-tech.com/` was prepared; the verification file `google28870a24a1484ed4.html` is in this PR (C)
- [ ] After go-live: press Verify, submit sitemap.xml, inspect home IT/EN (C)
- [x] Cloudflare Web Analytics: site added in Shaya's account (JS snippet, no DNS change); beacon in all pages; privacy notice lists Cloudflare and "no cookies" (C)

## Technical QA (re-run after any change: `qa.py` in ops repo notes)
- [x] 9 pages × 3 viewports: no overflow, no JS errors
- [x] axe-core WCAG 2 A/AA + best practices: 0 violations
- [x] Internal links/anchors, canonical, hreflang reciprocity, language switch, mobile menu
- [x] Meta titles 10–65 chars, descriptions 50–165 chars, one h1 per page, OG image
- [x] Performance (local, 2026-12-12): home is about 105 KB; first contentful paint under 150 ms; the only external request is the Cloudflare beacon
- [x] Security: HTTPS (GitHub Pages), no third-party scripts except the Cloudflare beacon, no cookies, no inline secrets; form posts only to formspree.io

## Go-live (only after explicit approval)
- [ ] Merge PR #2 → GitHub Pages builds main (C, after S approval)
- [ ] Verify live https://shaya-tech.com and /en/ on desktop and mobile; real form submission; sitemap in Search Console (C)
- [ ] Rollback plan: revert the merge commit on main (Pages rebuilds in about 1 minute) (C)

## Launch decision (Shaya, 2026-12-12 16:26)
- Launch authorized. The Formspree DPA and the commercialista's answers are no longer launch blockers.
- Formspree is temporarily disabled (`formspree_id` empty): the form opens the visitor's mail app, and the privacy notice describes that path. The form `xgayajak` stays in the account, unused.
- The referral-fee sentence is removed from the site until the commercialista confirms; partner wording describes roles only.
- Cloudflare Web Analytics stays enabled (cookieless).
