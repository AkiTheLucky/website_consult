#!/usr/bin/env python3
"""Static site generator for the Dr. Naser Consulting website (V2).

No third-party dependencies. Reads tools/content.py and writes plain HTML into
the repository root so the output can be deployed as-is (Plesk Git pull,
GitHub Pages, or any web space).

    python3 tools/build.py
"""
import html
import posixpath
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def page_path(lang: str) -> str:
    return "index.html" if lang == "de" else "en/index.html"


def legal_paths(lang: str) -> dict:
    return {
        "impressum": "impressum.html" if lang == "de" else "en/imprint.html",
        "datenschutz": "datenschutz.html" if lang == "de" else "en/privacy.html",
    }


def home_path(lang: str) -> str:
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
# page body (V2 Modern-minimal)
# --------------------------------------------------------------------------- #


def body(c: dict, path: str) -> str:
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
# pages
# --------------------------------------------------------------------------- #


def build_pages() -> None:
    for lang in ("de", "en"):
        c = C.CONTENT[lang]
        path = page_path(lang)
        other = page_path(other_lang(lang))
        body_html = (
            header(c, path, href(path, other))
            + "\n"
            + body(c, path)
            + "\n\n"
            + footer(c, path)
        )
        alt = (page_path("de"), page_path("en"))
        html_doc = document(
            c, path, ["base.css", "v2.css"], c["title"], c["desc"], alt, body_html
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
        "back": "← Zurück zur Startseite",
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
                    "Sie wird auf einem externen Webspace bereitgestellt. Dabei werden technisch notwendige Daten wie IP-Adressen an den Hoster übertragen. Für die endgültige Website ist ein Hosting in der EU vorgesehen.",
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
        "back": "← Zurück zur Startseite",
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
        "back": "← Back to home",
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
                    "It is served from external web hosting. Technically necessary data such as IP addresses is transmitted to the host in the process. The final website is intended to be hosted in the EU.",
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
        "back": "← Back to home",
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
    <a class="brand" href="{href(path, home_path(lang))}" aria-label="{esc(C.BRAND)}">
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
    <p class="legal-back"><a href="{href(path, home_path(lang))}">{esc(data["back"])}</a></p>
  </div>
</main>

{footer(c, path)}"""
        alt = (LEGAL[("de", kind)]["path"], LEGAL[("en", kind)]["path"])
        doc = document(
            c,
            path,
            ["base.css", "v2.css", "legal.css"],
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
# misc files
# --------------------------------------------------------------------------- #


def build_misc() -> None:
    write("robots.txt", "User-agent: *\nDisallow: /\n")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


def main() -> None:
    build_pages()
    build_legal_pages()
    build_misc()
    count = len(list(ROOT.rglob("*.html")))
    print(f"built {count} html files")


if __name__ == "__main__":
    main()
