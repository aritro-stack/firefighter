# Site spec — look, feel and structure

## Direction
Old-school, classy, long-established firm. Real photography only — no illustrations or cartoons. References: marchtee.com, aristobrat.in, Apple product pages (motion), Foster + Partners and Studio Lotus (architecture-firm restraint).

## Colours (taken from the logo)
| Name | Hex | Use |
|---|---|---|
| Paper | `#FAF9F6` | Main background |
| Paper 2 | `#F1EEE8` | Alternate light sections |
| Ink | `#121212` | Headlines |
| Body | `#3A3631` | Body text |
| Muted | `#736C62` | Captions, labels |
| Logo red | `#B00000` | Labels, numbers, main buttons |
| Logo orange | `#E04000` | Gradient rule with red, glows |
| Forest (logo green) | `#0F2A19` | Top strip, dark sections, footer |
| Charcoal | `#14110F` | Numbers band, clients band |
| Cream | `#F3E9CF` | Text on dark |
| Peach | `#F0A27A` | Labels on dark |

The orange→red 3 px line (from the letterhead) separates the top strip from the header and the CTA from the footer.

## Type
- Display: **Cormorant Garamond** 500 (headlines 40–112 px, tight leading)
- Body and UI: **Jost** 400/500 (body 16–18 px; labels 11–12 px, uppercase, wide letter-spacing)
- Numbers use lining figures.

## Texture (no flat colour blocks)
- Light sections: faint topographic contour lines (`assets/textures/topo-dark.png`) + a soft warm glow.
- Dark sections: light contour lines (`topo-light.png`) + ember glow from below + paper grain (`grain.png`).
- Transitions between light and dark sections are **mountain-ridge silhouettes** (two layers: distant ridge, near ridge) — the Darjeeling hills, drawn in code.
- Photos have 22–28 px rounded corners and a soft shadow.

## Motion
Rule: **once a section comes into view, its animation plays by itself** — it does not depend on continued scrolling.
- Hero: slow zoom-out of the photo; headline lines rise in one after another.
- Text and cards: rise and fade in when they enter the screen, staggered.
- Photos: uncover from the bottom and settle.
- Big statement: words light up one after another.
- Numbers: count up (150+, 9, 12).
- Emblem ring: turns slowly, continuously.
- Services (home): photo on the left stays in place and cross-fades to match the service being read.
- Projects: a sideways row you can move with arrow buttons, trackpad or swipe.
- Hover: buttons lift, cards rise, images zoom slightly, links get a red underline.
- Everything switches off for visitors who have "reduce motion" turned on.

## Pages
1. **Home** — hero · client marquee · emblem + statement · numbers · what we do (8) · projects row · 12 sectors · client quotes · why Firefighter · how we work (6 steps, one row) · built for industry / rooted in the hills · where we work (9 states) · site survey CTA · footer
2. **Services** — hero · intro + standards · 8 services with photo and scope list · FAQ (6) · CTA
3. **Sectors** — hero · intro · 12 sectors with photo, description and our work · projects row · CTA
4. **Projects** — hero · filter chips · 9 project cards · letters of appreciation (4) · client wall · CTA
5. **Our Story** — hero · emblem + intro · timeline 1998–today · why the hills · how we work · leadership · on the record · CTA
6. **Contact** — hero · enquiry form · office card (maps, WhatsApp) · footer

## Shared parts
- Top strip (forest): formerly-name line, since 1998, phone, email
- Sticky header: full logo, menu, red "Request a Survey" button
- Footer (forest, textured): emblem, company name + formerly line, office, phones, email, menu. **No CIN on the website.**

## Build and hosting (planned)
Static HTML/CSS/JS. Code in GitHub (aritro-stack). Free hosting on Cloudflare Pages or GitHub Pages. Domain stays on GoDaddy; only DNS points to the host. Enquiry form → info@firefighter.co.in through a free form service.
