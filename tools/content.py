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
        ("about", "Über"),
        ("contact", "Kontakt"),
    ],
    "ids": {
        "services": "leistungen",
        "approach": "vorgehen",
        "about": "ueber",
        "publications": "publikationen",
        "contact": "kontakt",
    },
    "lang_label": "EN",
    "lang_aria": "Zur englischen Version wechseln",
    "eyebrow": "Pharmakovigilanz & Drug Safety",
    "h1": "Pharmakovigilanz mit über 25 Jahren Erfahrung.",
    "lead": (
        "Dr. Belal Naser unterstützt Pharmaunternehmen beim Aufbau, Betrieb und "
        "der Weiterentwicklung ihres Pharmakovigilanz-Systems – als QPPV und "
        "Stufenplanbeauftragter, unabhängig und praxisnah."
    ),
    "cta_primary": "Kontakt aufnehmen",
    "cta_secondary": "Leistungen ansehen",
    "creds_aria": "Auf einen Blick",
    "creds": [
        ("25+", "Jahre Erfahrung in der Pharmakovigilanz"),
        ("QPPV", "Qualified Person for Pharmacovigilance"),
        ("StB", "Stufenplanbeauftragter"),
        ("BAH", "Langjährige Mitgliedschaft: Beirat Pharmakovigilanz & Ausschuss für Arzneimittelsicherheit (bis 2022)"),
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
         "Aufbau, Betrieb und Aktualisierung Ihres Pharmakovigilanz-Systems – inklusive PSMF, XEVMPD-Datenpflege und Safety Data Exchange Agreements (SDEA) mit Partnern."),
        ("QPPV & Stufenplanbeauftragter",
         "Übernahme der verantwortlichen Funktion – als EU-QPPV, Stufenplanbeauftragter oder in der Stellvertretung, inklusive 24/7-Erreichbarkeit und Behördenkontakt."),
        ("Einzelfallerfassung, Signalmanagement & ICSR",
         "Erfassung, medizinische Bewertung und termingerechte Meldung von Verdachtsfällen – einschließlich Literaturrecherche und Signalmanagement (z. B. EVDAS)."),
        ("PSURs & aggregierte Berichte",
         "Erstellung und Einreichung periodischer Sicherheitsberichte und aggregierter Analysen – inklusive Addendum to Clinical Overview."),
        ("Risikomanagementpläne",
         "Entwicklung, Pflege und Überwachung von RMPs einschließlich risikominimierender Maßnahmen."),
        ("PASS & nicht-interventionelle Studien",
         "Prüfung und Freigabe von Protokollen sowie Begleitung von Post-Authorisation-Safety-Studies."),
        ("Audits & Inspektionsbereitschaft",
         "Vorbereitung auf Behördeninspektionen, interne Audits und Begleitung von Partnern – inklusive CAPA-Management."),
        ("Trainings & SOPs",
         "Praxisnahe Pharmakovigilanz-Schulungen für Mitarbeitende und Partner, SOPs und Arbeitsanweisungen für alle Schnittstellen."),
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
        "Dr. Belal Naser ist Arzt und seit über 25 Jahren in der Pharmakovigilanz "
        "tätig. Als QPPV und Stufenplanbeauftragter verantwortete er den Aufbau und "
        "den Betrieb eines vollständigen Pharmakovigilanz-Systems – von der "
        "Einzelfallerfassung über Risikomanagementpläne bis zu periodischen "
        "Sicherheitsberichten und der Kommunikation mit den Behörden."
    ),
    "about_p2": (
        "Er war langjährig Mitglied des BAH-Beirats Pharmakovigilanz (2005–2022) und "
        "des BAH-Ausschusses für Arzneimittelsicherheit (2008–2022) und hielt zahlreiche "
        "Fachvorträge auf nationalen und internationalen Fachkonferenzen zur Pharmakovigilanz."
    ),
    "about_facts": [
        "Studium der Humanmedizin, Universität Heidelberg",
        "Dissertation am Deutschen Krebsforschungszentrum (DKFZ), Heidelberg: „Chemotherapie“",
        "Über 25 Jahre Erfahrung in der Pharmakovigilanz",
        "QPPV und Stufenplanbeauftragter",
        "Informationsbeauftragter",
        "Zahlreiche Publikationen in Fachzeitschriften und Gutachtertätigkeit für internationale Journale",
        "Klinische Studien – von der Prüfplanerstellung bis zur Publikation der Ergebnisse",
        "Mitglied im Wiesbadener Arbeitskreis Pharmakovigilanz (seit 2014)",
    ],
    "publications_eyebrow": "Publikationen",
    "publications_h": "Ausgewählte Publikationen",
    "publications_intro": (
        "Ein Auszug aus seinen Fachbeiträgen zu Pharmakovigilanz, "
        "Arzneimittelsicherheit und klinischer Forschung."
    ),
    "publications": PUBLICATIONS,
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
        "over 25 years of experience."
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
        "publications": "publications",
        "contact": "contact",
    },
    "lang_label": "DE",
    "lang_aria": "Switch to the German version",
    "eyebrow": "Pharmacovigilance & Drug Safety",
    "h1": "Pharmacovigilance with over 25 years of experience.",
    "lead": (
        "Dr. Belal Naser supports pharmaceutical companies in building, running "
        "and developing their pharmacovigilance system – as QPPV and "
        "Stufenplanbeauftragter, independent and hands-on."
    ),
    "cta_primary": "Get in touch",
    "cta_secondary": "View services",
    "creds_aria": "At a glance",
    "creds": [
        ("25+", "years of experience in pharmacovigilance"),
        ("QPPV", "Qualified Person for Pharmacovigilance"),
        ("StB", "Stufenplanbeauftragter (German Drug Safety Officer)"),
        ("BAH", "Long-standing member: Pharmacovigilance Advisory Board & Drug Safety Committee (until 2022)"),
    ],
    "services_eyebrow": "Services",
    "services_h": "What I take on for you",
    "services_intro": (
        "From taking on responsible functions to day-to-day operation – the "
        "range of services follows the tasks of pharmacovigilance under GVP."
    ),
    "services": [
        ("PV system & PSMF",
         "Setting up, running and maintaining your pharmacovigilance system – including the PSMF, XEVMPD data maintenance and Safety Data Exchange Agreements (SDEAs) with partners."),
        ("QPPV & Stufenplanbeauftragter",
         "Taking on the responsible role – as EU QPPV, Stufenplanbeauftragter or deputy, including 24/7 availability and acting as contact for the authorities."),
        ("Case processing, signal management & ICSR",
         "Capturing, medically assessing and reporting suspected cases on time – including literature screening and signal management (e.g. EVDAS)."),
        ("PSURs & aggregate reports",
         "Preparing and submitting periodic safety reports and aggregate analyses – including Addendum to Clinical Overview."),
        ("Risk management plans",
         "Developing, maintaining and monitoring RMPs, including risk minimisation measures."),
        ("PASS & non-interventional studies",
         "Reviewing and signing off protocols and supporting post-authorisation safety studies."),
        ("Audits & inspection readiness",
         "Preparing for authority inspections, conducting internal audits and supporting partners – including CAPA management."),
        ("Training & SOPs",
         "Hands-on pharmacovigilance training for staff and partners, SOPs and work instructions for every interface."),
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
        "over 25 years. As QPPV and Stufenplanbeauftragter he was responsible for "
        "building and running a complete pharmacovigilance system – from individual "
        "case handling and risk management plans to periodic safety reports and "
        "communication with the authorities."
    ),
    "about_p2": (
        "He was a long-standing member of the BAH Pharmacovigilance Advisory Board "
        "(2005–2022) and the BAH Committee for Drug Safety (2008–2022) and gave "
        "numerous presentations at national and international pharmacovigilance conferences."
    ),
    "about_facts": [
        "Medical degree, University of Heidelberg",
        "Doctoral thesis at the German Cancer Research Center (DKFZ), Heidelberg: “Chemotherapy”",
        "Over 25 years of experience in pharmacovigilance",
        "QPPV and Stufenplanbeauftragter",
        "Informationsbeauftragter (information officer)",
        "Numerous publications in peer-reviewed journals and reviewer for international journals",
        "Clinical studies – from protocol design to publication of results",
        "Member of the Wiesbaden Working Group on Pharmacovigilance (since 2014)",
    ],
    "publications_eyebrow": "Publications",
    "publications_h": "Selected publications",
    "publications_intro": (
        "A selection from his papers on pharmacovigilance, drug safety "
        "and clinical research."
    ),
    "publications": PUBLICATIONS,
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
