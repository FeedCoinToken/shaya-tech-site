# Shaya-Tech — DESIGN.md (Website 3.0 "Night route", Dec 2026)
Format follows the Awesome DESIGN.md collection (overview, colours, type, layout, depth, motion, components). No brand system copied; principles taken from the Linear and x.ai files (surface ladder instead of heavy shadows, display at regular/medium weight with tight negative tracking, hairline borders, restraint) and from Taste Skill layout-v4 (one section per screen, hero exactly one screen, one motion per hero, display weight 500 for tech, never 700/800, max two families).

## Overview
Technology & global-business brand from Italy. The logo's S-route (a path from a square base to an amber node) becomes the page's spatial idea: a luminous 3D route through dark space that connects five practices. Dark "night" canvas for brand moments (hero, practices, AI lab, partnerships, markets, contact); cool paper for working sections (prices, samples, tools, founder, insights) so reading stays easy.

## Colours
| Token | Hex | Role |
|---|---|---|
| night-0 | #070D18 | canvas (brand-tinted near-black) |
| night-1 | #0C1524 | surface 1 |
| night-2 | #111D30 | surface 2 |
| night-3 | #1A2840 | surface 3, hairlines |
| ink-on-dark | #EEF2F7 / #A9B6C8 | text / secondary |
| route | #2FBFAE | luminous teal on dark (logo teal #0B7A6E on light) |
| node | #F0C23B | the single highlight (logo amber #E9B92E) |
| paper | #F3F5F4 | light canvas |
| ink | #0B1422 / #3A4A5E / #5C6B7E | text on light |

## Type
- Display: Bricolage Grotesque variable (OFL, self-hosted), weight 500, opsz auto, tracking −0.045em at 96px+, −0.03em at 40px.
- Text: Figtree 400/500. Labels 13px sentence case. Max two files (78 KB + 20 KB).
- Scale (1440/390): h1 132/48 · h2 64/34 · h3 28/22 · lead 21/18 · body 17/16.

## Layout
- 12-column wrap 1280px, gutters clamp(20px,4vw,40px). Hero = exactly one screen; other sections one or two screens with ~25vh breathing room.
- Hero: full-bleed 3D canvas layer; oversized h1 on two lines with one live word (the five practices), lead + two buttons on the h1's foot row; docked strip of the five practice stations (desktop only).
- Practices: sticky stage (lit 3D-tilted art) + five scrolling chapters.

## Depth & light
Surface ladder + hairlines; light comes only from the route (teal glow) and the node (amber). No gradient washes on cards, no drop shadows on dark.

## Motion
One orchestrated moment per section: route camera in the hero (pointer + scroll), live word (two rounds then rest), scroll-lit statement, sticky chapter swap, pipeline pulse, filter transitions, pointer tilt on the stage. All stop under prefers-reduced-motion; canvas pauses off-screen.
