---
name: job-agent-setup
description: One-time setup and training for the job agent - collect the user's CV, real stories and writing voice, fill in the config files, check the templates, and prepare the tracker and Drive folder. Use for "set up my job agent", "train my job agent", "configure job hunt", or when job-agent-run finds the agent files missing.
---

# Job hunt setup

Paths like `scripts/`, `assets/` and `market-notes/` are inside this skill's own folder. The user's agent files (`config/`, `profile/`, `templates/`) are elsewhere; see below.

Goal: turn the examples in `assets/` into the user's own **agent files**, so `job-agent-run` produces documents that sound like them and use their real results from the first run. Never invent facts about the user. Everything in these files comes from them or from documents they give you.

## 0. Start simple, explain as you go
Assume the user may never have used an AI agent, GitHub or a connector. Use plain words, one step at a time, and explain any term the first time it comes up (skill, connector, tracker, ATS).

- **Check what is already connected:** Google Drive, Google Sheets, Gmail, Apify. Don't ask the user to connect everything up front.
- **The first goal is one great application, not a full system.** Lite mode needs no connectors: the user pastes a job posting, and the documents come back in the chat. Get them there first (steps 1–7 and 9), then offer the upgrades in step 8.
- **Saving the agent files** so later chats can use them, in order of preference:
  1. **Google Drive** (recommended). Explain that it is one sign-in, and that it keeps their CV, stories and rules safe for every future chat. If it isn't connected, show them how to connect it: suggest the connector if you have a tool for that, otherwise tell them to open Claude's connector settings and add Google Drive.
  2. **A Claude Project.** At the end, give them the files to download and tell them to create a Project called "Job Agent" and add the files to it, then start future job chats inside that Project.
  3. **This chat only.** Fine for trying it out; warn that a new chat won't remember the files.

## Where the agent files live
- **Claude Code / a local folder:** in the repo's `config/`, `profile/` and `templates/` folders.
- **Claude app:** files saved in a chat don't carry over to the next chat, so keep them in a Google Drive folder called **Job Agent**. It has the subfolders `config`, `profile` and `templates`, with the same file names. Ask before creating the folder.

The agent files are:

| File | Holds |
|---|---|
| `profile/cv.md` | Master CV in plain text: every role, date and number |
| `profile/story-bank.md` | 5–8 real stories, each with a provable result |
| `profile/voice-sample.md` | One letter or long email the user wrote and liked |
| `config/job-system-config.md` | Target roles, rules, availability, sources, tracker and Drive IDs |
| `config/cv-guidelines.md` and `config/cover-letter-guidelines.md` | Writing rules |
| `config/project-portfolio.md` | Projects with honest labels |
| `config/learned-preferences.md` | Feedback rules that override the guidelines; starts almost empty |
| `config/field-vocab.txt` | Tools, licences and certificates common in the user's field, for the claim checker |
| `templates/cv.docx` and `templates/letter.docx` | The user's Word templates |

## 1. CV
- Ask the user to attach their current CV (PDF, Word or text), or to paste it. With no CV, build `cv.md` with them section by section. Work with any profession and career stage, from apprentices to executives; never assume they are a student or work in an office.
- Convert it into the structure of `assets/profile/cv.example.md`, keeping their wording, dates and numbers exactly.
- Show them the result and ask them to correct anything wrong.

## 2. Quality gate
Before going on, check the CV for outcomes. Count the bullets that state a result (a number, or a concrete, checkable outcome). If fewer than half do, tell the user plainly that tailored documents can only be as strong as the facts behind them. Then go through the weak bullets one by one and ask: "What changed because of your work? Can you put a number on it, or name the outcome?" Write down only what they confirm. If they don't know a number, keep the bullet without one; never estimate.

## 3. Story bank
Ask for 5–8 real situations, a few at a time, using `assets/profile/story-bank.example.md` as the shape: situation, what they did, the result, what it shows, and good-fit roles. Prompt with questions like these:
- "When did something you did measurably improve (time saved, errors cut, patients or customers helped, money saved or earned)?"
- "When did you fix a problem under pressure?"
- "When did you lead or coordinate people?"
- "What are you proudest of from your work, training, studies or life outside work?"
- "What do colleagues, managers, patients or customers come to you for?"

Store their words. Mark any result they can't prove as "(no number)".

## 4. Voice
Ask for one cover letter or long email they wrote themselves and liked, and 2–3 words for how they want to sound, such as "direct, warm". Save it as `profile/voice-sample.md`. If they have nothing, skip this step; the guidelines' default tone applies.

## 5. Targets and rules (ask in small batches, at most 4 questions at a time)
Use multiple-choice questions where the tool exists, with free text always allowed.
1. **Target roles:** 2–3 primary roles, plus related roles that also count.
2. **Career stage and level:** for example apprentice, student, graduate, career changer, experienced, senior or executive, or returning after a break. Years of experience in the target field, the levels to include, and roles to exclude.
3. **Where:** where they live now, the cities they'd work in, whether they'd move for a job (and where to), and whether remote is OK. Also whether they need a work permit or visa sponsorship, if they want that stated.
4. **Languages:** their real level per language, and which required levels should block a job.
5. **Availability:** start date, notice period, hours per week, and an end date if they're a student or on a fixed-term contract. This is the only availability the agent may ever state.
6. **Sources:** which job boards to use, and whether to prefer company career pages.
7. **Projects:** for each project, what they really did and what was measured, so `project-portfolio.md` separates completed, proposed and measured work.
8. **Licences, registrations and certificates:** exact names, numbers only if the user wants them on the CV, and dates. For example a nursing registration, driving licence classes, trade certificates, a bar admission, accounting qualifications, or the recognition of a foreign qualification (and whether it is complete or in progress).
9. **Links:** LinkedIn, portfolio, GitHub, publications, or whatever matters in their field.
10. **Dislikes:** anything they never want in a letter or CV (phrases, old jobs, topics). These become the first lines of `learned-preferences.md`.

## 6. Write the agent files
- Fill each file from `assets/` with the answers, and drop `.example` from the names. Leave nothing as `<PLACEHOLDER>`; if something is unknown, write "not set" and tell the user.
- If the user's market has a notes file in the run skill's `market-notes/` folder, name it in `job-system-config.md`. If not, offer to start one with what they know about their market.

## 7. Field list for the claim checker
Write `config/field-vocab.txt`: 40–80 distinctive tools, software, methods, certifications and licences that are common in the user's target roles, one per line, in lowercase. Draw them from your knowledge of the field and from postings the user shares. Skip ordinary words that appear in normal sentences, and skip anything already in the run skill's `vocab/` folder. Show the user the list and invite additions. This file is not a list of the user's skills; it helps the checker notice when a document claims a tool or licence the user never mentioned, so it works as well for a welder, a nurse or a lawyer as for a marketer.

## 7b. Templates
- Ask for their CV and cover-letter `.docx` templates, or offer `assets/templates/` as a starting point. The example templates are ATS-safe: a single column, no tables, text boxes or headers. Adapt the section headings to the user's field and language (for example add "Licences and certifications" or "Clinical placements", or rename "Selected projects" to "Publications"), keeping the placeholders intact.
- Run `python3 scripts/jobdocs.py check <template>` on each one. If it reports split placeholders, tell the user exactly which ones to delete and retype.

## 7c. German applications (only if the user applies in Germany or to German postings)
Ask, in one short batch, and save the answers under "German applications" in `job-system-config.md`:
- Do you want German documents at all, and is your German good enough for an interview in German?
- **Personal details on the Lebenslauf:** photo, date of birth, nationality? All are optional in Germany and many international employers prefer none, so default to none unless the user wants them.
- **Gehaltsvorstellung:** an annual gross salary range to use only when a posting asks; or "don't state".
- **Work permit wording,** if they want it stated at all, in their exact words.
- **Attachments they have:** Arbeitszeugnisse, certificates. Never create or edit these.

Offer the German templates from `assets/templates/` (`lebenslauf-vorlage.docx`, `anschreiben-vorlage.docx`) and adapt them with the user's details, as in step 7b. The German writing rules are in the run skill's `market-notes/germany.md`.

## 8. Upgrades (offer after the calibration run, one at a time; ask before creating anything)
Explain each upgrade in one or two sentences: what it adds, what it needs and what it costs. Then let the user choose.
- **Documents saved to Drive and a job tracker** (needs the Google Drive and Google Sheets connectors; free).
- **Automatic job search** (needs an Apify account and the Apify connector; free monthly credit, then pay-as-you-go). Walk them through it: create the account, connect Apify in Claude's connector settings, then test with "Scrape 3 jobs from <their main source>".
- **Rejection tracking** (needs the Gmail connector; the agent only reads email, never sends, moves or deletes it).

For the tracker and Drive:
- Ask whether to create a new Google Sheet tracker or use an existing one. With a yes, create it with this header row:
  `date_found | date_posted | title | company | location | source | url | score | reason | resume_doc | language | status | cover_letter | profile_link`
- Name that first tab **Tracker**, freeze the header row, and add a second tab **Summary** with these formulas (column L is `status`, H is `score`, A is `date_found`):

  | Label | Formula |
  |---|---|
  | Jobs found (last 7 days) | `=COUNTIF(Tracker!A2:A,">="&(TODAY()-7))` |
  | To review | `=COUNTIF(Tracker!L2:L,"to review")` |
  | Applied | `=COUNTIF(Tracker!L2:L,"applied")` |
  | Interviews | `=COUNTIF(Tracker!L2:L,"interview")` |
  | Offers | `=COUNTIF(Tracker!L2:L,"offer")` |
  | Rejected | `=COUNTIF(Tracker!L2:L,"rejected")` |
  | Interview rate | `=IFERROR((B5+B6)/(B4+B5+B6+B7),0)` (format as %) |
  | Average score | `=IFERROR(AVERAGE(Tracker!H2:H),0)` |

  The labels go in column A, rows 2–9 (row 1 is a "Summary" heading), and the formulas in column B. If the sheet uses another language or layout, adapt the references and check that each cell shows a number, not an error.
- Ask whether to create the Drive folder for applications. With a yes, create it.
- Write both IDs into `job-system-config.md`.

## 9. Calibration run (the first real result)
Do this before the upgrades in step 8: it is the moment the user sees what the agent can do. Offer a test before any real run: the user pastes one job posting they care about, and you run the document steps of `job-agent-run` on it only (no scraping, no tracker row). Show the CV and letter, then ask:
- "What sounds unlike you?"
- "What is missing, or overstated?"
- "Which story would you have led with?"

Save each answer as a dated rule in `learned-preferences.md`, then redo the documents once to show the change.

## 10. Finish
- Summarise in a few lines what was set up and what is still "not set".
- Explain the two habits that make the agent better over time: give feedback on the documents, and add a story whenever something goes well (see the repo's GUIDE.md).
- Suggest the next step that fits their setup: in Lite mode, "Write my application for this job: <link>"; with Apify, "Scrape 5 jobs from <their main source>".
- Remind them: if they keep the files in a git repo, it must be **private**. Forks of public repos on GitHub are public.
