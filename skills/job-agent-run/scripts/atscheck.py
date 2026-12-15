"""Check a CV the way an applicant tracking system (ATS) reads it.

No dependencies: Python 3.10+ standard library only (reading a PDF needs
`pdftotext` from poppler-utils).

  python3 atscheck.py <cv.docx|cv.pdf> [--keywords "SEO, Google Analytics, Content Planning"]
                      [--headings "Summary, Skills, Experience, Education"]

1. LAYOUT problems (exit code 1): things many ATS parse badly or skip
   * tables, text boxes, images, shapes and multi-column layouts (.docx)
   * text in headers or footers, where contact details are often lost (.docx)
   * no email address or phone number; missing standard section headings
   * icons, emoji or symbol fonts, which come out as garbage or nothing
   * a PDF without a text layer (a scan or an image)

2. WARNINGS (advice, no failure)
   * contact details not near the top; first line isn't your name
   * mixed date formats (08/2023 and Aug 2024 in one CV)
   * link text that hides the address ("LinkedIn" instead of the URL)
   * a file name like "CV_final_v3.pdf" instead of "Firstname-Lastname-CV.pdf"

3. KEYWORDS (with --keywords): which of the posting's key terms the CV covers.
   * Abbreviations and long forms count as the same term (SEO = search engine
     optimisation), as do British and American spellings.
   * Tips: write both forms once; show a skill in an experience bullet, not only
     in the skills list; don't repeat a term so often it looks like stuffing.
   Only add a missing term if you really have that skill. The point is to see
   real gaps and to say true things in the words the employer uses.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import zipfile
from html import unescape

DEFAULT_HEADINGS = ["Summary", "Skills", "Experience", "Education"]
# Accepted alternatives per standard heading (English and German).
HEADING_ALIASES = {
    "summary": ["summary", "profile", "about me", "professional summary", "profil", "kurzprofil", "zusammenfassung", "über mich"],
    "skills": ["skills", "core skills", "key skills", "competencies", "kenntnisse", "kompetenzen", "fähigkeiten",
               "fachkenntnisse", "edv-kenntnisse", "it-kenntnisse", "kernkompetenzen"],
    "experience": ["experience", "professional experience", "work experience", "employment", "work history",
                   "berufserfahrung", "erfahrung", "praxiserfahrung"],
    "education": ["education", "education and training", "ausbildung", "studium", "bildung", "bildungsweg",
                  "ausbildung und studium", "schulbildung"],
    "projects": ["projects", "selected projects", "projekte", "publications", "portfolio"],
    "languages": ["languages", "sprachen", "sprachkenntnisse"],
    "licences": ["licences", "licenses", "certifications", "licences and certifications", "zertifikate",
                 "zertifikate und lizenzen", "weiterbildungen", "qualifikationen"],
}
ALL_HEADINGS = sorted({a for v in HEADING_ALIASES.values() for a in v}, key=len, reverse=True)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"(?<!\w)(?:\+|00)?\d[\d \-/().]{6,}\d(?!\w)")
# Emoji, pictographs, dingbats and private-use (icon font) characters.
STANDARD_BULLETS = "\uF0B7\uF0A7\uF0D8\uF076\uF0A8"
ICON_RE = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿-️]")

# Abbreviation -> long forms. Both directions count as the same keyword.
ABBREVIATIONS = {
    "seo": ["search engine optimisation", "search engine optimization"],
    "sem": ["search engine marketing"], "ppc": ["pay per click", "pay-per-click"],
    "crm": ["customer relationship management"], "erp": ["enterprise resource planning"],
    "kpi": ["key performance indicator"], "kpis": ["key performance indicators"],
    "roi": ["return on investment"], "b2b": ["business to business", "business-to-business"],
    "b2c": ["business to consumer", "business-to-consumer"], "ux": ["user experience"], "ui": ["user interface"],
    "qa": ["quality assurance"], "qc": ["quality control"], "ci/cd": ["continuous integration"],
    "ml": ["machine learning"], "ai": ["artificial intelligence"], "nlp": ["natural language processing"],
    "bi": ["business intelligence"], "etl": ["extract, transform, load", "extract transform load"],
    "api": ["application programming interface"], "gdpr": ["general data protection regulation"],
    "dsgvo": ["datenschutz-grundverordnung"], "pmp": ["project management professional"],
    "okr": ["objectives and key results"], "sla": ["service level agreement"],
    "fp&a": ["financial planning and analysis"], "ap": ["accounts payable"], "ar": ["accounts receivable"],
    "m&a": ["mergers and acquisitions"], "ifrs": ["international financial reporting standards"],
    "gaap": ["generally accepted accounting principles"], "aml": ["anti-money laundering"], "kyc": ["know your customer"],
    "cad": ["computer-aided design", "computer aided design"], "bim": ["building information modelling",
    "building information modeling"], "plc": ["programmable logic controller"], "hvac": ["heating, ventilation",
    "heating ventilation and air conditioning"], "fmea": ["failure mode and effects analysis"],
    "gmp": ["good manufacturing practice"], "glp": ["good laboratory practice"], "sop": ["standard operating procedure"],
    "haccp": ["hazard analysis and critical control points", "hazard analysis critical control point"],
    "icu": ["intensive care unit", "intensive care"], "ed": ["emergency department"], "er": ["emergency room"],
    "cpr": ["cardiopulmonary resuscitation"], "bls": ["basic life support"], "acls": ["advanced cardiac life support"],
    "ehr": ["electronic health record"], "emr": ["electronic medical record"],
    "cbt": ["cognitive behavioural therapy", "cognitive behavioral therapy"],
    "sen": ["special educational needs"], "tefl": ["teaching english as a foreign language"],
    "esl": ["english as a second language"], "hr": ["human resources"], "l&d": ["learning and development"],
    "pr": ["public relations"], "cro": ["conversion rate optimisation", "conversion rate optimization"],
    "sql": ["structured query language"], "aws": ["amazon web services"], "gcp": ["google cloud platform"],
    "osha": ["occupational safety and health"], "hse": ["health, safety and environment", "health and safety"],
    "ehs": ["environment, health and safety"], "lms": ["learning management system"],
    "pos": ["point of sale"], "wms": ["warehouse management system"], "scm": ["supply chain management"],
    # German
    "bwl": ["betriebswirtschaftslehre"], "vwl": ["volkswirtschaftslehre"], "qm": ["qualitätsmanagement"],
    "hgb": ["handelsgesetzbuch"], "ihk": ["industrie- und handelskammer"], "hwk": ["handwerkskammer"],
    "kmu": ["kleine und mittlere unternehmen"], "sps": ["speicherprogrammierbare steuerung"],
    "fisi": ["fachinformatiker für systemintegration"], "fiae": ["fachinformatiker für anwendungsentwicklung"],
    "mfa": ["medizinische fachangestellte", "medizinischer fachangestellter"], "pta": ["pharmazeutisch-technische assistentin",
    "pharmazeutisch-technischer assistent"], "aevo": ["ausbildereignungsverordnung", "ausbildereignungsprüfung"],
}
SPELLING = [("isation", "ization"), ("ise", "ize"), ("yse", "yze"), ("our", "or"), ("licence", "license"),
            ("programme", "program"), ("centre", "center"), ("modelling", "modeling"), ("travelling", "traveling"),
            ("catalogue", "catalog"), ("analogue", "analog")]
MONTH = r"(?:jan|feb|mar|mär|apr|may|mai|jun|jul|aug|sep|sept|oct|okt|nov|dec|dez)[a-zä]*\.?"
DATE_FORMATS = [
    ("MM/YYYY", re.compile(r"\b(?:0?[1-9]|1[0-2])/(?:19|20)\d{2}\b")),
    ("MM.YYYY", re.compile(r"\b(?:0?[1-9]|1[0-2])\.(?:19|20)\d{2}\b")),
    ("Month YYYY", re.compile(r"\b" + MONTH + r"\s+(?:19|20)\d{2}\b", re.I)),
    ("YYYY-MM", re.compile(r"\b(?:19|20)\d{2}-(?:0[1-9]|1[0-2])\b")),
]
BAD_NAME = re.compile(r"(^(cv|resume|résumé|lebenslauf|anschreiben|bewerbung|document|dokument|untitled|unbenannt)$)|final|\bv\d\b|_v\d|copy|kopie|draft|entwurf|\bneu\b|\bnew\b", re.I)


# ---------- reading ----------

def docx_parts(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        body = z.read("word/document.xml").decode("utf8")
        headers = [z.read(n).decode("utf8") for n in names
                   if re.match(r"word/(header|footer)\d*\.xml$", n)]
        rels = z.read("word/_rels/document.xml.rels").decode("utf8") if "word/_rels/document.xml.rels" in names else ""
    return body, headers, rels


def xml_to_text(xml):
    xml = re.sub(r"</w:p>", "\n", xml)
    xml = re.sub(r"<w:tab/>", " ", xml)
    return unescape(re.sub(r"<[^>]+>", "", xml))


def pdf_text(path):
    exe = shutil.which("pdftotext")
    if not exe:
        raise OSError("reading a PDF needs pdftotext (poppler-utils); check the .docx instead")
    out = subprocess.run([exe, "-layout", path, "-"], capture_output=True, text=True, timeout=60)
    if out.returncode != 0:
        raise OSError(out.stderr.strip() or "pdftotext failed")
    return out.stdout


# ---------- layout and parse checks ----------

def docx_problems(body, headers):
    problems = []
    if "<w:tbl>" in body or "<w:tbl " in body:
        problems.append("uses a table: many ATS read table cells in the wrong order")
    if "w:txbxContent" in body:
        problems.append("uses a text box: many ATS skip text boxes entirely")
    if "<w:drawing" in body or "<w:pict" in body:
        problems.append("contains an image or shape: ATS ignore them, so no text should depend on them")
    if re.search(r'<w:cols\b[^>]*w:num="([2-9])"', body):
        problems.append("uses several columns: many ATS read across columns and mix up the lines")
    for h in headers:
        if xml_to_text(h).strip():
            problems.append("has text in a header or footer: move contact details into the body")
            break
    return problems


def heading_lines(lines):
    """Indexes of lines that are section headings."""
    out = []
    for i, l in enumerate(lines):
        s = l.strip().lower().rstrip(":")
        if s and len(s.split()) <= 5 and any(s == a or s.startswith(a + " ") or s.endswith(" " + a) for a in ALL_HEADINGS):
            out.append(i)
    return out


def text_problems(text, wanted_headings):
    problems = []
    if not EMAIL_RE.search(text):
        problems.append("no email address found in the text")
    if not PHONE_RE.search(text):
        problems.append("no phone number found in the text")
    # Word's own bullet glyphs (Symbol/Wingdings private-use codes) are fine for ATS.
    icons = sorted(set(ICON_RE.findall(text)) - set(STANDARD_BULLETS))
    if icons:
        shown = [c if c.isprintable() and not ("\ue000" <= c <= "\uf8ff") else f"U+{ord(c):04X}" for c in icons[:6]]
        problems.append("contains icons, emoji or symbol-font characters (" + " ".join(shown)
                        + "): ATS turn them into garbage or drop them; use words such as \"Phone:\"")
    lines = [l.strip().lower().rstrip(":") for l in text.splitlines() if l.strip()]
    for heading in wanted_headings:
        aliases = HEADING_ALIASES.get(heading.lower(), [heading.lower()])
        if not any(any(l == a or l.endswith(" " + a) or l.startswith(a) for a in aliases) for l in lines):
            problems.append(f'no "{heading}" section heading found')
    return problems


def warnings(text, body="", rels="", filename=""):
    warns = []
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    top = "\n".join(lines[:6])
    if lines and not (EMAIL_RE.search(top) and PHONE_RE.search(top)):
        warns.append("put your email and phone number in the first lines, under your name")
    if lines:
        first = re.sub(r"\s+", " ", lines[0])
        words = first.split()
        if not (1 < len(words) <= 5 and all(w[:1].isupper() for w in words) and not EMAIL_RE.search(first)):
            warns.append(f'the first line should be just your name (found "{first[:40]}")')
    used = [name for name, rx in DATE_FORMATS if rx.search(text)]
    if len(used) > 1:
        warns.append("mixed date formats (" + " and ".join(used) + "): use one format everywhere, e.g. 08/2023")
    if body:
        for m in re.finditer(r"<w:hyperlink\b[^>]*>(.*?)</w:hyperlink>", body, re.S):
            shown = xml_to_text(m.group(1)).strip()
            if shown and "@" not in shown and "." not in shown and "/" not in shown:
                warns.append(f'link text "{shown}" hides the address: ATS read the text, not the link, so write the URL')
                break
    if filename:
        stem = os.path.splitext(os.path.basename(filename))[0]
        if BAD_NAME.search(stem):
            warns.append(f'file name "{os.path.basename(filename)}": when uploading, use something like "Firstname-Lastname-CV.pdf"')
    return warns


# ---------- keywords ----------

def spelling_variants(term):
    out = {term}
    for uk, us in SPELLING:
        for t in list(out):
            if uk in t:
                out.add(t.replace(uk, us))
            if us in t:
                out.add(t.replace(us, uk))
    return out


def learned_pairs(*texts):
    """Pairs written as "Long Form (ABBR)" in the posting or CV."""
    pairs = {}
    for t in texts:
        for m in re.finditer(r"([A-Za-z][A-Za-z&/,-]*(?: [A-Za-z&/,-]+){1,6})\s*\(([A-Z][A-Za-z0-9&/+.-]{1,9})\)", t):
            long_form, abbr = m.group(1).lower(), m.group(2).lower()
            words = long_form.split()
            initials = "".join(w[0] for w in words)
            # keep only the words the abbreviation stands for
            for k in range(len(words)):
                if "".join(w[0] for w in words[k:]).startswith(abbr[:2]):
                    long_form = " ".join(words[k:])
                    break
            pairs.setdefault(abbr, set()).add(long_form)
    return pairs


def variants(keyword, extra_pairs=None):
    k = keyword.lower().strip()
    forms = {k}
    table = {a: set(l) for a, l in ABBREVIATIONS.items()}
    for a, l in (extra_pairs or {}).items():
        table.setdefault(a, set()).update(l)
    if k in table:
        forms |= table[k]
    for a, longs in table.items():
        if k in longs:
            forms.add(a)
            forms |= longs
    return {v for f in forms for v in spelling_variants(f)}


def count(term, low):
    """Whole-word matches, treating singular and plural as the same (KPI = KPIs)."""
    base = term[:-1] if term.endswith("s") and len(term) > 3 else term
    # Longer single words also match at the start of a German compound ("Pneumatik" in "Pneumatiksysteme").
    tail = r"[a-zäöüß]*" if len(base) >= 6 and base.isalpha() else r"(?:s|es)?"
    return len(re.findall(r"(?<![a-z0-9äöüß])" + re.escape(base) + tail + r"(?![a-z0-9äöüß])", low))


def keyword_coverage(text, keywords, extra_pairs=None):
    """(found, missing): a keyword counts as found in any of its forms."""
    low = " " + re.sub(r"\s+", " ", text.lower()) + " "
    found, missing = [], []
    for k in keywords:
        (found if any(count(v, low) for v in variants(k, extra_pairs)) else missing).append(k)
    return found, missing


def keyword_tips(text, keywords, extra_pairs=None):
    """Advice per found keyword: both forms, placement, stuffing."""
    lines = text.splitlines()
    heads = heading_lines(lines)
    skills_txt, other_txt = [], []
    current = None
    for i, l in enumerate(lines):
        if i in heads:
            s = l.strip().lower()
            current = "skills" if any(s == a or s.startswith(a) for a in HEADING_ALIASES["skills"]) else "other"
            continue
        (skills_txt if current == "skills" else other_txt).append(l)
    low_all = " " + re.sub(r"\s+", " ", text.lower()) + " "
    low_other = " " + re.sub(r"\s+", " ", "\n".join(other_txt).lower()) + " "
    tips = []
    for k in keywords:
        forms = variants(k, extra_pairs)
        hits = {v: count(v, low_all) for v in forms}
        total = sum(hits.values())
        if not total:
            continue
        table = {a: set(l) for a, l in ABBREVIATIONS.items()}
        for a, l in (extra_pairs or {}).items():
            table.setdefault(a, set()).update(l)
        k_low = k.lower()
        abbrs = {a for a in table if a in forms}
        longs = forms - abbrs
        if abbrs and longs:
            has_abbr = any(hits.get(a) for a in abbrs)
            has_long = any(hits.get(l) for l in longs)
            if has_abbr != has_long:
                a = sorted(abbrs)[0].upper()
                l = sorted(table.get(sorted(abbrs)[0], longs))[0]
                tips.append(f'"{k}": write both forms once, e.g. "{l} ({a})", so every system matches it')
        if heads and not any(count(v, low_other) for v in forms):
            tips.append(f'"{k}": only in the skills list; if true, show it in an experience bullet too')
        if total > 4:
            tips.append(f'"{k}": used {total} times; more than 3-4 can look like keyword stuffing')
    return tips


def split_list(s):
    return [x.strip() for x in s.split(",") if x.strip()] if s else []


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cv")
    p.add_argument("--keywords", help="comma-separated key terms from the posting")
    p.add_argument("--headings", help="comma-separated section headings to require")
    p.add_argument("--posting", help="the posting text, to learn its abbreviations (optional)")
    a = p.parse_args(argv)
    try:
        if a.cv.lower().endswith(".pdf"):
            body, headers, rels = "", [], ""
            text = pdf_text(a.cv)
        else:
            body, headers, rels = docx_parts(a.cv)
            text = xml_to_text(body)
        posting = open(a.posting, encoding="utf8").read() if a.posting else ""
    except (OSError, KeyError, zipfile.BadZipFile, subprocess.SubprocessError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    problems = []
    if a.cv.lower().endswith(".pdf") and len(text.strip()) < 100:
        problems.append("the PDF has no text layer (a scan or image): ATS can't read it; export it from Word or Docs")
    problems += docx_problems(body, headers) if body else []
    problems += text_problems(text, split_list(a.headings) or DEFAULT_HEADINGS)
    for pr in problems:
        print("LAYOUT:", pr)
    if not problems:
        print("layout: ok (single text flow, readable by ATS)")
    for w in warnings(text, body, rels, a.cv):
        print("WARNING:", w)

    keywords = split_list(a.keywords)
    if keywords:
        pairs = learned_pairs(posting, text)
        found, missing = keyword_coverage(text, keywords, pairs)
        pct = round(100 * len(found) / len(keywords))
        print(f"keywords: {len(found)}/{len(keywords)} covered ({pct}%)")
        if missing:
            print("missing:", ", ".join(missing),
                  "-> add only the ones you really have; the rest are honest gaps")
        for tip in keyword_tips(text, found, pairs):
            print("TIP:", tip)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
