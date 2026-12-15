# Job system config (example — copy to job-system-config.md and fill in, or run the job-agent-setup skill)

## How it runs
- On demand only. Start a run in one of three modes; the default count is 20.
  - **Platform mode:** "scrape 20 jobs from <platform>".
  - **Link mode:** "scrape 20 from this: <url>". Scrape exactly that search with an actor that accepts start URLs.
  - **Location mode:** "find jobs in <city>". Use company career pages only.
- Freshness: keep only jobs posted in the last 3 days; prefer the last 24 hours.
- Run end to end without asking. Only the final submit or send of an application needs the user's yes.
- After a run, reply in one or two lines.
- Do not save or log rejected or filtered-out jobs.

## Target roles
Primary:
1. <e.g. Registered Nurse, Emergency Department / Junior Mechanical Design Engineer / Working Student Marketing>
2. <second role>
3. <third role>

Also matching: <related roles that also count>

Career stage: <e.g. apprentice / student / graduate / career changer / experienced (6 years) / senior / returning after a break>
Levels to include: <e.g. junior and mid-level> · Levels to exclude: <e.g. internships, director roles>
Years of experience in the target field: <number>

Search terms (rotate them, mix languages if your market does): "<term 1>", "<term 2>", "<term 3>"

## Matching rules
- Location: <country/cities; remote OK?>
- Language blocker: skip a job if it requires <language> at <level> or above (for example "fluent", C1, "native"). If no level is stated, keep the job and deduct up to 10 points.
- Your levels: <English C1, German A2, ...>
- Market notes: <e.g. market-notes/germany.md, or "none">

## German applications (only if you apply in German)
- German documents: <yes / no / only when the posting is in German and my German is good enough>
- Personal details on the Lebenslauf: <none / photo / date of birth / nationality>
- Gehaltsvorstellung (annual gross, only when asked): <e.g. 48.000–52.000 € / don't state>
- Work permit wording: <e.g. "Aufenthaltstitel mit Arbeitserlaubnis vorhanden" / don't state>
- Attachments available: <e.g. Arbeitszeugnis 2023, Gesellenbrief, B2 certificate>

## Location facts (the only location facts the agent may state)
- Lives in: <city>
- Willing to relocate: <yes, to Berlin and Munich / no / ask me each time>
- Remote: <OK / hybrid only / on-site only>

## Availability (the only availability the agent may state)
- Start: <e.g. January 2027>
- Hours per week: <e.g. 20 during semester, up to 40 in breaks>
- Notice period: <e.g. 3 months / none>
- Until: <only for students or fixed-term contracts, e.g. student status until September 2027>

## Licences, registrations and certificates (only these may be claimed)
- <e.g. Registered Nurse, NMC PIN (2019) / Class C+E driving licence / CELTA (2021) / ACCA (in progress)>
- Recognition of foreign qualifications: <e.g. complete / in progress since 03/2026 / not needed>

## Sources (Apify actors)
These actors worked in the author's own setup (December 2026). Actors change: on first use, fetch each actor's input schema and check the field names. Apify is paid after its monthly free credit; a 20-job run usually costs cents.

| Platform | Actor | Notes |
|---|---|---|
| Career pages / ATS (recommended) | `jobo.world/ats-jobs-api` | Jobs straight from employer career sites on 200+ ATS; supports queries, locations and `posted_after` |
| Personio career pages | `jobo.world/personio-jobs-scraper-api` | Extra coverage for small and mid-size companies |
| LinkedIn | `valig/linkedin-jobs-scraper` | keywords, location, datePosted, limit, titleExclude |
| Indeed | `valig/indeed-jobs-scraper` | country, title, location, limit, datePosted |
| StepStone (DE) | `memo23/stepstone-search-cheerio-ppr` | keyword, country, postedWithin, maxItems |
| XING (link mode) | `shahidirfan/Xing-Jobs-Scraper` | startUrl + results_wanted |
| Arbeitsagentur (DE) | `blackfalcondata/arbeitsagentur-jobs-feed` | query, location, maxResults, includeDetails |

Do not set Apify's run-level `maxItems` below 5 (very low cost caps get rejected); limit results with the actor's own limit field.

## Tracker (Google Sheet)
- Spreadsheet ID: <SPREADSHEET_ID>
- Columns: date_found | date_posted | title | company | location | source | url | score | reason | resume_doc | language | status | cover_letter | profile_link
- `score` holds the number only (so the sheet can be sorted); the explanation goes in `reason`.
- Status values: to review / applied / interview / offer / rejected
- Add rows only. Never delete or reorder rows, and never change the formatting.

## Drive
- Root folder ID: <DRIVE_FOLDER_ID>
- One subfolder per job: "<YYYY-MM-DD> <Company> - <Role>"
- CV template: <path or Drive file ID>
- Cover-letter template: <path or Drive file ID>

## Profile
- Profile link for the tracker: <linkedin.com/in/your-handle>
- Portfolio: <your-site.example>
