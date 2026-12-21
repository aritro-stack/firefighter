# Firefighter Website — project folder

Website for **Firefighter Automation Pvt. Ltd.** (formerly Torrential Ceaseflame Pvt. Ltd.), to go live on **firefighter.co.in**.

This folder is the single source of truth. The design canvas in Claude is the working copy; everything here is kept in step with it.

## What is where

| Folder | Holds |
|---|---|
| `docs/` | How the site is built and why: design rules, page plan, content and its sources, change log, open items |
| `pages/` | The current pages (Home, Services, Sectors, Projects, Our Story, Contact) as design-canvas files |
| `source/` | `build_site.py` — writes every canvas page; `export_static.py` — turns them into the plain website in `site/`; `blob-map.json` — canvas image ids → asset files; `canvas.json` — canvas layout |
| `site/` | The plain HTML website (what gets hosted). Rebuild with `python3 source/export_static.py` |
| `assets/photos/` | Every photo used on the site (stand-ins until real site photos arrive) — see `CREDITS.md` |
| `assets/textures/` | Topographic contour textures and paper grain |
| `assets/logo/` | The approved logo (soft-yellow emblem, full lockup and emblem only) |
| `backups/` | Every earlier round, one folder per round, so nothing is lost |

## Read first

1. `docs/SITE-SPEC.md` — the look: colours, fonts, spacing, motion, section patterns
2. `docs/CONTENT.md` — every fact on the site, page by page
3. `docs/SOURCES.md` — where each fact came from
4. `docs/TODO.md` — what is still open
5. `docs/CHANGELOG.md` — what changed in each round, and why

## Rules for future changes

- Change `source/build_site.py`, rebuild, then update `docs/CHANGELOG.md`.
- Before a big change, copy the current `pages/` and `build_site.py` into a new `backups/round-N-…` folder.
- Every number and client claim must trace to a line in `docs/SOURCES.md`. No invented figures.
- The logo is never redrawn or recoloured. Use the files in `assets/logo/`.
- The footer must keep "Formerly Torrential Ceaseflame Pvt. Ltd." until Aug 2028 (two years from the name change).

## Live draft
The `site/` folder is published to the `gh-pages` branch and served at https://aritro-stack.github.io/firefighter/ — a public draft. `robots.txt` asks search engines to stay away until launch.

To update: rebuild `site/`, then copy it onto the `gh-pages` branch and push.
