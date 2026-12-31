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
        f'<div><dt>{esc(labels["linkedin"])}</dt>'
        f'<dd><a href="{C.LINKEDIN_URL}" target="_blank" rel="noopener noreferrer">{esc(C.LINKEDIN_DISPLAY)}</a></dd></div>'
    )
    return '<dl class="contact-list">' + "".join(items) + "</dl>"


def head(c: dict, path: str, css_files: list, title: str, desc: str, alt_paths: tuple) -> str:
    r = root_prefix(path)
    def public_url(page: str) -> str:
        return f"{C.BASE_URL}/{page.removesuffix('index.html')}"

    abs_url = public_url(path)
    alt_de, alt_en = map(public_url, alt_paths)
    css = "\n".join(f'<link rel="stylesheet" href="{r}assets/css/{f}">' for f in css_files)
    return f"""<!doctype html>
<html lang="{c["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{abs_url}">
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
# legal pages
# --------------------------------------------------------------------------- #

IMPRINT_ADDRESS = "<br>".join(map(esc, C.IMPRINT_ADDRESS))
EMAIL_LINK = f'<a href="mailto:{esc(C.EMAIL)}">{esc(C.EMAIL)}</a>'
HOST = "hostworld.de (Max Bullmann, Widukindstr. 6, 37619 Bodenwerder)"

LEGAL = {
    ("de", "impressum"): {
        "path": "impressum.html",
        "eyebrow": "Rechtliches",
        "heading": "Impressum",
        "title": "Impressum | Dr. Naser Consulting",
        "notice": "Dr. med. Belal Naser berät als selbstständiger Freiberufler ausschließlich Unternehmen zu Fragen der Pharmakovigilanz. Das Angebot umfasst keine Patientenbehandlung.",
        "blocks": [
            (
                "Angaben gemäß § 5 DDG",
                [
                    "Dr. med. Belal Naser",
                    IMPRINT_ADDRESS,
                    f"E-Mail: {EMAIL_LINK}",
                ],
            ),
            (
                "Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV",
                ["Dr. med. Belal Naser, Anschrift wie oben"],
            ),
        ],
        "back": "← Zurück zur Startseite",
    },
    ("de", "datenschutz"): {
        "path": "datenschutz.html",
        "eyebrow": "Rechtliches",
        "heading": "Datenschutzerklärung",
        "title": "Datenschutzerklärung | Dr. Naser Consulting",
        "notice": "Hier erfahren Sie, welche personenbezogenen Daten beim Besuch dieser Website und bei einer Anfrage per E-Mail verarbeitet werden.",
        "blocks": [
            (
                "Verantwortlicher",
                ["Dr. med. Belal Naser", IMPRINT_ADDRESS, f"E-Mail: {EMAIL_LINK}"],
            ),
            (
                "Hosting und Serverprotokolle",
                [
                    f"{HOST} stellt diese Website und das E-Mail-Postfach bereit. Beim Seitenaufruf verarbeitet der Server Ihre IP-Adresse und die Anfrage Ihres Browsers. Ohne diese Daten kann er die Seite nicht ausliefern.",
                    "Serverprotokolle können außerdem Zeitpunkt, aufgerufene Datei, Statuscode, Browser und verweisende Seite enthalten. Grundlage ist das berechtigte Interesse an einem sicheren und zuverlässigen Betrieb (Art. 6 Abs. 1 lit. f DSGVO). Die Speicherdauer richtet sich danach, wie lange die Daten zur Fehleranalyse und zur Aufklärung von Sicherheitsvorfällen erforderlich sind.",
                ],
            ),
            (
                "Cookies und externe Links",
                [
                    "Diese Website setzt keine Cookies und verwendet keine Analyse- oder Marketingdienste. Bilder und Schriftarten werden vom eigenen Webserver geladen.",
                    "LinkedIn ist über einen einfachen Link erreichbar. Erst wenn Sie den Link öffnen, verbindet sich Ihr Browser mit LinkedIn. Dort gelten die <a href=\"https://www.linkedin.com/legal/privacy-policy\">Datenschutzhinweise von LinkedIn</a>.",
                ],
            ),
            (
                "Anfragen per E-Mail",
                [
                    "Für die Bearbeitung Ihrer Anfrage verarbeitet Dr. Naser Ihre Kontaktdaten, Nachricht und etwaige Anhänge. Wenn Sie selbst Vertragspartei sind oder werden möchten, gilt Art. 6 Abs. 1 lit. b DSGVO. Bei Anfragen für ein Unternehmen oder allgemeinen Fragen ist die Beantwortung geschäftlicher Anfragen das berechtigte Interesse (Art. 6 Abs. 1 lit. f DSGVO).",
                    "Die Angaben sind freiwillig. Für eine Antwort ist eine Kontaktadresse erforderlich. Bitte senden Sie keine Patientendaten an diese Adresse.",
                    "Nach Abschluss des Vorgangs werden die Daten gelöscht, sofern sie nicht zur Wahrung von Rechtsansprüchen bis zum Ablauf der Verjährungsfrist oder aufgrund gesetzlicher Aufbewahrungspflichten (Art. 6 Abs. 1 lit. c DSGVO) länger benötigt werden.",
                ],
            ),
            (
                "Ihre Rechte",
                [
                    f"Sie können unter den gesetzlichen Voraussetzungen Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung und Datenübertragbarkeit verlangen. Kontakt: {EMAIL_LINK}.",
                    "<strong>Widerspruch:</strong> Bei einer Verarbeitung aufgrund berechtigter Interessen können Sie aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit widersprechen (Art. 21 DSGVO).",
                    "Sie können sich bei einer Datenschutzaufsichtsbehörde beschweren, insbesondere an Ihrem gewöhnlichen Aufenthaltsort, Ihrem Arbeitsplatz oder am Ort des mutmaßlichen Verstoßes (Art. 77 DSGVO).",
                ],
            ),
        ],
        "back": "← Zurück zur Startseite",
    },
    ("en", "impressum"): {
        "path": "en/imprint.html",
        "eyebrow": "Legal information",
        "heading": "Imprint",
        "title": "Imprint | Dr. Naser Consulting",
        "notice": "Dr. med. Belal Naser is a self-employed pharmacovigilance consultant working exclusively with businesses. These services do not include patient care.",
        "blocks": [
            (
                "Information pursuant to § 5 DDG",
                [
                    "Dr. med. Belal Naser",
                    IMPRINT_ADDRESS,
                    f"Email: {EMAIL_LINK}",
                ],
            ),
            (
                "Responsible for content pursuant to § 18 (2) MStV",
                ["Dr. med. Belal Naser, address as above"],
            ),
        ],
        "back": "← Back to home",
    },
    ("en", "datenschutz"): {
        "path": "en/privacy.html",
        "eyebrow": "Legal information",
        "heading": "Privacy Policy",
        "title": "Privacy Policy | Dr. Naser Consulting",
        "notice": "This policy explains how personal data is processed when you visit this website or send an enquiry by email.",
        "blocks": [
            (
                "Data controller",
                ["Dr. med. Belal Naser", IMPRINT_ADDRESS, f"Email: {EMAIL_LINK}"],
            ),
            (
                "Hosting and server logs",
                [
                    f"{HOST} hosts this website and the email account. To deliver a page, the server needs to process your IP address and browser request.",
                    "Logs may also include the time, requested file, status code, browser and referring page. The legal basis is the legitimate interest in operating a secure, reliable website (Art. 6(1)(f) GDPR). Retention depends on how long the data is needed to diagnose errors and investigate security incidents.",
                ],
            ),
            (
                "Cookies and external links",
                [
                    "This website uses no cookies, analytics or marketing services. Images and fonts are served locally.",
                    'LinkedIn is linked directly. Your browser connects to LinkedIn only when you follow the link. <a href="https://www.linkedin.com/legal/privacy-policy">LinkedIn’s privacy policy</a> applies there.',
                ],
            ),
            (
                "Email enquiries",
                [
                    "Dr. Naser processes your contact details, message and attachments to handle your enquiry. Art. 6(1)(b) GDPR applies if you are or intend to become a contracting party yourself. For general enquiries and those on behalf of a company, the legitimate interest is responding to business correspondence (Art. 6(1)(f) GDPR).",
                    "Providing details is voluntary. A contact address is needed for a reply. Please do not send patient data to this address.",
                    "Data is deleted once the matter is closed, unless needed for legal claims until the limitation period expires or to meet statutory retention obligations (Art. 6(1)(c) GDPR).",
                ],
            ),
            (
                "Your rights",
                [
                    f"Subject to the applicable statutory conditions, you can request access, rectification, erasure, restriction of processing and data portability. Contact: {EMAIL_LINK}.",
                    "<strong>Right to object:</strong> You may object at any time to processing based on legitimate interests on grounds relating to your particular situation (Art. 21 GDPR).",
                    "You may lodge a complaint with a data protection supervisory authority, particularly where you usually live, work or believe an infringement occurred (Art. 77 GDPR).",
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
    write("robots.txt", "User-agent: *\nAllow: /\n")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


def main() -> None:
    build_pages()
    build_legal_pages()
    build_misc()
    count = len(list(ROOT.rglob("*.html")))
    print(f"built {count} html files")


if __name__ == "__main__":
    main()
