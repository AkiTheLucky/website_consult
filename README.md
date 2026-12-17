# Dr. Naser Consulting — website mock (draft)

A **static preview website** for the independent pharmacovigilance consultancy
of Dr. med. Belal Naser. It shows the same content in **three design
variants** (German + English) so one can be chosen before the real site goes
live.

> **Status: draft.** The site is marked `noindex` / `nofollow`, disallowed in
> `robots.txt` and carries a small "Entwurf · Vorschau" badge on every page.
> Contact details and legal pages are placeholders.

## URLs

| Page | URL |
| --- | --- |
| Variant chooser (DE) | `/website_consult/` |
| Variant chooser (EN) | `/website_consult/en/` |
| V1 Klassisch-seriös | `/website_consult/v1/` · EN: `/website_consult/v1/en/` |
| V2 Modern-minimal | `/website_consult/v2/` · EN: `/website_consult/v2/en/` |
| V3 Persönlich/warm | `/website_consult/v3/` · EN: `/website_consult/v3/en/` |
| Impressum / Datenschutz (Draft) | `/website_consult/impressum.html` · `/website_consult/datenschutz.html` |
| Imprint / Privacy (Draft) | `/website_consult/en/imprint.html` · `/website_consult/en/privacy.html` |

All asset paths are **relative**, so the same files work on GitHub Pages
under `/website_consult/`, on a real domain at the root, or opened locally.

## What is in each variant

The copy is shared and shown identically; only layout, typography and colour
change. V2 (Modern-minimal) additionally includes the selected-publications
section (currently V2 only).

| | V1 Klassisch-seriös | V2 Modern-minimal | V3 Persönlich/warm |
| --- | --- | --- | --- |
| Mood | Navy / paper / gold, quiet and established | Near-black / white / teal, large display type, full-bleed hero | Cream / deep green / terracotta, rounded cards, arched photo |
| Type | Newsreader + Inter | Inter only | Fraunces + Inter |
| Services | Numbered 2-column list | 01–08 hairline grid | Rounded cards |
| Hero image | Wide lab photo band below the text | Full-bleed lab photo behind the text | Handshake photo, arched frame |
| Second photo | Handshake in the contact section | Handshake in the approach section | Lab photo in the about section |
| Extras | – | Selected publications | – |

## Editing the site

Everything is generated from two small Python files (standard library only,
no third-party packages):

- `tools/content.py` — all copy (German + English) and contact data
  (email, phone, LinkedIn, location).
- `tools/build.py` — page templates for the three variants, the variant
  chooser, the legal placeholder pages, and the file paths.

After editing, rebuild all HTML files (12 pages):

```bash
python3 tools/build.py
```

The generated HTML files are committed alongside the sources, so deployment
needs **no build step**: GitHub Pages simply serves the repository.

Do not edit the generated `*.html` files by hand — change `tools/` and
re-run the build.

```
index.html, en/                  variant chooser
v1/, v2/, v3/ (+ en/)            the three variants
impressum.html, datenschutz.html legal placeholders (DE)
en/imprint.html, en/privacy.html legal placeholders (EN)
assets/css/                      base.css + one stylesheet per variant
assets/fonts/                    self-hosted WOFF2 (Inter, Newsreader, Fraunces, Poppins)
assets/img/logo/                 logo mark / lockup / favicons
assets/img/photos/               lab + handshake photos (WebP, 3 sizes)
assets/img/og-card.png           social share image (1200×630)
robots.txt, .nojekyll            keep search engines out; serve files as-is
CREDITS.md                       photo, font and logo sources + licences
```

## Rebuilding the logo / photos (only if needed)

The transparent logo variants were produced from the supplied JPEG with

```bash
PYTHONPATH=/path/to/pillow/numpy/scipy python3 tools/make-logo.py
```

Pillow, numpy and scipy are only needed for that one-off step, not for
building the site.

## Before going live (TODO)

- [ ] Pick a variant and remove the other two + the chooser page.
- [ ] Register the real domain (the brand name assumes `dr-naser-consulting.de`
      — not yet registered) and move to EU hosting (e.g. Hostworld.de).
- [ ] Real street address, working email address, real phone number.
- [ ] Complete the Impressum: Berufsbezeichnung, zuständige Kammer,
      berufsrechtliche Regelungen, USt-IdNr. (if any), dispute resolution note.
- [ ] Write the real Datenschutzerklärung for the final host.
- [ ] Remove the draft badge, `noindex` meta, `robots.txt` disallow and the
      "Entwurf" notices on legal pages; update `BASE_URL` in
      `tools/content.py` (used for canonical/OG/hreflang URLs) and rebuild.
- [ ] Verify the positioning claim "über 25 Jahre Erfahrung", the BAH committee
      names/years and the selected publication citations against the final CV.
- [ ] Optional: real portrait / office photos, testimonials or reference
      projects (only with permission), original vector logo.

## Credits

See [CREDITS.md](CREDITS.md). Stock photos: Pexels (MART PRODUCTION) and Burst
(Sarah Pflug). Fonts: Inter, Newsreader, Fraunces, Poppins (all SIL OFL 1.1).
