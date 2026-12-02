# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Static marketing site for Công ty Cơ Điện REAL (brand "Real M&E"), an MEPF (mechanical, electrical, plumbing, fire) contractor. Content and UI text are in Vietnamese. No framework, no package manager, no build toolchain beyond one Python script. Not a git repository.

Read `PRODUCT.md` (scope, audiences, hard content rules, open decisions) and `DESIGN.md` (tokens, components, motion, do/don't) before changing content or visuals. Both are authoritative and record decisions the owner made.

## Commands

```sh
python tools/build.py                          # regenerate all 11 pages in site/ (pure Python 3, no deps)
python -m http.server 8765 --directory site    # serve locally; needed because site.js navigates via fetch()
python tools/check.py                          # duplicate-text + page-height check (run from repo root, server must be on :8765)
```

`tools/check.py` needs `playwright` and hardcodes `executable_path='/usr/bin/google-chrome'` (Linux). On this Windows machine, change or drop that argument before running it. Its output flags pages under 5 screens tall with `!` and horizontal overflow with `tràn`.

## Architecture

- **`tools/build.py` is the source of truth for every `site/*.html` file.** Never hand-edit the generated HTML; edit `build.py` and rebuild, or the change is lost on the next build. Header (`header()`), footer (`footer()`), the consult form (`rfq()`) and the HTML shell (`page()`) are shared there.
  - One function per page, all called from `__main__`: `home`, `about`, `fields`, `policy`, `civil`, `industrial`, `knowledge`, `video`, `projects`, `news`, `consult`.
  - Content lives in module-level data: `NAV`, `SYS` (the four M/E/P/F systems), `LIFE`, `PROJ` (projects), `ARTS` (articles), `STATS`, contact constants (`PHONE`, `MAIL`, `ADDR`, `MST`).
  - Section helpers (`sec`, `shead`, `vals`, `ticks`, `defs`, `steps`, `faq`, `table`, `cols`, `prose`, …) compose page bodies.
  - Illustrations are isometric SVGs drawn in code (`box`, `ln`, `svg`, `ICON`, `scene`, `building`, `TUYEN`); there are no photos except project images hotlinked from the old site via `OLD`.
  - Some names (`PROJ`, `ARTS`, `ph`) are defined twice in the file; the later definition is the one in effect.
- **`site/assets/css/site.css`**: single stylesheet; CSS custom properties in `:root` mirror the tokens in `DESIGN.md`. `fonts.css` + `assets/fonts/` self-host Be Vietnam Pro (weights 200–600).
- **`site/assets/js/site.js`**: single IIFE. Lenis smooth scroll, header hide/show, parallax (`data-par`), scroll-drawn lines (`data-draw`), pinned horizontal project strip, lifecycle progress, client-side page swaps (fetch + `history.pushState`, re-initialising per page), and form validation. The consult form does not submit anywhere: it validates, then shows the composed text with a `mailto:` link. All motion is disabled under `prefers-reduced-motion`. Under 900px the pinned/horizontal effects fall back to normal layout.

## Content rules that are easy to break

- Never invent facts: years in business, project counts, client names, certifications, figures, testimonials, photos, contact details. Missing material stays as a labeled empty placeholder.
- No retail elements anywhere (prices, cart, promotions, product links). The menu structure in `PRODUCT.md` is fixed.
- Every page must scroll at least 4 screens, and no text block or long sentence may be duplicated across pages; `tools/check.py` checks both.
- Headings are never all-caps; frosted glass only on dark sections; primary button on dark is white pill with dark text, accent color is never a button fill.
