#!/usr/bin/env python3
"""Static site generator for the Dr. Naser Consulting mock.

No third-party dependencies. Reads tools/content.py and writes plain HTML into
the repository root so the output can be deployed as-is (GitHub Pages, or
copied to any web space over FTP).

    python3 tools/build.py
"""
import html
import posixpath
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VARIANTS = ["v1", "v2", "v3"]
LANG_DIR = {"de": "", "en": "en"}


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def page_path(variant: str, lang: str) -> str:
    return f"{variant}/index.html" if lang == "de" else f"{variant}/en/index.html"


def legal_paths(lang: str) -> dict:
    return {
        "impressum": "impressum.html" if lang == "de" else "en/imprint.html",
        "datenschutz": "datenschutz.html" if lang == "de" else "en/privacy.html",
    }


def chooser_path(lang: str) -> str:
    return "index.html" if lang == "de" else "en/index.html"


def root_prefix(path: str) -> str:
    d = posixpath.dirname(path)
    if not d:
        return ""
    return posixpath.relpath(".", d) + "/"


def href(path: str, target: str) -> str:
    return posixpath.relpath(target, posixpath.dirname(path) or ".")


def other_lang(lang: str) -> str:
    return "en" if lang == "de" else "de"


def write(path: str, text: str) -> None:
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


# --------------------------------------------------------------------------- #
# shared fragments
# --------------------------------------------------------------------------- #


def photo(r: str, name: str, sizes: str, alt: str, eager: bool = False) -> str:
    src = f"{r}assets/img/photos/{name}-1200.webp"
    srcset = ", ".join(
        f"{r}assets/img/photos/{name}-{w}.webp {w}w" for w in (800, 1200, 1600)
    )
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" '
        f'width="1600" height="1067" alt="{esc(alt)}" {loading}>'
    )


def header(c: dict, path: str, lang_href: str) -> str:
    nav = "\n      ".join(
        f'<a href="#{c["ids"][key]}">{esc(label)}</a>' for key, label in c["nav"]
    )
    return f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#top" aria-label="{esc(C.BRAND)}">
      <img class="brand-mark" src="{root_prefix(path)}assets/img/logo/logo-mark-128.png" width="128" height="96" alt="">
      <span class="brand-name">{esc(C.BRAND)}</span>
    </a>
    <nav class="site-nav" aria-label="{esc(c["nav_aria"])}">
      {nav}
      <a class="lang-switch" href="{lang_href}" hreflang="{other_lang(c["lang"])}" lang="{other_lang(c["lang"])}" aria-label="{esc(c["lang_aria"])}">{esc(c["lang_label"])}</a>
    </nav>
  </div>
</header>"""


def footer(c: dict, path: str) -> str:
    r = root_prefix(path)
    lp = legal_paths(c["lang"])
    return f"""<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <img src="{r}assets/img/logo/logo-lockup-light-mono.png" width="562" height="492" alt="{esc(C.BRAND)}">
    </div>
    <div class="footer-meta">
      <p>© {C.YEAR} {esc(C.BRAND)}</p>
      <nav aria-label="{esc(c["legal_aria"])}">
        <a href="{href(path, lp["impressum"])}">{esc(c["impressum"])}</a>
        <a href="{href(path, lp["datenschutz"])}">{esc(c["datenschutz"])}</a>
      </nav>
    </div>
  </div>
</footer>"""


def contact_dl(c: dict, include_email: bool = True) -> str:
    labels = c["contact_labels"]
    items = []
    if include_email:
        items.append(
            f'<div><dt>{esc(labels["email"])}</dt>'
            f'<dd><a href="mailto:{C.EMAIL}">{esc(C.EMAIL)}</a></dd></div>'
        )
    items.append(
        f'<div><dt>{esc(labels["phone"])}</dt>'
        f'<dd><a href="{C.PHONE_HREF}">{esc(C.PHONE_DISPLAY)}</a></dd></div>'
    )
    items.append(
        f'<div><dt>{esc(labels["location"])}</dt><dd>{esc(c["location"])}</dd></div>'
    )
    items.append(
        f'<div><dt>{esc(labels["linkedin"])}</dt>'
        f'<dd><a href="{C.LINKEDIN_URL}" target="_blank" rel="noopener noreferrer">{esc(C.LINKEDIN_DISPLAY)}</a></dd></div>'
    )
    return '<dl class="contact-list">' + "".join(items) + "</dl>"


def head(c: dict, path: str, css_files: list, title: str, desc: str, alt_paths: tuple) -> str:
    r = root_prefix(path)
    abs_url = f"{C.BASE_URL}/{path}"
    alt_de = f"{C.BASE_URL}/{alt_paths[0]}"
    alt_en = f"{C.BASE_URL}/{alt_paths[1]}"
    css = "\n".join(f'<link rel="stylesheet" href="{r}assets/css/{f}">' for f in css_files)
    return f"""<!doctype html>
<html lang="{c["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0d2b45">
<link rel="icon" type="image/png" sizes="32x32" href="{r}assets/img/logo/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="{r}assets/img/logo/favicon-48.png">
<link rel="apple-touch-icon" href="{r}assets/img/logo/favicon-180.png">
<link rel="alternate" hreflang="de" href="{alt_de}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(C.BRAND)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{abs_url}">
<meta property="og:image" content="{C.BASE_URL}/assets/img/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{c["og_locale"]}">
<meta property="og:locale:alternate" content="{'en_US' if c["lang"] == "de" else "de_DE"}">
<meta name="twitter:card" content="summary_large_image">
{css}
</head>"""


def document(c: dict, path: str, css_files: list, title: str, desc: str, alt_paths: tuple, body: str) -> str:
    return (
        head(c, path, css_files, title, desc, alt_paths)
        + f'\n<body class="{css_files[-1].replace(".css", "")}">\n'
        + f'<a class="skip-link" href="#main">{esc(c["skip"])}</a>\n'
        + body
        + f'\n<div class="draft-badge" role="note">{esc(c["draft"])}</div>\n'
        + "</body>\n</html>\n"
    )


# --------------------------------------------------------------------------- #
# variant 1 – Klassisch-seriös
# --------------------------------------------------------------------------- #


def body_v1(c: dict, path: str) -> str:
    r = root_prefix(path)
    ids = c["ids"]
    creds = "".join(
        f'<div class="cred"><strong>{esc(a)}</strong><span>{esc(b)}</span></div>'
        for a, b in c["creds"]
    )
    svc = "".join(
        f'<li><span class="svc-num">{i:02d}</span><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>'
        for i, (t, d) in enumerate(c["services"], 1)
    )
    steps = "".join(
        f'<li class="step"><span class="step-num">{i:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>'
        for i, (t, d) in enumerate(c["steps"], 1)
    )
    facts = "".join(f"<li>{esc(x)}</li>" for x in c["about_facts"])
    return f"""<main id="main">
  <section class="hero" id="top">
    <div class="wrap hero-inner">
      <p class="eyebrow">{esc(c["eyebrow"])}</p>
      <h1>{esc(c["h1"])}</h1>
      <p class="lead">{esc(c["lead"])}</p>
      <div class="actions">
        <a class="btn btn-primary" href="mailto:{C.EMAIL}">{esc(c["cta_primary"])}</a>
        <a class="link-arrow" href="#{ids["services"]}">{esc(c["cta_secondary"])}</a>
      </div>
    </div>
    <div class="wrap hero-band">
      {photo(r, "lab", "(min-width: 1120px) 1120px, 92vw", c["img_alt_lab"], eager=True)}
    </div>
  </section>

  <section class="creds" aria-label="{esc(c["creds_aria"])}">
    <div class="wrap creds-grid">{creds}</div>
  </section>

  <section class="section" id="{ids["services"]}" aria-labelledby="{ids["services"]}-h">
    <div class="wrap">
      <p class="eyebrow">{esc(c["services_eyebrow"])}</p>
      <h2 id="{ids["services"]}-h">{esc(c["services_h"])}</h2>
      <p class="section-intro">{esc(c["services_intro"])}</p>
      <ol class="svc-list">{svc}</ol>
    </div>
  </section>

  <section class="section section-alt" id="{ids["approach"]}" aria-labelledby="{ids["approach"]}-h">
    <div class="wrap">
      <p class="eyebrow">{esc(c["approach_eyebrow"])}</p>
      <h2 id="{ids["approach"]}-h">{esc(c["approach_h"])}</h2>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  <section class="section" id="{ids["about"]}" aria-labelledby="{ids["about"]}-h">
    <div class="wrap about-grid">
      <div class="about-head">
        <p class="eyebrow">{esc(c["about_eyebrow"])}</p>
        <h2 id="{ids["about"]}-h">{esc(c["about_h"])}</h2>
      </div>
      <div class="about-body">
        <p>{esc(c["about_p1"])}</p>
        <p>{esc(c["about_p2"])}</p>
        <ul class="facts">{facts}</ul>
      </div>
    </div>
  </section>

  <section class="section section-contact" id="{ids["contact"]}" aria-labelledby="{ids["contact"]}-h">
    <div class="wrap contact-grid">
      <div class="contact-copy">
        <p class="eyebrow">{esc(c["contact_eyebrow"])}</p>
        <h2 id="{ids["contact"]}-h">{esc(c["contact_h"])}</h2>
        <p class="section-intro">{esc(c["contact_text"])}</p>
        {contact_dl(c)}
      </div>
      <figure class="contact-figure">
        {photo(r, "handshake", "(min-width: 860px) 46vw, 92vw", c["img_alt_handshake"])}
      </figure>
    </div>
  </section>
</main>"""


# --------------------------------------------------------------------------- #
# variant 2 – Modern-minimal
# --------------------------------------------------------------------------- #


def body_v2(c: dict, path: str) -> str:
    r = root_prefix(path)
    ids = c["ids"]
    stats = "".join(
        f'<div class="stat"><strong>{esc(a)}</strong><span>{esc(b)}</span></div>'
        for a, b in c["creds"]
    )
    svc = "".join(
        f'<article class="svc"><span class="svc-num">{i:02d}</span>'
        f"<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></article>"
        for i, (t, d) in enumerate(c["services"], 1)
    )
    steps = "".join(
        f'<li class="step"><span class="step-num">{i:02d}</span>'
        f"<div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>"
        for i, (t, d) in enumerate(c["steps"], 1)
    )
    facts = "".join(f"<li>{esc(x)}</li>" for x in c["about_facts"])
    pubs = "".join(
        f'<article class="pub"><span class="pub-year">{esc(p["year"])}</span>'
        f'<div><h3>{esc(p["title"])}</h3><p>{esc(p["meta"])}</p></div></article>'
        for p in c["publications"]
    )
    return f"""<main id="main">
  <section class="hero" id="top">
    <div class="hero-media" aria-hidden="true">
      {photo(r, "lab", "100vw", c["img_alt_lab"], eager=True)}
    </div>
    <div class="wrap hero-inner">
      <p class="eyebrow">{esc(c["eyebrow"])}</p>
      <h1>{esc(c["h1"])}</h1>
      <p class="lead">{esc(c["lead"])}</p>
      <div class="actions">
        <a class="btn btn-primary" href="mailto:{C.EMAIL}">{esc(c["cta_primary"])}</a>
        <a class="link-arrow" href="#{ids["services"]}">{esc(c["cta_secondary"])}</a>
      </div>
    </div>
  </section>

  <section class="stats" aria-label="{esc(c["creds_aria"])}">
    <div class="wrap stats-grid">{stats}</div>
  </section>

  <section class="section" id="{ids["services"]}" aria-labelledby="{ids["services"]}-h">
    <div class="wrap">
      <p class="eyebrow">{esc(c["services_eyebrow"])}</p>
      <h2 id="{ids["services"]}-h">{esc(c["services_h"])}</h2>
      <p class="section-intro">{esc(c["services_intro"])}</p>
      <div class="svc-grid">{svc}</div>
    </div>
  </section>

  <section class="section section-tint" id="{ids["approach"]}" aria-labelledby="{ids["approach"]}-h">
    <div class="wrap approach-grid">
      <div>
        <p class="eyebrow">{esc(c["approach_eyebrow"])}</p>
        <h2 id="{ids["approach"]}-h">{esc(c["approach_h"])}</h2>
        <ol class="steps">{steps}</ol>
      </div>
      <figure class="approach-figure">
        {photo(r, "handshake", "(min-width: 880px) 42vw, 92vw", c["img_alt_handshake"])}
      </figure>
    </div>
  </section>

  <section class="section" id="{ids["about"]}" aria-labelledby="{ids["about"]}-h">
    <div class="wrap about-grid">
      <div class="about-head">
        <p class="eyebrow">{esc(c["about_eyebrow"])}</p>
        <h2 id="{ids["about"]}-h">{esc(c["about_h"])}</h2>
      </div>
      <div class="about-body">
        <p>{esc(c["about_p1"])}</p>
        <p>{esc(c["about_p2"])}</p>
        <ul class="facts">{facts}</ul>
      </div>
    </div>
  </section>

  <section class="section section-tint" id="{ids["publications"]}" aria-labelledby="{ids["publications"]}-h">
    <div class="wrap">
      <p class="eyebrow">{esc(c["publications_eyebrow"])}</p>
      <h2 id="{ids["publications"]}-h">{esc(c["publications_h"])}</h2>
      <p class="section-intro">{esc(c["publications_intro"])}</p>
      <div class="pub-list">{pubs}</div>
    </div>
  </section>

  <section class="section contact" id="{ids["contact"]}" aria-labelledby="{ids["contact"]}-h">
    <div class="wrap contact-grid">
      <div>
        <p class="eyebrow">{esc(c["contact_eyebrow"])}</p>
        <h2 id="{ids["contact"]}-h">{esc(c["contact_h"])}</h2>
        <p class="section-intro">{esc(c["contact_text"])}</p>
        <div class="actions">
          <a class="btn btn-primary" href="mailto:{C.EMAIL}">{esc(C.EMAIL)}</a>
        </div>
      </div>
      {contact_dl(c, include_email=False)}
    </div>
  </section>
</main>"""


# --------------------------------------------------------------------------- #
# variant 3 – Persönlich/warm
# --------------------------------------------------------------------------- #


def body_v3(c: dict, path: str) -> str:
    r = root_prefix(path)
    ids = c["ids"]
    creds = "".join(
        f'<div class="cred"><strong>{esc(a)}</strong><span>{esc(b)}</span></div>'
        for a, b in c["creds"]
    )
    svc = "".join(
        f'<article class="svc"><span class="svc-num">{i:02d}</span>'
        f"<h3>{esc(t)}</h3><p>{esc(d)}</p></article>"
        for i, (t, d) in enumerate(c["services"], 1)
    )
    steps = "".join(
        f'<li class="step"><span class="step-num">{i:02d}</span>'
        f"<h3>{esc(t)}</h3><p>{esc(d)}</p></li>"
        for i, (t, d) in enumerate(c["steps"], 1)
    )
    facts = "".join(f"<li>{esc(x)}</li>" for x in c["about_facts"])
    return f"""<main id="main">
  <section class="hero" id="top">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <p class="eyebrow">{esc(c["eyebrow"])}</p>
        <h1>{esc(c["h1"])}</h1>
        <p class="lead">{esc(c["lead"])}</p>
        <div class="actions">
          <a class="btn btn-primary" href="mailto:{C.EMAIL}">{esc(c["cta_primary"])}</a>
          <a class="link-arrow" href="#{ids["services"]}">{esc(c["cta_secondary"])}</a>
        </div>
      </div>
      <figure class="hero-figure">
        {photo(r, "handshake", "(min-width: 860px) 46vw, 92vw", c["img_alt_handshake"], eager=True)}
      </figure>
    </div>
  </section>

  <section class="creds" aria-label="{esc(c["creds_aria"])}">
    <div class="wrap creds-grid">{creds}</div>
  </section>

  <section class="section" id="{ids["services"]}" aria-labelledby="{ids["services"]}-h">
    <div class="wrap">
      <p class="eyebrow">{esc(c["services_eyebrow"])}</p>
      <h2 id="{ids["services"]}-h">{esc(c["services_h"])}</h2>
      <p class="section-intro">{esc(c["services_intro"])}</p>
      <div class="svc-grid">{svc}</div>
    </div>
  </section>

  <section class="statement">
    <div class="wrap">
      <p>{esc(c["statement"])}</p>
    </div>
  </section>

  <section class="section section-tint" id="{ids["approach"]}" aria-labelledby="{ids["approach"]}-h">
    <div class="wrap">
      <p class="eyebrow">{esc(c["approach_eyebrow"])}</p>
      <h2 id="{ids["approach"]}-h">{esc(c["approach_h"])}</h2>
      <ol class="steps">{steps}</ol>
    </div>
  </section>

  <section class="section" id="{ids["about"]}" aria-labelledby="{ids["about"]}-h">
    <div class="wrap about-grid">
      <figure class="about-figure">
        {photo(r, "lab", "(min-width: 860px) 44vw, 92vw", c["img_alt_lab"])}
      </figure>
      <div class="about-body">
        <p class="eyebrow">{esc(c["about_eyebrow"])}</p>
        <h2 id="{ids["about"]}-h">{esc(c["about_h"])}</h2>
        <p>{esc(c["about_p1"])}</p>
        <p>{esc(c["about_p2"])}</p>
        <ul class="facts">{facts}</ul>
      </div>
    </div>
  </section>

  <section class="section" id="{ids["contact"]}" aria-labelledby="{ids["contact"]}-h">
    <div class="wrap">
      <div class="contact-card">
        <div class="contact-copy">
          <p class="eyebrow">{esc(c["contact_eyebrow"])}</p>
          <h2 id="{ids["contact"]}-h">{esc(c["contact_h"])}</h2>
          <p class="section-intro">{esc(c["contact_text"])}</p>
          <div class="actions">
            <a class="btn btn-primary" href="mailto:{C.EMAIL}">{esc(c["cta_primary"])}</a>
          </div>
        </div>
        {contact_dl(c)}
      </div>
    </div>
  </section>
</main>"""


BODIES = {"v1": body_v1, "v2": body_v2, "v3": body_v3}


def build_variant_pages() -> None:
    for v in VARIANTS:
        for lang in ("de", "en"):
            c = C.CONTENT[lang]
            path = page_path(v, lang)
            other = page_path(v, other_lang(lang))
            body = (
                header(c, path, href(path, other))
                + "\n"
                + BODIES[v](c, path)
                + "\n\n"
                + footer(c, path)
            )
            alt = (page_path(v, "de"), page_path(v, "en"))
            html_doc = document(
                c, path, ["base.css", f"{v}.css"], c["title"], c["desc"], alt, body
            )
            write(path, html_doc)


# --------------------------------------------------------------------------- #
# legal placeholders
# --------------------------------------------------------------------------- #

LEGAL = {
    ("de", "impressum"): {
        "path": "impressum.html",
        "eyebrow": "Entwurf",
        "heading": "Impressum",
        "title": "Impressum (Entwurf) | Dr. Naser Consulting",
        "notice": "Diese Website ist ein Entwurf und noch nicht veröffentlicht. "
        "Die folgenden Angaben sind Platzhalter und müssen vor dem Livegang ergänzt und geprüft werden.",
        "blocks": [
            (
                "Angaben gemäß § 5 DDG",
                [
                    "Dr. med. Belal Naser",
                    "Dr. Naser Consulting",
                    "PLZ und Ort: Dortmund",
                    "Vollständige Anschrift (Straße, Hausnummer, Postleitzahl): <strong>TODO</strong> – wird vor Veröffentlichung ergänzt.",
                    f"E-Mail: {C.EMAIL}",
                    f"Telefon: {C.PHONE_DISPLAY} (Platzhalter)",
                ],
            ),
            (
                "Berufsbezeichnung und berufsrechtliche Regelungen",
                [
                    "Berufsbezeichnung: Arzt (verliehen in der Bundesrepublik Deutschland) – zu bestätigen",
                    "Zuständige Kammer: <strong>TODO</strong>",
                    "Berufsrechtliche Regelungen: <strong>TODO</strong> (z. B. Berufsordnung der zuständigen Landesärztekammer)",
                ],
            ),
            (
                "Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV",
                ["Dr. Belal Naser, Dortmund"],
            ),
            (
                "Umsatzsteuer-Identifikationsnummer",
                ["<strong>TODO</strong> – falls vorhanden"],
            ),
            (
                "Verbraucherstreitbeilegung",
                [
                    "<strong>TODO</strong> – Angabe zur Teilnahme an Streitbeilegungsverfahren ergänzen, falls einschlägig."
                ],
            ),
        ],
        "back": "← Zurück zur Übersicht",
    },
    ("de", "datenschutz"): {
        "path": "datenschutz.html",
        "eyebrow": "Entwurf",
        "heading": "Datenschutzerklärung",
        "title": "Datenschutzerklärung (Entwurf) | Dr. Naser Consulting",
        "notice": "Diese Seite ist ein Entwurf. Die Datenschutzerklärung ist noch nicht "
        "vollständig und muss vor dem Livegang erstellt und geprüft werden.",
        "blocks": [
            (
                "Aktueller Stand dieser Vorschau",
                [
                    "Diese Vorschau setzt keine Cookies, kein Tracking und keine Analyse-Werkzeuge ein.",
                    "Sie wird über GitHub Pages (GitHub Inc., USA) bereitgestellt. Dabei werden technisch notwendige Daten wie IP-Adressen an GitHub übertragen. Für die endgültige Website ist ein Hosting in der EU vorgesehen.",
                    "Eine Kontaktaufnahme ist derzeit nur per E-Mail möglich; die übermittelten Angaben werden zur Bearbeitung der Anfrage verwendet.",
                ],
            ),
            (
                "Vor dem Livegang zu ergänzen",
                [
                    "Verantwortlicher im Sinne der DSGVO",
                    "Hosting und Server-Logfiles",
                    "Kontaktaufnahme per E-Mail und Telefon",
                    "Rechtsgrundlagen und Speicherdauer",
                    "Rechte der betroffenen Personen",
                    "Beschwerderecht bei der zuständigen Aufsichtsbehörde",
                    "Stand und Version dieser Erklärung",
                ],
            ),
        ],
        "back": "← Zurück zur Übersicht",
    },
    ("en", "impressum"): {
        "path": "en/imprint.html",
        "eyebrow": "Draft",
        "heading": "Imprint",
        "title": "Imprint (Draft) | Dr. Naser Consulting",
        "notice": "This website is a draft and has not been published yet. The details "
        "below are placeholders and must be completed and reviewed before go-live.",
        "blocks": [
            (
                "Information pursuant to § 5 DDG",
                [
                    "Dr. med. Belal Naser",
                    "Dr. Naser Consulting",
                    "Postal code and city: Dortmund",
                    "Full address (street, number, postal code): <strong>TODO</strong> – to be added before publication.",
                    f"Email: {C.EMAIL}",
                    f"Phone: {C.PHONE_DISPLAY} (placeholder)",
                ],
            ),
            (
                "Professional title and professional regulations",
                [
                    "Professional title: Physician (awarded in the Federal Republic of Germany) – to be confirmed",
                    "Responsible chamber: <strong>TODO</strong>",
                    "Professional regulations: <strong>TODO</strong> (e.g. professional code of the competent State Medical Association)",
                ],
            ),
            (
                "Responsible for content pursuant to § 18 (2) MStV",
                ["Dr. Belal Naser, Dortmund"],
            ),
            (
                "VAT identification number",
                ["<strong>TODO</strong> – if applicable"],
            ),
            (
                "Consumer dispute resolution",
                [
                    "<strong>TODO</strong> – add a statement on participation in dispute resolution proceedings if applicable."
                ],
            ),
        ],
        "back": "← Back to overview",
    },
    ("en", "datenschutz"): {
        "path": "en/privacy.html",
        "eyebrow": "Draft",
        "heading": "Privacy Policy",
        "title": "Privacy Policy (Draft) | Dr. Naser Consulting",
        "notice": "This page is a draft. The privacy policy is not complete and must be "
        "prepared and reviewed before go-live.",
        "blocks": [
            (
                "Current status of this preview",
                [
                    "This preview uses no cookies, no tracking and no analytics tools.",
                    "It is served via GitHub Pages (GitHub Inc., USA). Technically necessary data such as IP addresses is transmitted to GitHub in the process. The final website is intended to be hosted in the EU.",
                    "Contact is currently only possible by email; the details you send are used to handle your enquiry.",
                ],
            ),
            (
                "To be added before go-live",
                [
                    "Controller within the meaning of the GDPR",
                    "Hosting and server log files",
                    "Contact by email and phone",
                    "Legal bases and retention periods",
                    "Rights of data subjects",
                    "Right to lodge a complaint with the supervisory authority",
                    "Status and version of this policy",
                ],
            ),
        ],
        "back": "← Back to overview",
    },
}


def build_legal_pages() -> None:
    for (lang, kind), data in LEGAL.items():
        c = C.CONTENT[lang]
        path = data["path"]
        lp = legal_paths(lang)
        lang_href = href(path, LP_OTHER[(lang, kind)])
        r = root_prefix(path)
        blocks = "".join(
            f"""    <section>
      <h2>{esc(h)}</h2>
      <ul class="legal-list">
        {''.join(f'<li>{x}</li>' for x in items)}
      </ul>
    </section>"""
            for h, items in data["blocks"]
        )
        legal_nav = f"""    <nav class="site-nav" aria-label="{esc(c["legal_aria"])}">
      <a href="{href(path, lp["impressum"])}">{esc(C.CONTENT[lang]["impressum"])}</a>
      <a href="{href(path, lp["datenschutz"])}">{esc(C.CONTENT[lang]["datenschutz"])}</a>
      <a class="lang-switch" href="{lang_href}" hreflang="{other_lang(lang)}" lang="{other_lang(lang)}" aria-label="{esc(c["lang_aria"])}">{esc(c["lang_label"])}</a>
    </nav>"""
        body = f"""<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{href(path, chooser_path(lang))}" aria-label="{esc(C.BRAND)}">
      <img class="brand-mark" src="{r}assets/img/logo/logo-mark-128.png" width="128" height="96" alt="">
      <span class="brand-name">{esc(C.BRAND)}</span>
    </a>
{legal_nav}
  </div>
</header>

<main id="main" class="legal-main">
  <div class="wrap legal-wrap">
    <p class="eyebrow">{esc(data["eyebrow"])}</p>
    <h1>{esc(data["heading"])}</h1>
    <p class="legal-notice">{esc(data["notice"])}</p>
{blocks}
    <p class="legal-back"><a href="{href(path, chooser_path(lang))}">{esc(data["back"])}</a></p>
  </div>
</main>

{footer(c, path)}"""
        alt = (LEGAL[("de", kind)]["path"], LEGAL[("en", kind)]["path"])
        doc = document(
            c,
            path,
            ["base.css", "v1.css", "legal.css"],
            data["title"],
            data["notice"],
            alt,
            body,
        )
        write(path, doc)


LP_OTHER = {
    ("de", "impressum"): "en/imprint.html",
    ("en", "impressum"): "impressum.html",
    ("de", "datenschutz"): "en/privacy.html",
    ("en", "datenschutz"): "datenschutz.html",
}

# --------------------------------------------------------------------------- #
# variant chooser (root index + /en/)
# --------------------------------------------------------------------------- #

CHOOSER = {
    "de": {
        "title": "Dr. Naser Consulting – Entwurf: drei Varianten",
        "desc": "Entwurf der Website von Dr. Naser Consulting: drei Gestaltungsvarianten im Vergleich.",
        "eyebrow": "Entwurf · Vorschau",
        "h1": "Drei Varianten zur Auswahl",
        "intro": "Alle drei Varianten zeigen denselben Inhalt auf Deutsch und Englisch – nur Gestaltung, "
        "Typografie und Farbe unterscheiden sich. Am besten direkt am Handy ansehen und sagen, "
        "welche sich am stimmigsten anfühlt.",
        "lang": "Sprache wechseln – English version",
        "lang_label": "EN",
        "open_de": "Deutsch öffnen",
        "open_en": "English version",
        "note": "Logo und Fotos sind Entwurfsbestandteile; Kontaktdaten und Rechtstexte sind Platzhalter. "
        "Die Seiten sind nicht für Suchmaschinen freigegeben.",
        "variants": [
            {
                "num": "01",
                "name": "Klassisch-seriös",
                "text": "Navy, Serif-Typografie und Papierton. Ruhig und zurückhaltend – am nächsten an den etablierten Seiten der Branche.",
                "swatch": ["#0d2b45", "#96773a", "#f8f6f1"],
            },
            {
                "num": "02",
                "name": "Modern-minimal",
                "text": "Schwarz-weiß mit Teal, große Typografie und ein dunkler Hero. Am nächsten an der zeitgemäßesten Referenz (VigiPRO).",
                "swatch": ["#0e1319", "#0e9388", "#ffffff"],
            },
            {
                "num": "03",
                "name": "Persönlich/warm",
                "text": "Creme, Tiefgrün und Terrakotta, runde Karten und ein Bogenfoto. Wärmer und persönlicher, ohne an Seriosität zu verlieren.",
                "swatch": ["#1f3d33", "#b4552d", "#fbf5ec"],
            },
        ],
        "foot": "Dr. Naser Consulting · Entwurf",
    },
    "en": {
        "title": "Dr. Naser Consulting – Draft: three variants",
        "desc": "Draft website for Dr. Naser Consulting: three design variants to compare.",
        "eyebrow": "Draft · Preview",
        "h1": "Three variants to choose from",
        "intro": "All three variants show the same content in German and English – only layout, typography "
        "and colour differ. Best viewed on a phone: tell us which one feels most right.",
        "lang": "Switch to the German version",
        "lang_label": "DE",
        "open_de": "Deutsch öffnen",
        "open_en": "English version",
        "note": "The logo and photos are part of the drafts; contact details and legal texts are placeholders. "
        "These pages are not released for search engines.",
        "variants": [
            {
                "num": "01",
                "name": "Classic & serious",
                "text": "Navy, serif typography and paper tones. Calm and understated – closest to the established sites in the industry.",
                "swatch": ["#0d2b45", "#96773a", "#f8f6f1"],
            },
            {
                "num": "02",
                "name": "Modern minimal",
                "text": "Black and white with teal, large type and a dark hero. Closest to the most contemporary reference (VigiPRO).",
                "swatch": ["#0e1319", "#0e9388", "#ffffff"],
            },
            {
                "num": "03",
                "name": "Personal & warm",
                "text": "Cream, deep green and terracotta, rounded cards and an arched photo. Warmer and more personal without losing gravitas.",
                "swatch": ["#1f3d33", "#b4552d", "#fbf5ec"],
            },
        ],
        "foot": "Dr. Naser Consulting · Draft",
    },
}


def build_choosers() -> None:
    for lang in ("de", "en"):
        ch = CHOOSER[lang]
        path = chooser_path(lang)
        r = root_prefix(path)
        other = chooser_path(other_lang(lang))
        lp = legal_paths(lang)
        cards = ""
        for i, v in enumerate(ch["variants"], 1):
            vkey = f"v{i}"
            sw = "".join(f'<i style="background:{s}"></i>' for s in v["swatch"])
            de_link = f"{vkey}/index.html"
            en_link = f"{vkey}/en/index.html"
            cards += f"""
      <article class="ch-card">
        <div class="ch-strip" aria-hidden="true">{sw}</div>
        <div class="ch-body">
          <span class="ch-num">{v["num"]}</span>
          <h2 class="ch-title"><a href="{href(path, de_link)}">{esc(v["name"])}</a></h2>
          <p>{esc(v["text"])}</p>
          <div class="ch-links">
            <a href="{href(path, de_link)}">{esc(ch["open_de"])}</a>
            <a href="{href(path, en_link)}" lang="en" hreflang="en">{esc(ch["open_en"])}</a>
          </div>
        </div>
      </article>"""
        body = f"""<header class="ch-header">
  <div class="ch-wrap">
    <a class="ch-brand" href="{href(path, path)}">
      <img src="{r}assets/img/logo/logo-mark-128.png" width="128" height="96" alt="">
      <span>{esc(C.BRAND)}</span>
    </a>
    <a class="ch-lang" href="{href(path, other)}" hreflang="{other_lang(lang)}" lang="{other_lang(lang)}" aria-label="{esc(ch["lang"])}">{esc(ch["lang_label"])}</a>
  </div>
</header>
<main id="main" class="ch-main">
  <div class="ch-wrap">
    <p class="ch-eyebrow">{esc(ch["eyebrow"])}</p>
    <h1>{esc(ch["h1"])}</h1>
    <p class="ch-intro">{esc(ch["intro"])}</p>
    <div class="ch-grid">{cards}
    </div>
    <p class="ch-note">{esc(ch["note"])}</p>
  </div>
</main>
<footer class="ch-footer">
  <div class="ch-wrap">
    <span>{esc(ch["foot"])}</span> · <a href="{href(path, lp["impressum"])}">{esc(C.CONTENT[lang]["impressum"])}</a> · <a href="{href(path, lp["datenschutz"])}">{esc(C.CONTENT[lang]["datenschutz"])}</a>
  </div>
</footer>"""
        c = C.CONTENT[lang]
        alt = (chooser_path("de"), chooser_path("en"))
        doc = document(
            c, path, ["base.css", "chooser.css"], ch["title"], ch["desc"], alt, body
        )
        write(path, doc)


# --------------------------------------------------------------------------- #
# misc files
# --------------------------------------------------------------------------- #


def build_misc() -> None:
    write("robots.txt", "User-agent: *\nDisallow: /\n")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


def main() -> None:
    build_variant_pages()
    build_legal_pages()
    build_choosers()
    build_misc()
    count = len(list(ROOT.rglob("*.html")))
    print(f"built {count} html files")


if __name__ == "__main__":
    main()
