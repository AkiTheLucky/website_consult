"""Single source of truth for site copy and contact details.

Everything a person might want to change before or after go-live lives here
(or in build.py for the legal pages). Run `python3 tools/build.py`
afterwards to regenerate the HTML.
"""

BASE_URL = "https://www.dr-naser-consulting.de"

BRAND = "Dr. Naser Consulting"
NAME = "Dr. Belal Naser"
YEAR = "2026"

# --- contact data -------------------------------------------------------------
EMAIL = "Belal@Dr-Naser-Consulting.de"
IMPRINT_ADDRESS = (
    "Dr Naser Consulting",
    "c/o Akteno#3572",
    "Am Hauptbahnhof 12",
    "60329 Frankfurt am Main",
)
LINKEDIN_URL = "https://www.linkedin.com/in/belal-naser-80b3916b"
LINKEDIN_DISPLAY = "linkedin.com/in/belal-naser"

# --- selected publications (from the CV, newest first) -----------------------
# Used by the V2 (Modern-minimal) variant. Citations stay in their original
# language on both the DE and EN pages.

PUBLICATIONS = [
    {
        "year": "2021",
        "title": "Weight gain in menopause – Systematic review of adverse events in women treated with black cohosh",
        "meta": "Naser B, Castelo-Branco C, Meden H, et al. · Climacteric, 1–8 · doi:10.1080/13697137.2021.1973993",
    },
    {
        "year": "2019",
        "title": "Non-interventional observational study broadens positive benefit-risk assessment of an immunomodulating herbal remedy in the common cold",
        "meta": "Henneicke-von Zepelin HH, Nicken P, Naser B, et al. · Curr Med Res Opin 35(10), 1711–1719",
    },
    {
        "year": "2013",
        "title": "Signal Detection – Herausforderung für kleine und mittelständische Unternehmen",
        "meta": "Naser B, Henning R. · Pharm. Ind. 75(1), 48–58",
    },
    {
        "year": "2013",
        "title": "Risk assessment of free hydroquinone derived from Arctostaphylos uva-ursi folium herbal preparations",
        "meta": "Garcia de Arriba S, Naser B, Nolte K-U. · Int J Toxicol 32(6), 442–453",
    },
    {
        "year": "2011",
        "title": "Suspected black cohosh hepatotoxicity: no evidence by meta-analysis of randomized controlled clinical trials for isopropanolic black cohosh extract",
        "meta": "Naser B, Schnitker J, Minkin MJ, et al. · Menopause 18(4), 366–375",
    },
    {
        "year": "2006",
        "title": "Pharmakovigilanz – Firmeninternes Pharmakovigilanz-System im Rahmen des Antrages zur Arzneimittelzulassung: Vorschlag zur Erstellung einer Systembeschreibung",
        "meta": "Börner M, Dobmeyer T, Dörre K, et al. · Pharm. Ind. 68(10), 1160–1166",
    },
]

DE = {
    "lang": "de",
    "og_locale": "de_DE",
    "title": "Dr. Naser Consulting – Pharmakovigilanz & Drug Safety",
    "desc": (
        "Unabhängige Pharmakovigilanz-Beratung von Dr. Belal Naser: QPPV, "
        "Stufenplanbeauftragter, PSMF, PSUR, RMP, Audits und Trainings – "
        "über 25 Jahre Erfahrung."
    ),
    "skip": "Zum Inhalt springen",
    "nav_aria": "Hauptnavigation",
    "legal_aria": "Rechtliches",
    "nav": [
        ("services", "Leistungen"),
        ("approach", "Vorgehen"),
        ("about", "Profil"),
        ("contact", "Kontakt"),
    ],
    "ids": {
        "services": "leistungen",
        "approach": "vorgehen",
        "about": "profil",
        "publications": "publikationen",
        "contact": "kontakt",
    },
    "lang_label": "EN",
    "lang_aria": "Zur englischen Version wechseln",
    "h1": "Pharmakovigilanz\nüber 25 Jahren Erfahrung.",
    "cta_primary": "Kontakt",
    "cta_secondary": "Leistungen",
    "creds_aria": "Auf einen Blick",
    "creds": [
        ("25+", "Jahre Pharmakovigilanz-Erfahrung"),
        ("QPPV", "Qualified Person for Pharmacovigilance"),
        ("StB", "Stufenplanbeauftragter"),
        ("B2B", "Für Pharmaunternehmen"),
    ],
    "services_eyebrow": "Leistungen",
    "services_h": "Was ich übernehme",
    "services_intro": (
        "Pharmakovigilanz nach GVP – von der Systemverantwortung bis zum "
        "laufenden Betrieb."
    ),
    "services": [
        ("PV-System & PSMF",
         "Aufbau, Betrieb und Pflege – inkl. PSMF, XEVMPD und SDEAs."),
        ("QPPV & Stufenplanbeauftragter",
         "Verantwortung oder Stellvertretung – inkl. 24/7-Erreichbarkeit und Behördenkontakt."),
        ("Einzelfallerfassung, Signalmanagement & ICSR",
         "Erfassung, Bewertung, Meldung – inkl. Literaturrecherche und Signalmanagement."),
        ("PSURs & aggregierte Berichte",
         "Erstellung, Einreichung und Addendum to Clinical Overview."),
        ("Risikomanagementpläne",
         "Entwicklung, Pflege und Überwachung inkl. risikominimierender Maßnahmen."),
        ("PASS & nicht-interventionelle Studien",
         "Protokollprüfung, Freigabe und Begleitung."),
        ("Audits & Inspektionsbereitschaft",
         "Vorbereitung, interne Audits, Partnerbegleitung und CAPA-Management."),
        ("Trainings & SOPs",
         "Praxisnahe Schulungen, SOPs und Arbeitsanweisungen."),
    ],
    "approach_eyebrow": "Vorgehen",
    "approach_h": "Partnerschaft. Analyse. Erfolg.",
    "steps": [
        ("Kontakt", "Bedarf und Ziele abstimmen."),
        ("Analyse & Konzept", "System prüfen. Fahrplan entwickeln."),
        ("Umsetzung", "Maßnahmen realisieren. Gemeinsam zum Erfolg."),
    ],
    "about_h": "Profil",
    "about_p1": (
        "Arzt, seit über 25 Jahren in der Pharmakovigilanz. Als QPPV und "
        "Stufenplanbeauftragter verantwortete er Aufbau und Betrieb kompletter "
        "PV-Systeme – von der Einzelfallerfassung bis zur Behördenkommunikation."
    ),
    "about_p2": "Heute berät er Pharmaunternehmen unabhängig und praxisnah.",
    "about_facts": [
        "Studium der Humanmedizin, Universität Heidelberg",
        "Dissertation am DKFZ Heidelberg",
        "Über 25 Jahre Pharmakovigilanz-Erfahrung",
        "QPPV, Stufenplanbeauftragter, Informationsbeauftragter",
        "Publikationen, Gutachten, klinische Studien, Fachvorträge",
        "Wiesbadener Arbeitskreis Pharmakovigilanz (seit 2014)",
        "BAH-Beirat Pharmakovigilanz und BAH-Ausschuss Arzneimittelsicherheit (bis 2022)",
    ],
    "publications_eyebrow": "Publikationen",
    "publications_h": "Ausgewählte Publikationen",
    "publications_intro": (
        "Fachbeiträge zu Pharmakovigilanz, Arzneimittelsicherheit und klinischer Forschung."
    ),
    "publications": PUBLICATIONS,
    "contact_eyebrow": "Kontakt",
    "contact_h": "Sprechen wir über Ihr Vorhaben.",
    "contact_text": "Vertraulich und unverbindlich.",
    "impressum": "Impressum",
    "datenschutz": "Datenschutz",
    "img_alt_lab": "Labor mit Glaskolben und Messkolben auf einer weißen Arbeitsfläche",
    "img_alt_desk": "Moderner Büroarbeitsplatz mit Dokumenten und Monitoren",
    "img_alt_heidelberg": "Heidelberger Alte Brücke mit Schloss und Neckar",
    "more_services_aria": "Leistungen im Detail",
}

EN = {
    "lang": "en",
    "og_locale": "en_US",
    "title": "Dr. Naser Consulting – Pharmacovigilance & Drug Safety",
    "desc": (
        "Independent pharmacovigilance consulting by Dr. Belal Naser: QPPV, "
        "Stufenplanbeauftragter, PSMF, PSUR, RMP, audits and training – "
        "over 25 years of experience."
    ),
    "skip": "Skip to content",
    "nav_aria": "Main navigation",
    "legal_aria": "Legal",
    "nav": [
        ("services", "Services"),
        ("approach", "Approach"),
        ("about", "Profile"),
        ("contact", "Contact"),
    ],
    "ids": {
        "services": "services",
        "approach": "approach",
        "about": "profile",
        "publications": "publications",
        "contact": "contact",
    },
    "lang_label": "DE",
    "lang_aria": "Switch to the German version",
    "h1": "Pharmacovigilance\nover 25 years of experience.",
    "cta_primary": "Contact",
    "cta_secondary": "Services",
    "creds_aria": "At a glance",
    "creds": [
        ("25+", "years in pharmacovigilance"),
        ("QPPV", "Qualified Person for Pharmacovigilance"),
        ("StB", "German Drug Safety Officer"),
        ("B2B", "For pharmaceutical companies"),
    ],
    "services_eyebrow": "Services",
    "services_h": "What I take on",
    "services_intro": (
        "Pharmacovigilance under GVP – from system ownership to day-to-day "
        "operations."
    ),
    "services": [
        ("PV system & PSMF",
         "Set-up, operation and maintenance – incl. PSMF, XEVMPD and SDEAs."),
        ("QPPV & Stufenplanbeauftragter",
         "Responsible role or deputy – incl. 24/7 availability and authority contact."),
        ("Case processing, signal management & ICSR",
         "Capture, assessment, reporting – incl. literature screening and signal management."),
        ("PSURs & aggregate reports",
         "Preparation, submission and Addendum to Clinical Overview."),
        ("Risk management plans",
         "Development, maintenance and monitoring incl. risk minimisation measures."),
        ("PASS & non-interventional studies",
         "Protocol review, sign-off and support."),
        ("Audits & inspection readiness",
         "Preparation, internal audits, partner support and CAPA management."),
        ("Training & SOPs",
         "Hands-on training, SOPs and work instructions."),
    ],
    "approach_eyebrow": "Approach",
    "approach_h": "Partnership. Analysis. Success.",
    "steps": [
        ("Contact", "Align needs and goals."),
        ("Analysis & concept", "Review the system. Develop a roadmap."),
        ("Implementation", "Implement measures. Succeed together."),
    ],
    "about_h": "Profile",
    "about_p1": (
        "Physician with over 25 years in pharmacovigilance. As QPPV and "
        "Stufenplanbeauftragter, he built and ran complete PV systems – from "
        "case processing to authority communication."
    ),
    "about_p2": "Today he advises pharmaceutical companies independently and hands-on.",
    "about_facts": [
        "Medical degree, University of Heidelberg",
        "Doctoral thesis at DKFZ Heidelberg",
        "Over 25 years in pharmacovigilance",
        "QPPV, Stufenplanbeauftragter, Informationsbeauftragter",
        "Publications, peer review, clinical studies, conference talks",
        "Wiesbaden Working Group on Pharmacovigilance (since 2014)",
        "BAH Pharmacovigilance Advisory Board and BAH Drug Safety Committee (until 2022)",
    ],
    "publications_eyebrow": "Publications",
    "publications_h": "Selected publications",
    "publications_intro": (
        "Papers on pharmacovigilance, drug safety and clinical research."
    ),
    "publications": PUBLICATIONS,
    "contact_eyebrow": "Contact",
    "contact_h": "Let’s talk about your project.",
    "contact_text": "Confidential and non-binding.",
    "impressum": "Imprint",
    "datenschutz": "Privacy",
    "img_alt_lab": "Laboratory glassware and volumetric flasks on a white workbench",
    "img_alt_desk": "Modern office desk with documents and monitors",
    "img_alt_heidelberg": "Heidelberg Old Bridge with the castle and the Neckar river",
    "more_services_aria": "Services in detail",
}

CONTENT = {"de": DE, "en": EN}
