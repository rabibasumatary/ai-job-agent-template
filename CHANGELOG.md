# Changelog

## 1.6.0 — 2026-12-15
- **Ready for German applications.**
  - German templates: `lebenslauf-vorlage.docx` and `anschreiben-vorlage.docx` (DIN 5008 style, ATS-safe, A4), used automatically for German postings.
  - German writing rules in `market-notes/germany.md`: the application package and attachments, salutation and "du"/"Sie", lowercase after the salutation comma, start date and notice period, salary range only when asked, optional personal details (AGG), file names, regulated professions and recognition.
  - A complete fictional German applicant in `examples/de/`, tested end to end.
- Claim checker: German nouns are no longer treated as names; German compounds like "Deutschkenntnisse"; German level words ("sehr gute", "gute", "Grundkenntnisse"); German seniority titles (Teamleitung, Projektleitung, Führungsverantwortung…); levels stay with the language in their own clause; sentences addressed to the employer ("Ihr Angebot…") don't count as borrowed claims; phrases made only of the user's own words pass.
- New dictionary file `vocab/germany-qualifications.txt` (about 100 German qualifications and licences).
- Posting guard: German scams (Paketagent, Finanzagent, Bearbeitungsgebühr, Vorkasse, ID copies, WhatsApp interviews) and German AI-instruction tricks.
- ATS check: German month names, headings and abbreviations (BWL, SPS, IHK…), and keywords matched inside German compounds.
- Setup asks German-specific questions (German documents, personal details, salary range, work-permit wording, attachments).

## 1.5.0 — 2026-12-15
- `atscheck.py` reads the final PDF as well as the Word file, and checks much more: multi-column layouts, icons, emoji and symbol fonts (Word's own bullets are fine), scanned PDFs without text, missing phone numbers, contact details not at the top, mixed date formats, link text that hides the address, and file names like "CV_final_v2".
- Smarter keyword matching: abbreviations and long forms count as the same (about 70 built-in pairs, plus pairs the posting writes as "Long Form (ABBR)"), as do UK and US spellings and singular and plural. Tips say where to write both forms, where a true skill only appears in the skills list, and where a term is overused.
- The run skill exports `Firstname-Lastname-CV.pdf` and the cover letter for uploading, follows the posting's format, checks the PDF, and reminds users to correct auto-filled form fields.
- New: drafts to the posting's contact person and referral requests to people the user names (drafts only, never sent).
- The example CV template now has a phone number.
- GUIDE.md: a contents list, and Part 6 with about 40 copy-paste prompts for every step (setup, stories, voice, first application, job searches, feedback, tracker, interviews, follow-ups, referrals, updates, fixing problems), with examples from nursing, trades, engineering, accounting, data and career changes.

## 1.4.0 — 2026-12-15
- **Works for every profession and career stage**, not just students in marketing.
- The claim checker's dictionary moved to `skills/job-agent-run/vocab/`: about 1,000 tools, licences and certificates across 15 fields (healthcare, engineering, skilled trades, finance, law, HR, teaching and research, IT, data, science and pharma, logistics, hospitality, design and media, marketing and sales, language certificates). Setup writes a field list for each user (`field-vocab.txt`) that the checker adds automatically.
- Tools the posting itself asks for are reported separately from tools that appear from nowhere.
- Language levels attach to the nearest language ("English native, German B1"), with German language names and about 90 languages.
- The level filter follows the user's config in both directions, instead of always dropping senior roles. Jobs needing a licence or registration the user lacks are filtered, and recognition "in progress" is kept.
- CV length and sections follow the user's field: licences and certifications, clinical placements, publications or portfolio; one page early in a career, up to two for experienced candidates.
- Setup asks about career stage, years of experience, notice period, licences and recognition of foreign qualifications. Examples across professions in the story bank, guide and README.
- "built" no longer counts as a seniority word (it's normal work for developers, engineers and trades).

## 1.3.0 — 2026-12-15
- `claimcheck.py` closes its blind spots. It now also catches:
  - tools and skills in any letter case (n8n, dbt, pandas…), from a built-in dictionary of about 200 terms, extendable with `--vocab`;
  - upgraded verbs and titles your files never use ("supported" → "led", "Manager", "Senior");
  - language levels higher than your files state ("German A2" → "fluent German");
  - phrases copied from the posting into your documents.
- Sentences that honestly admit a gap ("I have not yet…") and the job title in the subject line are not flagged.
- Digits inside names (n8n, GA4) no longer count as numbers; capitalised sentence starts no longer count as names.

## 1.2.1 — 2026-12-15
- Skills renamed to `job-agent-run` and `job-agent-setup` (formerly `job-hunt-run` / `job-hunt-setup`) so they can't replace a personal skill with the common name `job-hunt-run`.
- From a real dry run: the run skill finds agent files in Drive, a Claude Project or the chat; it doesn't ask for tracker IDs in Lite mode; it copies agent files locally before running scripts; it ships its own default templates; it answers hard requirements (relocation, enrolment, hours) only from the user's facts and asks when one is missing; and it falls back gracefully without LibreOffice.
- Setup asks about relocation, remote work and work permits.
- Tracker rows are written after the last filled row, not with a plain append, which can insert at row 2 in formatted tables.

## 1.2.0 — 2026-12-12
- New `postingguard.py`: blocks postings with hidden text or instructions aimed at AI, and flags scam signs (fees, chat-app interviews, free-mail contacts, unrealistic pay).
- Interview prep with a mock interview, follow-up drafts (never sent, at most 2 per job) and a skill-gap report.
- The tracker gets a Summary tab: jobs this week, applications, interviews, interview rate and average score.
- README: a preview of real output, and an honest comparison with other tools.
- A complete fictional applicant in `examples/`, with a test that the whole check chain passes.
- License holder filled in.

## 1.1.0 — 2026-12-12
- New [GUIDE.md](GUIDE.md): how to train the agent with your own information and feedback, plus every command to run it.
- Training: the setup collects a story bank and a voice sample, checks the CV for real results, and ends with a calibration run. Feedback is saved to `learned-preferences.md`, which overrides the general guidelines.
- New `atscheck.py`: ATS readability check and keyword coverage.
- Each skill folder now contains its own scripts and assets, so it works when uploaded to the Claude app. A release workflow publishes ready-to-upload skill zips.
- Claude app users keep their agent files in a **Job Agent** folder in Google Drive, so every chat can read them.
- The run skill answers tracker questions (shortlists, status changes, redoing a document).
- Beginner install: a "Start here" section with a copy-paste message that has Claude install the skills from the repo link, direct zip downloads, and a "What is…?" box.
- Lite mode: paste one job and get a checked CV and cover letter in the chat, with no extra connections. Drive, the tracker, Apify and Gmail are offered afterwards as upgrades.
- Claude Code plugin marketplace: install with one command.

## 1.0.0 — 2026-12-11
- `jobdocs.py`: works with templates saved by Word; accepts `.docx` files directly; new `fill` command for CVs with list placeholders; new `check` command finds split placeholders; clear errors and help text.
- New `claimcheck.py`: flags numbers and tools in generated documents that your own files don't support.
- New `job-agent-setup` skill: guided one-time setup.
- `job-agent-run`: claim check and second review pass before upload; postings treated as untrusted; numeric score column; recommended Apify actors.
- Fictional A4 example templates, unit tests and GitHub Actions CI.
- Market-specific tips moved to `market-notes/germany.md`.

## 0.1.0
- First public outline.
