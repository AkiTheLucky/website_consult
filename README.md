# Dr. Naser Consulting — website

Static website for the independent pharmacovigilance consultancy of
Dr. med. Belal Naser, German at the root and English under `/en/`. The
repository root is the web root, so it can be pulled and served directly via
**Plesk Git** (no build step needed).

> Search indexing is enabled. Review the legal checklist before deployment.

## URLs

| Page | URL |
| --- | --- |
| Home (DE) | `/` |
| Home (EN) | `/en/` |
| Impressum / Datenschutz (DE) | `/impressum.html` · `/datenschutz.html` |
| Imprint / Privacy (EN) | `/en/imprint.html` · `/en/privacy.html` |

All asset paths are **relative**, so the same files work in a Plesk
document root, on GitHub Pages, or opened locally.

## Editing the site

Everything is generated from two small Python files (standard library only,
no third-party packages):

- `tools/content.py` — all copy (German + English), publications and contact
  data (email, LinkedIn, imprint address).
- `tools/build.py` — page templates and legal copy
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
impressum.html, datenschutz.html legal pages (DE)
en/imprint.html, en/privacy.html legal pages (EN)
assets/css/                    base.css + v2.css + legal.css
assets/fonts/                  self-hosted WOFF2 (Inter, Poppins)
assets/img/logo/               logo mark / lockup / favicons
assets/img/photos/             lab + desk + Heidelberg photos (WebP, 3 sizes)
assets/img/og-card.png         social share image (1200×630)
robots.txt                     crawler rules
tools/                         generator scripts (not needed at runtime)
CREDITS.md                     photo, font and logo sources + licences
```

## Plesk Git deployment

Point Plesk's Git integration at this repository (`main` branch) and use the
repository root as the document root. Pulling updates is enough; Plesk serves
`index.html`, `en/` and the assets directly.

`BASE_URL` in `tools/content.py` is set to `https://www.dr-naser-consulting.de`.

## Before going live (TODO)

- [ ] Check professional disclosures and a second direct contact channel
      under § 5 DDG.
- [ ] Check hosting data processing agreement, logging and retention settings
      against the privacy policy.
- [ ] Verify the positioning claim "über 25 Jahre Erfahrung", the BAH committee
      names/years and the selected publication citations against the final CV.
- [ ] Optional: real portrait / office photos, testimonials or reference
      projects (only with permission), original vector logo.

## Credits

See [CREDITS.md](CREDITS.md). Stock photos: Pexels (MART PRODUCTION, Kampus
Production); Heidelberg photo supplied by the client. Fonts: Inter, Poppins
(both SIL OFL 1.1).
