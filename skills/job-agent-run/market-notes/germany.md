# Market notes: Germany

The agent reads this file when `job-system-config.md` points here, and **always for a posting written in German**, whatever country the user is in. Add your own findings.

## Language
- Most postings are written in German, even when the team works in English. Decide by the language requirement, not the posting language.
- Treat these as a German blocker if the user's level is below C1: "fließend", "verhandlungssicher", "sehr gute Deutschkenntnisse", "Muttersprache", "C1", "C2".
- "Gute Deutschkenntnisse" usually means B2. "Deutschkenntnisse von Vorteil" means German is a plus, not required. "Arbeitssprache Englisch" means English is enough at work.
- Write the documents in the posting's language. Write German documents only if the user's German is good enough to hold the interview in German; otherwise ask the user first.

## Roles and contracts
- **Werkstudent/in** (working student): usually up to 20 hours a week during the semester (the limit matters for student insurance status), more in semester breaks. Enrolment is required.
- **Pflichtpraktikum** means the internship must be required by the study programme; **freiwilliges Praktikum** does not.
- **Ausbildung** is a 2–3.5-year apprenticeship (work plus vocational school). **Duales Studium** combines a degree with work at a company. **Quereinsteiger willkommen** means career changers are welcome.
- **Vollzeit / Teilzeit** (full / part time), **befristet / unbefristet** (fixed-term / permanent), **Probezeit** (probation, often 6 months), **Tarifvertrag** (collectively agreed pay), **Minijob** (small job with an earnings cap).
- Titles end in "(m/w/d)"; ignore it when deduplicating.
- Common knockout requirements: "abgeschlossene Ausbildung", "Führerschein Klasse B", "Schichtbereitschaft", "Reisebereitschaft", "Arbeitserlaubnis für Deutschland". Check each one against the user's facts.

## Sources
- StepStone, XING and the Bundesagentur für Arbeit job board are big in Germany, alongside LinkedIn and Indeed. Apprenticeships are also listed on Ausbildung.de and AZUBIYO.
- Many mid-size companies post only on their own career page (often Personio).
- kununu has employee reviews of German employers, which can be useful before an interview.

## LinkedIn tips
- Convert `/jobs/search-results/?…` URLs to the public `/jobs/search/?keywords=…&geoId=…&f_TPR=r86400` form before passing them to a scraper.
- Easy Apply detection: the public scraper does not return an apply URL. Open the job page and check whether the apply button is `apply-link-offsite` (company site) or `apply-link-onsite` (Easy Apply). Go slowly.

## Regulated professions and foreign qualifications
- Nursing, medicine, pharmacy, teaching, law, and some engineering and trade titles are regulated: a foreign qualification needs official recognition ("Anerkennung") before working in the role. Many employers hire while recognition is in progress, for example in an assistant role, so state the exact status.
- The official portal "Anerkennung in Deutschland" explains the process for each profession.
- Skilled-trade postings often ask for a "Gesellenbrief" or "Meisterbrief", and transport jobs for licence classes such as C/CE plus the driver qualification (Code 95).
- Work permit: state it only if the user wants to, in their exact words (for example "Aufenthaltstitel mit Arbeitserlaubnis vorhanden" or "Blaue Karte EU"). Never guess a status.

## The application package (Bewerbungsunterlagen)
- Usually: **Anschreiben** (cover letter) + **Lebenslauf** (CV) + **Anlagen** (attachments: Arbeitszeugnisse, the final school or degree certificate, and the certificates the posting asks for).
- If the form allows one upload, combine them into one PDF in this order, kept small (a few MB). If it asks for separate files, upload them separately.
- File names: `Vorname-Nachname-Anschreiben.pdf`, `Vorname-Nachname-Lebenslauf.pdf`, or `Vorname-Nachname-Bewerbung.pdf` for the combined file.
- The agent never writes, edits or invents Zeugnisse or certificates. It can explain the coded language of an Arbeitszeugnis if the user pastes it.

## Writing the Anschreiben (German cover letter)
Use the German templates (`anschreiben-vorlage.docx`, `lebenslauf-vorlage.docx` in this skill's `assets/templates/`) unless the user has their own German ones.
- **Length:** one page.
- **Layout (DIN 5008 style):**
  - the sender block (name, address, phone, email);
  - the recipient block (company, contact person, address);
  - place and date on the right ("Beispielstadt, 15. Dezember 2026");
  - a bold subject line without the word "Betreff" (job title, plus "Kennziffer …" if the posting has a reference number).
- **Salutation:** "Sehr geehrte Frau Sommer," or "Sehr geehrter Herr Klein," when a name is known (look for "Ansprechpartner/in" in the posting); otherwise "Sehr geehrte Damen und Herren,". If the posting says "du", mirror it: "Hallo Frau Sommer," or "Liebes Nordwind-Team,".
- **After the comma** the first word is lowercase unless it's a noun or a name ("Sehr geehrte Frau Sommer, seit fünf Jahren …").
- **Formal address:** with "Sie", always capitalise "Sie", "Ihr", "Ihnen". With "du", keep "du", "dein" lowercase.
- **Opening:** one specific, true point about the company or role. Avoid "hiermit bewerbe ich mich", "mit großem Interesse habe ich Ihre Anzeige gelesen" and similar stock phrases.
- **Middle:** 1–2 real experiences from the story bank that match the posting's "Aufgaben" and "Profil".
- **Practical details** (from the config, never invented):
  - the earliest start date ("Eintrittstermin") and the notice period ("Kündigungsfrist");
  - the salary expectation only if the posting asks for it ("Gehaltsvorstellung"), as an annual gross range ("brutto jährlich") taken from the config.
- **Close:** for example "Über eine Einladung zu einem persönlichen Gespräch freue ich mich." Then "Mit freundlichen Grüßen" (no comma after it), the name, and an "Anlagen:" line listing what is attached.

## Writing the Lebenslauf (German CV)
- **Order:** reverse chronological (newest first), with months in one format everywhere (`MM/YYYY`, for example `08/2020 – heute`).
- **Length:** 1–2 pages; experienced candidates can use two.
- **Headings:**
  - Profil, Kenntnisse, Berufserfahrung, Ausbildung (or Bildungsweg), Sprachkenntnisse;
  - as they fit: Zertifikate und Lizenzen, Projekte, Ehrenamt (volunteering is valued), Weiterbildungen.
- **Personal details are optional:** a photo, date and place of birth, nationality and marital status are not required. Under German anti-discrimination law (AGG), employers may not demand them, and many international employers prefer none. Ask the user what they want; never add these on your own. The ATS-safe templates have no photo, because ATS ignore images. Users who want one add it to their own template.
- **Gaps** of more than a few months get one honest line (for example "Elternzeit", "Weiterbildung", "berufliche Neuorientierung").
- **Language levels** with a CEFR level and a word, for example "Englisch – B1", "Deutsch – Muttersprache".
- **Signature:** a place, date and signature at the bottom is traditional but optional, and not needed for online applications.
