# Guide: train your job agent and run it

This agent does not come pre-trained on you. Out of the box it knows **how** to write a good, honest, ATS-friendly application. It doesn't know **you**: your stories, your results, how you sound, or what you'd never say.

The author's agent writes strong applications because it was trained the way this guide describes: by giving it real information, and then correcting its drafts until they read the way recruiters and hiring managers expect. Yours will get there the same way. Plan about **1 hour of setup** and **5–10 minutes of feedback after each of your first few runs**.

> **The rule of thumb:** the agent can only be as good as what you give it. A CV with no results produces tailored CVs with no results. Honest, specific input gives honest, specific output.

**Contents:** [1. Prepare](#part-1--prepare-before-you-start) · [2. Train it](#part-2--train-it-one-time-setup) · [3. What good looks like](#part-3--tell-it-what-good-looks-like) · [4. Feedback](#part-4--give-feedback-that-sticks) · [5. Commands](#part-5--run-the-agent-command-reference) · [6. Example prompts](#part-6--example-prompts-copy-paste-fill-in) · [7. Before you apply](#part-7--before-you-apply-always) · [First week](#your-first-week) · [Troubleshooting](#troubleshooting)

---

## Part 1 — Prepare (before you start)

Collect these first. The setup takes much less time when they're ready.

| What | Why the agent needs it | Tips |
|---|---|---|
| **Your current CV** (PDF, Word or text) | The source of every fact it may use | Include everything, even old roles; the agent picks what fits each job |
| **5–8 real stories** | Cover letters need proof, not adjectives | For each: the situation, what *you* did, and the result. A number if you have one, otherwise a concrete outcome |
| **One text you wrote and liked** (a letter or long email) | So letters sound like you, not like a template | Your own writing, not one an AI wrote for you |
| **Your target roles, cities and level** | For finding and scoring jobs | 2–3 main roles is better than 10 |
| **Your licences and certificates** | Many jobs require them, and the agent may only claim the ones you list | Exact official names and dates, for example a nursing registration, driving licence classes, a trade certificate, CELTA or ACCA |
| **Your real language levels** | Language requirements are the most common reason applications fail | Be strict: "conversational" is not "fluent" |
| **Your availability** | The only availability it will ever state | Start date, notice period, hours per week, and an end date if you're a student or on a fixed-term contract |
| **Your links** | For the letters and the tracker | LinkedIn, portfolio, GitHub |
| **Optional: your Word templates** for the CV and letter | So documents keep your design | One column, no tables or text boxes (ATS can't read them well) |

**Finding your stories.** Ask yourself:
- When did something improve because of me?
- When did I fix a problem under pressure?
- When did I lead or coordinate people?
- What would a former manager or professor praise me for?

---

## Part 2 — Train it (one-time setup)

First install the two skills: it takes 5 minutes, with no tech skills needed (see **Start here** in the [README](README.md)). You don't need to connect anything else yet. Then, in a new Claude chat, type:

```
Set up my job agent
```

Claude will:
1. **Read your CV** and turn it into `cv.md`. Check it carefully: every later document is built from this file.
2. **Run a quality check.** If too few bullets show results, it asks what changed because of your work. Answer with facts. "I don't know the number" is a fine answer; never guess.
3. **Collect your stories**, a few questions at a time.
4. **Take your writing sample** and a few words on how you want to sound.
5. **Ask about targets and rules:** roles, level, cities, languages, availability, job sources, projects and links, plus anything you **never** want in a letter or CV.
6. **Write your agent files.** Claude recommends saving them to a **Job Agent** folder in your Google Drive (one sign-in), so every new chat can read them. You can also keep them in a Claude Project, or just try things out in one chat. In Claude Code they stay in the local `config/` and `profile/` folders.
7. **Check your templates**, or offer the examples.
8. **Offer the upgrades**, one at a time, after your first result: saving to Drive with a job tracker, automatic job search with Apify, and rejection tracking. It explains what each needs and costs, and asks before creating anything.

### The calibration run (don't skip it)

At the end, Claude offers a test. Paste **one real job posting you care about**. It writes a CV and letter for that job only: nothing is scraped and nothing goes into your tracker. Then it asks you three questions:
- What sounds unlike you?
- What is missing or overstated?
- Which story would you have led with?

Answer honestly and specifically. Each answer becomes a rule in `learned-preferences.md`, and Claude redoes the documents so you can see the difference.

---

## Part 3 — Tell it what good looks like

The agent knows general best practice. You know what works in **your** field and market. Share it:

- **Examples that worked.** "Here's the letter that got me the interview at X. Learn from its structure, not its content."
- **What recruiters told you.** "A recruiter said my CV undersold my analytics work. Put more weight on it for data-related roles."
- **Your field's expectations.** "In German corporate jobs, letters should be formal but not stiff." "Agencies want to see a portfolio link in the first paragraph."
- **What the reader should think.** "After reading my letter, a ward manager should think: this nurse can handle our emergency department from week one."
- **Ask it to explain.** "Why did you choose these two projects for this job?" If you disagree with the reason, say so; that becomes a rule too.

Each of these becomes a saved rule, so you only have to say it once.

---

## Part 4 — Give feedback that sticks

After a run, open a few documents and react in the chat. **Specific** feedback becomes a useful rule. **Vague** feedback can't.

| Vague (doesn't help much) | Specific (becomes a good rule) |
|---|---|
| "Make it better" | "The first paragraph is generic. Open with something specific about their product." |
| "Too long" | "Keep letters under 250 words." |
| "Doesn't sound like me" | "Too formal. I write short sentences and I'm direct. Drop 'I would like to express'." |
| "Wrong focus" | "For maintenance roles, lead with the production-line breakdown story, not my apprenticeship." |
| "Bad job" | "Score agency jobs 10 points lower; I prefer in-house." |

Useful phrases:
- `This letter is too formal. Remember that for next time.`
- `Never mention my 2019 internship.`
- `I edited the CV for Acme. Compare it with yours and learn from my changes.`
- `Show me my learned preferences.`
- `Remove the rule about agency jobs.`

The agent **will refuse** rules that make documents dishonest, like "round numbers up" or "say I'm fluent in German". That's on purpose.

**Keep the story bank growing.** Whenever something goes well (a project result, an award, good feedback), tell it: `Add a story: …`.

---

## Part 5 — Run the agent (command reference)

Type these in a Claude chat. Each command is plain language, so change the numbers, cities and filters freely.

### Find jobs and prepare applications
| Command | What happens |
|---|---|
| `Write my application for this job: <job link>` | **Lite mode.** One tailored CV and cover letter, checked, as files in the chat. Needs no extra connections |
| `Write my application for this job:` and paste the posting text | Lite mode, for postings behind a login |
| `Scrape 20 jobs from LinkedIn posted in the last 24 hours` | Finds up to 20 matching jobs, then scores, writes, checks and logs them |
| `Scrape 10 jobs from StepStone and 10 from Indeed` | Several sources in one run |
| `Scrape 20 from this: <search URL>` | Uses your exact job-board search |
| `Find registered nurse jobs in Munich on hospital career pages` | Career pages only, for one city |
| `Scrape 15 jobs from LinkedIn, only English-speaking, skip Easy Apply` | Extra filters |
| `Add this job to my tracker: <job URL>` | One job you found yourself |

### After a run
| Command | What happens |
|---|---|
| `Show me today's best 5 by score` | A shortlist from the tracker |
| `Is this posting legit? <link>` | Checks a posting for hidden text, AI instructions and scam signs |
| `Why did the Acme job score 58?` | The reasoning behind a score |
| `Redo the cover letter for Acme, lead with my event story` | Rewrites one document |
| `Mark Acme as applied` | Updates the tracker status |

### Follow up
| Command | What happens |
|---|---|
| `Who should I follow up with?` | Lists applications with no reply for 10+ days and drafts short follow-ups. **Drafts only**: you send them yourself, at most 2 per job |
| `Read my email and mark rejected jobs` | Finds rejections and updates the tracker. It never replies to, moves or deletes emails |

### Get a human to see it
| Command | What happens |
|---|---|
| `Draft a note to the contact person for Northwind` | A short email or LinkedIn note to the person named in the posting. **Draft only** |
| `Draft a referral request to Sam for the Northwind job` | A friendly, easy-to-decline message to someone you know, with a summary they can forward |

### Interviews
| Command | What happens |
|---|---|
| `Prepare me for my interview at Northwind` | A one-page prep sheet: the company, likely questions, your best story for each, and questions to ask them |
| `Give me a mock interview for Northwind` | Asks one question at a time and gives honest feedback on each answer |

### Get better over time
| Command | What happens |
|---|---|
| `What skills am I missing most?` | The top 5 skill gaps across your tracked jobs, with a 2–6 week plan to close each |
| `Show me my summary` | Jobs found this week, applications, interviews, interview rate and average score (also in the tracker's Summary tab) |

### Train and maintain
| Command | What happens |
|---|---|
| `Train my job agent` | Re-runs parts of the setup, for example after a new job or project |
| `Update my CV: I finished my master's in March 2027` | Updates `cv.md` |
| `Add a story: …` | Adds to your story bank |
| `Show me my learned preferences` | Lists your saved rules |

---

## Part 6 — Example prompts (copy, paste, fill in)

Copy a prompt into a Claude chat, replace everything in `<angle brackets>` with your own details, and send it. You don't have to use these exact words: they're starting points. The more specific and true your details, the better the result.

### Setting up for the first time

The simplest start: attach your CV to the message, then send:

```
Set up my job agent. My CV is attached.
```

With more detail, so setup goes faster:

```
Set up my job agent. My CV is attached.
I'm a <registered nurse with 6 years in emergency care> looking for <ED or ICU nurse jobs>
in <Munich or Hamburg>. I'm open to <moving within Germany>, not remote.
My languages: <English native, German B2>. I can start <1 March 2027>, notice period <2 months>.
Licences: <Registered Nurse (UK, NMC 2019); recognition in Germany in progress since 03/2026>.
```

More starting points, for other situations:

```
Set up my job agent. My CV is attached. I'm an <electrician> with <8 years> of
<residential and commercial installation> looking for <maintenance electrician> jobs
near <Leipzig>. I have a <Gesellenbrief> and a <class B driving licence>.
```

```
Set up my job agent. My CV is attached. I'm changing careers from <teaching> to
<instructional design / L&D>. Please help me find the parts of my experience that
transfer, but don't present me as more experienced in the new field than I am.
```

```
Set up my job agent. I'm a <graduate in mechanical engineering> without much work
experience yet. I don't have a proper CV, so please build one with me step by step.
```

### Telling it your stories

When setup asks for your stories, answer in plain words. You don't need to format anything:

```
Story: our ward had too many medication errors at handover. I suggested a short
checklist, trained the night team on it, and after six months incidents went from
9 to 3 (from the ward's incident log). Shows: patient safety, initiative, training others.
```

```
Story: a production line kept stopping because of a faulty sensor. I traced it to a
loose connector, fixed it, and wrote a check into the weekly maintenance plan.
I don't have exact numbers, but the stoppages stopped.
```

If you don't know a number, say so. The agent will never invent one.

### Your voice

```
Here's a cover letter I wrote myself and liked. Use it to match my tone, not its content.
I want to sound <direct and warm, not stiff>. <paste your letter>
```

### Your first application (no extra accounts needed)

```
Write my application for this job: <job link>
```

If the page needs a login or the link doesn't work, paste the text instead:

```
Write my application for this job. Here's the posting:
<paste the whole job ad>
```

With a specific focus:

```
Write my application for this job: <job link>
Lead with my <ICU handover story>. Write it in <German>, and keep the letter under 250 words.
```

### Applying in German

```
Write my application for this job: <link to a German posting>
Use a German Lebenslauf and Anschreiben, with "Sie". My notice period is <3 months>.
```

```
This posting says "du". Rewrite the Anschreiben with "du", and start with "Hallo <Frau Sommer>,".
```

```
Here's my Arbeitszeugnis: <paste the text>. What does its wording actually mean?
```

### Finding jobs automatically (needs Apify)

```
Scrape 10 jobs from LinkedIn posted in the last 24 hours for <data analyst> roles in
<Berlin>, English-speaking only.
```

```
Find <maintenance electrician> jobs within <50 km of Leipzig> on company career pages,
posted in the last 3 days.
```

```
Scrape 15 jobs from StepStone and Indeed for <accountant (HGB, DATEV)> roles in <Cologne>.
Skip anything that needs a tax-advisor qualification.
```

```
Scrape 20 from this search: <paste your job-board search URL>. Skip Easy Apply jobs.
```

### Giving feedback (this is how it learns)

```
The letter for <Northwind> is too formal. I write shorter sentences and get to the
point. Remember that for next time.
```

```
For <hospital> jobs, always lead with my emergency-care experience, not my studies.
Remember that.
```

```
Never mention my <2019 call-centre job> in applications.
```

```
I edited the CV for <Northwind> myself. Here's my version: <paste or attach>.
Compare it with yours and tell me which rules to save.
```

```
Show me everything you've learned about my preferences so far.
```

### Working with your tracker

```
Show me the 5 best jobs from this week by score, and why each one fits.
```

```
Why did <Northwind> only score 58? What would I need to score higher?
```

```
Mark <Northwind> as applied. Mark <Acme> as interview.
```

```
Read my email and mark rejected jobs in the tracker. Tell me about any interview
invitations or assessments you find, but don't change those.
```

### Interviews

```
I have an interview at <Northwind> on <Thursday> for the <ED nurse> role. Prepare me:
the likely questions, my best story for each, and smart questions to ask them.
```

```
Give me a mock interview for <Northwind>. Ask one question at a time, wait for my
answer, and give me honest feedback before the next question.
```

### Follow-ups and reaching a person

```
Who should I follow up with? Draft short follow-ups for the ones you'd recommend.
```

```
Draft a note to the contact person named in the <Northwind> posting. I've already applied.
```

```
Draft a referral request to <Sam>, a <former colleague> who now works at <Northwind>,
for the <data analyst> job. Keep it short and easy to say no to.
```

### Keeping it up to date

```
Add a story: <what happened, what you did, and the result>.
```

```
Update my CV: I finished my <B2 German course> in <November 2026>.
```

```
My German is <B2> now, and I'm also open to jobs in <Austria>. Update my settings.
```

```
What skills am I missing most for the jobs I'm finding? Give me a plan for the top 3.
```

### When something isn't right

```
This CV sounds generic. Ask me questions to find better, specific examples from my
experience, then redo it.
```

```
You're finding too many senior jobs. I want <junior and mid-level> only. Update my settings.
```

```
Is this posting legit? <job link>
```

## Part 7 — Before you apply (always)

The agent prepares; **you decide and send**. For each job you apply to:
1. **Read the CV and letter in full.** Would you say every sentence out loud in an interview?
2. **Check the flags.** The tracker's `reason` line shows keyword gaps; the claim check has already blocked unsupported claims.
3. **Check names and details:** the company name, the job title, the contact person, and the language of the documents.
4. **Upload the right file:** the agent gives you `Firstname-Lastname-CV.pdf`. Use Word instead only if the posting or form asks for it.
5. **Check the auto-filled fields:** after uploading, many application forms fill in your jobs, dates and education automatically. Fix anything the parser got wrong; this is where silent mistakes happen.
6. **Apply yourself**, then say `Mark <company> as applied`.

---

## Your first week

| Day | Do this | Time |
|---|---|---|
| 1 | Prepare (Part 1), run the setup and the calibration run | ~1 hour |
| 2 | Lite mode for 2–3 jobs you like (`Write my application for this job: <link>`). Read everything and give feedback on each | 20 min |
| 3 | Add the upgrades you want (Drive and tracker, then Apify). Run 5–10 jobs, read the top 3 and give feedback | 20 min |
| 4–7 | Normal runs. Give feedback only when something is off | 5 min |

By the end of the week the documents should need very few edits. If they still do, your stories or CV are probably missing facts: run `Train my job agent`.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| A job was skipped as "suspicious" | The posting had hidden text or instructions aimed at AI. That's a safety feature; apply manually only if you trust the company |
| Letters all sound the same | Add more stories, and give feedback on openings ("each letter must open differently") |
| Documents feel generic | Your CV or stories lack specifics: add results to the story bank |
| It says it can't find my files | Claude app: check the **Job Agent** folder exists in Google Drive and Drive is connected. Claude Code: run it from the repo folder |
| Too few jobs found | Widen the search terms or cities, or allow jobs up to 3 days old |
| Many jobs dropped for language | That's working as intended. If your level improved, update it: `My German is B2 now` |
| A template error mentions "split across text runs" | Open the template, delete that placeholder and retype it in one go |
| The CV runs over one page | Say `Keep CVs to one page: cut the oldest bullets first` |
