"""Single source of truth for site copy and contact placeholders.

Everything a person might want to change before or after go-live lives here
(or in build.py for the legal placeholders). Run `python3 tools/build.py`
afterwards to regenerate the HTML.
"""

BASE_URL = "https://akithelucky.github.io/website_consult"

BRAND = "Dr. Naser Consulting"
NAME = "Dr. Belal Naser"
YEAR = "2026"

# --- placeholder contact data -------------------------------------------------
EMAIL = "Belal@Dr-Naser-Consulting.de"
PHONE_DISPLAY = "+49 (0)231 000 00 00"
PHONE_HREF = "tel:+4923100000000"
LINKEDIN_URL = "https://www.linkedin.com/in/belal-naser-80b3916b"
LINKEDIN_DISPLAY = "linkedin.com/in/belal-naser-80b3916b"

DE = {
    "lang": "de",
    "og_locale": "de_DE",
    "title": "Dr. Naser Consulting – Pharmakovigilanz & Drug Safety",
    "desc": (
        "Unabhängige Pharmakovigilanz-Beratung von Dr. Belal Naser: QPPV, "
        "Stufenplanbeauftragter, PSMF, PSUR, RMP, Audits und Trainings – "
        "über 30 Jahre Erfahrung."
    ),
    "skip": "Zum Inhalt springen",
    "nav_aria": "Hauptnavigation",
    "legal_aria": "Rechtliches",
    "nav": [
        ("services", "Leistungen"),
        ("approach", "Vorgehen"),
        ("about", "Über"),
        ("contact", "Kontakt"),
    ],
    "ids": {
        "services": "leistungen",
        "approach": "vorgehen",
        "about": "ueber",
        "contact": "kontakt",
    },
    "lang_label": "EN",
    "lang_aria": "Zur englischen Version wechseln",
    "eyebrow": "Pharmakovigilanz & Drug Safety",
    "h1": "Pharmakovigilanz mit über 30 Jahren Erfahrung.",
    "lead": (
        "Dr. Belal Naser unterstützt Pharmaunternehmen beim Aufbau, Betrieb und "
        "der Weiterentwicklung ihres Pharmakovigilanz-Systems – als QPPV und "
        "Stufenplanbeauftragter, unabhängig und praxisnah."
    ),
    "cta_primary": "Kontakt aufnehmen",
    "cta_secondary": "Leistungen ansehen",
    "creds_aria": "Auf einen Blick",
    "creds": [
        ("30+", "Jahre Erfahrung in der Pharmakovigilanz"),
        ("QPPV", "Qualified Person for Pharmacovigilance"),
        ("StB", "Stufenplanbeauftragter"),
        ("BAH", "Beirat Pharmakovigilanz & Fachausschuss Drug Safety"),
    ],
    "services_eyebrow": "Leistungen",
    "services_h": "Was ich für Sie übernehme",
    "services_intro": (
        "Von der Übernahme verantwortlicher Funktionen bis zum laufenden "
        "Betrieb – das Leistungsspektrum orientiert sich an den Aufgaben der "
        "Pharmakovigilanz nach GVP."
    ),
    "services": [
        ("PV-System & PSMF",
         "Aufbau, Betrieb und Aktualisierung Ihres Pharmakovigilanz-Systems inklusive Pharmacovigilance System Master File (PSMF)."),
        ("QPPV & Stufenplanbeauftragter",
         "Übernahme der verantwortlichen Funktion – als EU-QPPV, Stufenplanbeauftragter oder in der Stellvertretung."),
        ("Einzelfallerfassung & ICSR",
         "Sicherstellung der vollständigen Erfassung, Bewertung und termingerechten Meldung von Verdachtsfällen."),
        ("PSURs & aggregierte Berichte",
         "Erstellung und Einreichung periodischer Sicherheitsberichte sowie aggregierter Analysen."),
        ("Risikomanagementpläne",
         "Entwicklung, Pflege und Überwachung von RMPs einschließlich risikominimierender Maßnahmen."),
        ("PASS & nicht-interventionelle Studien",
         "Prüfung und Freigabe von Protokollen sowie Begleitung von Post-Authorisation-Safety-Studies."),
        ("Audits & Inspektionsbereitschaft",
         "Vorbereitung auf Behördeninspektionen, interne Audits und Begleitung von Partnern."),
        ("Trainings & SOPs",
         "Praxisnahe Pharmakovigilanz-Schulungen, SOPs und Arbeitsanweisungen für alle Schnittstellen."),
    ],
    "approach_eyebrow": "Vorgehen",
    "approach_h": "So arbeiten wir zusammen",
    "steps": [
        ("Erstgespräch", "Wir klären Ihren Bedarf, Ihre regulatorischen Pflichten und den zeitlichen Rahmen."),
        ("Analyse & Konzept", "Wir prüfen Ihr PV-System, identifizieren Lücken und entwerfen ein passendes Vorgehen."),
        ("Umsetzung & Betrieb", "Wir setzen um, betreiben mit und halten Ihr System prüfsicher."),
    ],
    "statement": "Sicherheit entsteht nicht durch Dokumente allein, sondern durch Prozesse, die im Alltag tragen.",
    "about_eyebrow": "Profil",
    "about_h": "Über Dr. Belal Naser",
    "about_p1": (
        "Dr. Belal Naser ist Arzt und seit über 30 Jahren in der Pharmakovigilanz "
        "tätig. Als QPPV und Stufenplanbeauftragter verantwortete er den Aufbau und "
        "den Betrieb eines vollständigen Pharmakovigilanz-Systems – von der "
        "Einzelfallerfassung über Risikomanagementpläne bis zu periodischen "
        "Sicherheitsberichten und der Kommunikation mit den Behörden."
    ),
    "about_p2": (
        "Er ist Mitglied des BAH-Beirats Pharmakovigilanz und des BAH-Fachausschusses "
        "Drug Safety und referiert regelmäßig auf nationalen und internationalen "
        "Fachkonferenzen zur Pharmakovigilanz."
    ),
    "about_facts": [
        "Studium der Humanmedizin, Universität Heidelberg (1981–1987)",
        "Dissertation am Deutschen Krebsforschungszentrum (DKFZ), Heidelberg: „Loco-regionale Chemotherapie“",
        "Über 30 Jahre Erfahrung in der Pharmakovigilanz",
        "QPPV und Stufenplanbeauftragter",
        "Mitglied im BAH-Beirat Pharmakovigilanz und im BAH-Fachausschuss Drug Safety",
        "Referent auf nationalen und internationalen Pharmakovigilanz-Konferenzen",
    ],
    "contact_eyebrow": "Kontakt",
    "contact_h": "Sprechen wir über Ihr Vorhaben.",
    "contact_text": "Sprechen Sie mit mir über Ihr Pharmakovigilanz-Vorhaben – unverbindlich und vertraulich.",
    "contact_labels": {"email": "E-Mail", "phone": "Telefon", "location": "Standort", "linkedin": "LinkedIn"},
    "location": "Dortmund, Deutschland",
    "impressum": "Impressum",
    "datenschutz": "Datenschutz",
    "draft": "Entwurf · Vorschau",
    "img_alt_lab": "Labor mit Glaskolben und Messkolben auf einer weißen Arbeitsfläche",
    "img_alt_handshake": "Zwei Personen geben sich im Büro die Hand",
    "more_services_aria": "Leistungen im Detail",
}

EN = {
    "lang": "en",
    "og_locale": "en_US",
    "title": "Dr. Naser Consulting – Pharmacovigilance & Drug Safety",
    "desc": (
        "Independent pharmacovigilance consulting by Dr. Belal Naser: QPPV, "
        "Stufenplanbeauftragter, PSMF, PSUR, RMP, audits and training – "
        "over 30 years of experience."
    ),
    "skip": "Skip to content",
    "nav_aria": "Main navigation",
    "legal_aria": "Legal",
    "nav": [
        ("services", "Services"),
        ("approach", "Approach"),
        ("about", "About"),
        ("contact", "Contact"),
    ],
    "ids": {
        "services": "services",
        "approach": "approach",
        "about": "about",
        "contact": "contact",
    },
    "lang_label": "DE",
    "lang_aria": "Switch to the German version",
    "eyebrow": "Pharmacovigilance & Drug Safety",
    "h1": "Pharmacovigilance with over 30 years of experience.",
    "lead": (
        "Dr. Belal Naser supports pharmaceutical companies in building, running "
        "and developing their pharmacovigilance system – as QPPV and "
        "Stufenplanbeauftragter, independent and hands-on."
    ),
    "cta_primary": "Get in touch",
    "cta_secondary": "View services",
    "creds_aria": "At a glance",
    "creds": [
        ("30+", "years of experience in pharmacovigilance"),
        ("QPPV", "Qualified Person for Pharmacovigilance"),
        ("StB", "Stufenplanbeauftragter (German Drug Safety Officer)"),
        ("BAH", "Pharmacovigilance Advisory Board & Drug Safety Committee"),
    ],
    "services_eyebrow": "Services",
    "services_h": "What I take on for you",
    "services_intro": (
        "From taking on responsible functions to day-to-day operation – the "
        "range of services follows the tasks of pharmacovigilance under GVP."
    ),
    "services": [
        ("PV system & PSMF",
         "Setting up, running and maintaining your pharmacovigilance system, including the Pharmacovigilance System Master File (PSMF)."),
        ("QPPV & Stufenplanbeauftragter",
         "Taking on the responsible role – as EU QPPV, Stufenplanbeauftragter or deputy."),
        ("Case processing & ICSR",
         "Ensuring suspected cases are captured, assessed and reported completely and on time."),
        ("PSURs & aggregate reports",
         "Preparing and submitting periodic safety reports and aggregated analyses."),
        ("Risk management plans",
         "Developing, maintaining and monitoring RMPs, including risk minimisation measures."),
        ("PASS & non-interventional studies",
         "Reviewing and signing off protocols and supporting post-authorisation safety studies."),
        ("Audits & inspection readiness",
         "Preparing for authority inspections, conducting internal audits and supporting partners."),
        ("Training & SOPs",
         "Hands-on pharmacovigilance training, SOPs and work instructions for every interface."),
    ],
    "approach_eyebrow": "Approach",
    "approach_h": "How we work together",
    "steps": [
        ("Initial conversation", "We clarify your needs, your regulatory obligations and the timeframe."),
        ("Analysis & concept", "We review your PV system, identify gaps and design a suitable approach."),
        ("Implementation & operation", "We implement, support and keep your system inspection-ready."),
    ],
    "statement": "Safety does not come from documents alone, but from processes that hold up in everyday work.",
    "about_eyebrow": "Profile",
    "about_h": "About Dr. Belal Naser",
    "about_p1": (
        "Dr. Belal Naser is a physician and has worked in pharmacovigilance for "
        "over 30 years. As QPPV and Stufenplanbeauftragter he was responsible for "
        "building and running a complete pharmacovigilance system – from individual "
        "case handling and risk management plans to periodic safety reports and "
        "communication with the authorities."
    ),
    "about_p2": (
        "He is a member of the BAH Pharmacovigilance Advisory Board and the BAH "
        "Drug Safety Committee and speaks regularly at national and international "
        "pharmacovigilance conferences."
    ),
    "about_facts": [
        "Medical degree, University of Heidelberg (1981–1987)",
        "Doctoral thesis at the German Cancer Research Center (DKFZ), Heidelberg: “Loco-regional chemotherapy”",
        "Over 30 years of experience in pharmacovigilance",
        "QPPV and Stufenplanbeauftragter",
        "Member of the BAH Pharmacovigilance Advisory Board and the BAH Drug Safety Committee",
        "Speaker at national and international pharmacovigilance conferences",
    ],
    "contact_eyebrow": "Contact",
    "contact_h": "Let’s talk about your project.",
    "contact_text": "Talk to me about your pharmacovigilance project – without obligation and in confidence.",
    "contact_labels": {"email": "Email", "phone": "Phone", "location": "Location", "linkedin": "LinkedIn"},
    "location": "Dortmund, Germany",
    "impressum": "Imprint",
    "datenschutz": "Privacy",
    "draft": "Draft · Preview",
    "img_alt_lab": "Laboratory glassware and volumetric flasks on a white workbench",
    "img_alt_handshake": "Two people shaking hands in an office",
    "more_services_aria": "Services in detail",
}

CONTENT = {"de": DE, "en": EN}
