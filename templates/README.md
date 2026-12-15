# Templates

Put your own `.docx` templates here (`cv.docx`, `letter.docx`). They are git-ignored because they contain your name and contact details. Fictional, ATS-safe examples are in [`../skills/job-agent-setup/assets/templates/`](../skills/job-agent-setup/assets/templates/): start from those if you like. Claude app users keep their templates in the **Job Agent** folder in Google Drive instead.

## How placeholders work

Type placeholders in capitals inside double brackets, for example `[[SUMMARY]]`. Each one is filled from a JSON file:

| In the JSON | What happens |
|---|---|
| `"SUMMARY": "text"` | `[[SUMMARY]]` is replaced, keeping its formatting |
| `"SKILLS": ["a", "b", "c"]` | the whole paragraph holding `[[SKILLS]]` is repeated once per item (bullets keep their bullet style) |

Rules:
- A list placeholder must be the only text in its paragraph.
- Every placeholder needs a value, and every JSON key must exist in the template, so typos fail loudly.
- **Type each placeholder in one go.** If you edit inside a placeholder later, Word may split it into several text runs and it can't be filled. Delete it and retype it.

Always check a template after editing it:

```bash
python3 skills/job-agent-run/scripts/jobdocs.py check templates/cv.docx
```

## Cover letter (`letter.docx`)

Your letter layout with your name, contact line and signature, plus these placeholders on their own lines:

```
[[DATE]]
[[COMPANY]]
[[LOCATION]]
[[SUBJECT]]
[[GREETING]]
[[BODY]]
Kind regards,
<Your Name>
```

`[[BODY]]` is a list: one item per paragraph. Build it with:

```bash
python3 skills/job-agent-run/scripts/jobdocs.py letter templates/letter.docx "Cover Letter - Acme - Role.docx" letter-fields.json
```

## CV (`cv.docx`)

Build a one-page master CV in the layout from `cv-guidelines.md`. Keep the fixed parts (name, contact line, education, languages) as plain text, and put placeholders where the agent tailors:

```
[[HEADLINE]]
[[SUMMARY]]
[[SKILLS]]               ← list, one skills line per item
[[EXPERIENCE_BULLETS]]   ← list, one bullet per item (add one per job if you have several)
[[PROJECTS]]             ← list, exactly 2 projects
```

You can rename or add placeholders freely; the JSON just has to match. Build it with:

```bash
python3 skills/job-agent-run/scripts/jobdocs.py fill templates/cv.docx "CV - Acme - Role.docx" cv-fields.json
```

## Tips

- Use real bullet lists (Word's bullet button), not typed "•" characters.
- No tables, text boxes, headers or footers: applicant tracking systems read them badly.
- Use A4 paper for European applications.
- After every build, render to PDF and check it's still one page:
  `soffice --headless --convert-to pdf cv.docx && pdfinfo cv.pdf | grep Pages`
