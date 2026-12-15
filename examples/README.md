# Examples (all fictional)

Two made-up applicants show the whole flow in two languages:
- **Alex Example** (this folder): an English application for a marketing working-student job.
- **Alex Muster** ([`de/`](de/)): a German application (Lebenslauf and Anschreiben) for a mechatronics technician job in maintenance.


A complete, made-up applicant, **Alex Example**, so you can see the whole flow and test the scripts. None of this is real data.

| File | What it is |
|---|---|
| `posting.example.txt` | A job posting (Northwind Outdoor GmbH, fictional) |
| `fields.cv.json` | What the agent filled into the CV template for that job |
| `fields.letter.json` | What the agent filled into the cover-letter template |
| `config.alex.md` | Alex's availability and languages (part of the config in a real setup) |

Alex's master CV and story bank are in [`../skills/job-agent-setup/assets/profile/`](../skills/job-agent-setup/assets/profile/), and the templates are in [`../skills/job-agent-setup/assets/templates/`](../skills/job-agent-setup/assets/templates/).

Try the whole check chain (from the repo folder):

```bash
S=skills/job-agent-run/scripts; T=skills/job-agent-setup/assets/templates; P=skills/job-agent-setup/assets/profile
python3 $S/postingguard.py examples/posting.example.txt
python3 $S/jobdocs.py letter $T/letter-template.docx letter.docx examples/fields.letter.json
python3 $S/claimcheck.py letter.docx --source $P/cv.example.md --source $P/story-bank.example.md \
  --source examples/config.alex.md --template $T/letter-template.docx \
  --posting examples/posting.example.txt --allow "Northwind Outdoor GmbH" --allow "Example City"
```
