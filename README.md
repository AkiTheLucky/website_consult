# Dr. Naser Consulting — website (V2 Modern-minimal, draft)

Static preview website for the independent pharmacovigilance consultancy of
Dr. med. Belal Naser, German at the root and English under `/en/`. The
repository root is the web root, so it can be pulled and served directly via
**Plesk Git** (no build step needed).

> **Status: draft.** The site is marked `noindex` / `nofollow`, disallowed in
> `robots.txt` and carries a small "Entwurf · Vorschau" badge on every page.
> Contact details and legal pages are placeholders.

## URLs

| Page | URL |
| --- | --- |
| Home (DE) | `/` |
| Home (EN) | `/en/` |
| Impressum / Datenschutz (DE, draft) | `/impressum.html` · `/datenschutz.html` |
| Imprint / Privacy (EN, draft) | `/en/imprint.html` · `/en/privacy.html` |

All asset paths are **relative**, so the same files work in a Plesk
document root, on GitHub Pages, or opened locally.

## Editing the site

Everything is generated from two small Python files (standard library only,
no third-party packages):

- `tools/content.py` — all copy (German + English), publications and contact
  data (email, phone, LinkedIn, location).
- `tools/build.py` — page templates (V2 Modern-minimal, legal placeholders)
  and file paths.

After editing, rebuild all HTML files (6 pages):

```bash
python3 tools/build.py
```

The generated HTML files are committed alongside the sources, so deployment
needs **no build step**: Plesk (or GitHub Pages) simply serves the repository.

Do not edit the generated `*.html` files by hand — change `tools/` and
re-run the build.

```
index.html, en/index.html      V2 home pages (DE / EN)
impressum.html, datenschutz.html legal placeholders (DE)
en/imprint.html, en/privacy.html legal placeholders (EN)
assets/css/                    base.css + v2.css + legal.css
assets/fonts/                  self-hosted WOFF2 (Inter, Poppins)
assets/img/logo/               logo mark / lockup / favicons
assets/img/photos/             lab + handshake photos (WebP, 3 sizes)
assets/img/og-card.png         social share image (1200×630)
robots.txt                     keep search engines out while in preview
tools/                         generator scripts (not needed at runtime)
CREDITS.md                     photo, font and logo sources + licences
```

## Plesk Git deployment

Point Plesk's Git integration at this repository (`main` branch) and use the
repository root as the document root. Pulling updates is enough; Plesk serves
`index.html`, `en/` and the assets directly.

Before the live domain is used, set `BASE_URL` in `tools/content.py` to the
final URL (used for `og:url`, `og:image` and `hreflang` links) and rebuild.

## Before going live (TODO)

- [ ] Set `BASE_URL` in `tools/content.py` to the final domain and rebuild.
- [ ] Real street address, working email address, real phone number.
- [ ] Complete the Impressum: Berufsbezeichnung, zuständige Kammer,
      berufsrechtliche Regelungen, USt-IdNr. (if any), dispute resolution note.
- [ ] Write the real Datenschutzerklärung for the final host.
- [ ] Remove the draft badge, `noindex` meta, `robots.txt` disallow and the
      "Entwurf" notices on legal pages; rebuild.
- [ ] Verify the positioning claim "über 25 Jahre Erfahrung", the BAH committee
      names/years and the selected publication citations against the final CV.
- [ ] Optional: real portrait / office photos, testimonials or reference
      projects (only with permission), original vector logo.

## Credits

See [CREDITS.md](CREDITS.md). Stock photos: Pexels (MART PRODUCTION) and Burst
(Sarah Pflug). Fonts: Inter, Poppins (both SIL OFL 1.1).
