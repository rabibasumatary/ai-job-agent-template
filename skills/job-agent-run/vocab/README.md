# Tools, skills and licences the claim checker recognises

claimcheck.py loads every .txt file in this folder. If a term from these files
appears in a generated CV or letter but in none of the user's own files, it is
flagged, in any letter case.

Rules for adding terms:
- One term per line, lowercase. Lines starting with # are comments.
- Only distinctive names: tools, software, methods, certifications, licences.
- No ordinary words that also appear in normal sentences ("canvas", "epic",
  "lever", "word", "react"): write the specific form instead
  ("canvas lms", "epic ehr", "react.js").
- One field per file. Missing your profession? Add a file and open a pull request.
