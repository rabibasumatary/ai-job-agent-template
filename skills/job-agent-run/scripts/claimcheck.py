"""Flag claims in a generated CV or cover letter that your own files don't support.

No dependencies: Python 3.10+ standard library only.

  python3 claimcheck.py <generated.docx|.md|.txt> --source cv.md --source story-bank.md
                        [--template letter-template.docx] [--posting posting.txt]
                        [--allow "Acme GmbH" --allow Berlin] [--vocab my-tools.txt]

Six checks. Each flags something in the generated document that none of your
--source files contains:

  NUMBERS     37%, 2023, 600, 7-15
  TOOLS       tools, skills, certifications and licences for every kind of job,
              in any letter case (n8n, AutoCAD, Epic EHR, ACLS, forklift licence,
              IFRS, CELTA): see the vocab/ folder; add your own with --vocab
  TERMS       other capitalised names (HubSpot, SAP) not in your files, the
              posting or --allow
  SENIORITY   strong verbs and titles (led, managed, founded, Head of, Senior)
              that your files never use: catches "supported" -> "led"
  LANGUAGES   a higher level than your files state (German A2 -> "fluent German")
  BORROWED    two- and three-word phrases taken from the posting
              ("paid social", "photo shoots") that your files don't contain

Tools the posting itself asks for are listed separately: naming them is fine
when it describes the job, never as a skill you have. The job title (the posting's first line) may be named, for example in the
subject line. Sentences that admit a gap ("I have not yet run paid campaigns") are skipped
for TOOLS, SENIORITY and BORROWED, because naming a gap honestly is fine.
Text already in --template (your address, signature, headings) and calendar
dates are ignored. The posting never makes a number or a skill "yours".

Exit code 0 = nothing flagged, 1 = something to review, 2 = usage error.
This is a safety net, not a judge: it can't understand every rewording, so read
every document yourself before you send it.
"""
import argparse
import glob
import html
import os
import re
import sys
import zipfile

NUM_RE = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)?(?![A-Za-z])")  # not digits inside words like n8n or GA4
# Capitalised words, CamelCase and acronyms, optionally with digits/+/#/. inside (C#, Node.js, GA4)
TERM_RE = re.compile(r"\b[A-ZÄÖÜ][\w+#.]*[\w+#]|\b[A-Z]\b")

# Ordinary capitalised words that are not claims.
COMMON = set("""
I A An The And Or But If In On At To For Of With By From As Is It My Me We Our You Your
This That These Those Here There When Where While During After Before Since Until
Dear Hello Hi Kind Regards Best Sincerely Yours Thank Thanks Looking Forward Please
Application Bewerbung Subject Working Student Werkstudent Intern Internship Junior Re Cover Letter CV Resume Page Phone Email Mail
Summary Skills Experience Education Projects Languages Professional Core Selected
Profile Contact Tools Marketing Communications Project Independent University Team
January February March April May June July August September October November December
Jan Feb Mar Apr Jun Jul Aug Sep Sept Oct Nov Dec Monday Tuesday Wednesday Thursday Friday
English German French Spanish Native Fluent Basic Intermediate Advanced
Sehr Geehrte Geehrter Damen Herren Mit Freundlichen Grüßen Liebe Lieber
""".split())

# Tools, skills, certifications and licences checked in any letter case come from
# the vocab/ folder next to this script (one file per profession), plus any
# --vocab files the user passes (for example a field list written by setup).
VOCAB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vocab")


def load_vocab(paths=()):
    terms = set()
    files = sorted(glob.glob(os.path.join(VOCAB_DIR, "*.txt"))) + list(paths)
    for f in files:
        with open(f, encoding="utf8") as fh:
            for line in fh:
                t = line.strip().lower()
                if t and not t.startswith("#"):
                    terms.add(t)
    return sorted(terms, key=len, reverse=True)


# Strong verbs and titles: flagged when your own files never use them.
SENIORITY = {
    "led": r"\bled\b|\blead(?:ing|s)?\b(?! generation)", "managed": r"\bmanag(?:ed|ing|es)\b",
    "headed": r"\bhead(?:ed|ing)\b", "directed": r"\bdirect(?:ed|ing)\b", "supervised": r"\bsupervis(?:ed|ing)\b",
    "oversaw": r"\boversaw\b|\boversee(?:ing)?\b", "owned": r"\bown(?:ed|ing)\b",
    "spearheaded": r"\bspearhead(?:ed|ing)\b", "founded": r"\b(?:co-?)?found(?:ed|er|ing)\b",
    "launched": r"\blaunch(?:ed|ing)\b", "established": r"\bestablish(?:ed|ing)\b",
    "Head of": r"\bhead of\b", "Manager": r"\bmanager\b", "Director": r"\bdirector\b", "Senior": r"\bsenior\b",
    "Chief": r"\bchief\b", "Principal": r"\bprincipal\b", "Team Lead": r"\bteam lead\b",
    "leitete": r"\bleitete\b|\bgeleitet\b", "verantwortete": r"\bverantwortet(?:e)?\b",
    "Teamleitung": r"\bteamleit(?:er|erin|ung)\b", "Abteilungsleitung": r"\babteilungsleit(?:er|erin|ung)\b",
    "Projektleitung": r"\bprojektleit(?:er|erin|ung)\b", "Geschäftsführung": r"\bgeschäftsführ(?:er|erin|ung)\b",
    "Führungsverantwortung": r"\b(?:führungs|personal)verantwortung\b", "gründete": r"\bgegründet\b|\bgründete\b",
}

LANGS = ["english", "german", "deutsch", "englisch", "french", "spanish", "italian", "dutch", "portuguese", "polish",
         "russian", "ukrainian", "turkish", "arabic", "persian", "farsi", "hebrew", "hindi", "urdu", "bengali", "punjabi",
         "marathi", "gujarati", "tamil", "telugu", "kannada", "malayalam", "assamese", "bodo", "nepali", "sinhala",
         "chinese", "mandarin", "cantonese", "japanese", "korean", "vietnamese", "thai", "indonesian", "malay", "tagalog",
         "filipino", "swahili", "amharic", "yoruba", "hausa", "igbo", "zulu", "afrikaans", "swedish", "danish",
         "norwegian", "finnish", "icelandic", "czech", "slovak", "hungarian", "romanian", "bulgarian", "serbian",
         "croatian", "bosnian", "slovenian", "albanian", "greek", "lithuanian", "latvian", "estonian", "catalan",
         "basque", "galician", "irish", "welsh", "kurdish", "pashto", "dari", "uzbek", "kazakh", "georgian", "armenian",
         "azerbaijani", "mongolian", "burmese", "khmer", "lao", "sign language", "bsl", "asl", "dgs",
         "französisch", "spanisch", "italienisch", "niederländisch", "portugiesisch", "polnisch", "russisch",
         "ukrainisch", "türkisch", "arabisch", "chinesisch", "japanisch", "koreanisch", "hindi", "griechisch"]
LEVELS = [(r"\bnative\b|\bmother tongue\b|\bmuttersprach\w*", 7), (r"\bc2\b", 6),
          (r"\bfluent\b|\bfließend\b|\bverhandlungssicher\b|\bbusiness[- ]fluent\b|\bproficient\b|\bc1\b", 5),
          (r"\bb2\b|\bupper[- ]intermediate\b|\bconversational\b", 4), (r"\bb1\b|\bintermediate\b", 3),
          (r"\ba2\b|\bbasic\b|\belementary\b|\bgrundkenntnisse\b|\bbasiskenntnisse\b", 2), (r"\ba1\b|\bbeginner\b", 1),
          (r"\bsehr gut\w*", 5), (r"(?<!sehr )\bgut\w*|\bfortgeschritten\w*", 4), (r"\berweitert\w*", 3)]
LEVEL_NAMES = {7: "native", 6: "C2", 5: "fluent/C1", 4: "B2", 3: "B1", 2: "A2/basic", 1: "A1"}

NEGATION = re.compile(r"\b(not yet|no experience|haven't|have not|hasn't|never|don't|do not|lack|learning|"
                      r"would like to learn|keen to learn|eager to learn|noch kein\w*|bisher kein\w*|keine|nicht|möchte\b.{0,40}\blernen|"
                      r"einarbeiten)\b", re.I)
ADDRESSING = re.compile(r"\b(your|you offer|you're offering|ihr|ihre|ihrem|ihren|ihrer|ihnen|euer|eure|euch|bei ihnen|"
                        r"dein|deine|deinem|deinen)\b", re.I)
STOP = set("""a an the and or but of to in on at for with by from as is are be been was were this that these those
your our my their its it we you i they he she will can could would should may might must not no yes very more most
such than then also into about over under per via all any each every some other new own same well just only
und oder der die das den dem des ein eine einen einem einer mit für von zu zum zur im in auf bei aus als ist sind wir du sie""".split())


def read_text(path):
    if path.lower().endswith(".docx"):
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf8")
        xml = re.sub(r"</w:p>", "\n", xml)
        return html.unescape(re.sub(r"<[^>]+>", "", xml))
    with open(path, encoding="utf8") as f:
        return f.read()


MONTHS = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|"
          r"Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?|Januar|Februar|März|Mai|Juni|Juli|"
          r"Oktober|Dezember)")
DATE_RE = re.compile(
    r"\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}\.\d{1,2}\.\d{2,4}\b|"
    r"\b\d{1,2}\.?\s+" + MONTHS + r"\s+\d{4}\b|\b" + MONTHS + r"\s+\d{1,2},?\s+\d{4}\b")


def strip_dates(text):
    return DATE_RE.sub(" ", text)


def norm_num(n):
    return n.replace(",", ".")


def numbers(text):
    return {norm_num(n) for n in NUM_RE.findall(text)}


def terms(text):
    """Capitalised names, skipping ordinary words that are only capitalised because
    they start a sentence or line ("Organised", "Led"). Tools are caught by VOCAB."""
    out = set()
    for m in TERM_RE.finditer(text):
        t = m.group(0).rstrip(".")
        before = text[:m.start()].rstrip(" \t\"'(-•*–")
        at_start = before == "" or before[-1] in ".!?:\n"
        if at_start and t[1:].islower() and t.isalpha():
            continue
        out.add(t)
    return out


GERMAN_WORDS = set("der die das und ich mit für nicht ist eine einen zu von bei sehr ihre ihr sie wir auf als auch im habe bin meine".split())
ENGLISH_WORDS = set("the and i with for not is a an to of at very your you we on as also my have am".split())


def is_german(text):
    words = re.findall(r"[a-zäöüß]+", text.lower())
    de = sum(w in GERMAN_WORDS for w in words)
    en = sum(w in ENGLISH_WORDS for w in words)
    return de >= 3 and de > en


def name_like(t):
    """In German every noun is capitalised, so only treat as a name what looks like one:
    acronyms (SAP), CamelCase (HubSpot), or tokens with digits or symbols (S4, C#)."""
    return (t.isupper() and len(t) >= 2) or any(ch.isupper() for ch in t[1:]) or any(ch.isdigit() or ch in "+#." for ch in t)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def affirmative_text(text):
    """The text without sentences that admit a gap."""
    return "\n".join(s for s in sentences(text) if not NEGATION.search(s))


def has(term, low_text):
    return re.search(r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])", low_text) is not None


def tools_in(low_text, vocab):
    found, taken = [], low_text
    for t in vocab:
        if has(t, taken):
            found.append(t)
            taken = re.sub(r"(?<![a-z0-9])" + re.escape(t) + r"(?![a-z0-9])", " ", taken)
    return set(found)


def language_levels(text):
    """{language: highest level stated}. Each level word is linked to the nearest
    language name in the same line or sentence, so "English native, German B1"
    gives english=native and german=B1."""
    alias = {"deutsch": "german", "englisch": "english", "mandarin": "chinese", "farsi": "persian", "filipino": "tagalog",
             "französisch": "french", "spanisch": "spanish", "italienisch": "italian", "niederländisch": "dutch",
             "portugiesisch": "portuguese", "polnisch": "polish", "russisch": "russian", "ukrainisch": "ukrainian",
             "türkisch": "turkish", "arabisch": "arabic", "chinesisch": "chinese", "japanisch": "japanese",
             "koreanisch": "korean", "griechisch": "greek"}
    out = {}
    for seg in re.split(r"[\n.;•]+", text.lower()):
        langs = [(m.start(), m.end(), alias.get(l, l)) for l in LANGS
                 for m in re.finditer(r"\b" + l + r"(?:kenntnisse|kenntnis|sprachig)?\b", seg)]
        if not langs:
            continue
        # Clauses between commas or bars: "Deutsch C1, Grundkenntnisse in Französisch".
        bounds = [0] + [m.end() for m in re.finditer(r"[,|/]", seg)] + [len(seg) + 1]
        for pat, rank in LEVELS:
            for m in re.finditer(pat, seg):
                mid = (m.start() + m.end()) / 2
                lo = max(b for b in bounds if b <= m.start())
                hi = min(b for b in bounds if b > m.start())
                same_clause = [(a, b, l) for a, b, l in langs if lo <= a < hi]
                dist, lang = min((min(abs(mid - a), abs(mid - b)), l) for a, b, l in (same_clause or langs))
                if dist <= 40:
                    out[lang] = max(out.get(lang, 0), rank)
    return out


def ngrams(text, n):
    words = re.findall(r"[a-zäöüß][a-zäöüß0-9+#/-]*", text.lower())
    for i in range(len(words) - n + 1):
        g = words[i:i + n]
        if g[0] in STOP or g[-1] in STOP or any(len(w) < 3 for w in (g[0], g[-1])):
            continue
        yield " ".join(g)


def analyse(generated, sources, posting="", allow=(), template="", extra_vocab=()):
    """Return a dict of findings: numbers, tools, terms, seniority, languages, borrowed."""
    generated = strip_dates(generated)
    src_text = "\n".join(list(sources) + [template])
    src_low = src_text.lower()
    allow_low = "\n".join(allow).lower()
    ok_low = (src_text + "\n" + posting + "\n" + "\n".join(allow)).lower()
    vocab = sorted(set(load_vocab()) | {v.lower() for v in extra_vocab}, key=len, reverse=True)

    gen_aff = affirmative_text(generated)
    gen_aff_low = gen_aff.lower()

    found = {}
    found["numbers"] = sorted(n for n in numbers(generated) if n not in numbers(src_text))
    unsupported = [t for t in tools_in(gen_aff_low, vocab) if not has(t, src_low) and not has(t, allow_low)]
    post_low = posting.lower()
    found["tools"] = sorted(t for t in unsupported if not has(t, post_low))
    # A tool the posting names, mentioned in a sentence about the employer ("your training to
    # become a technician"), describes the job, not the applicant.
    about_you_low = "\n".join(x for x in sentences(gen_aff) if not ADDRESSING.search(x)).lower()
    found["posting_tools"] = sorted(t for t in unsupported if has(t, post_low) and has(t, about_you_low))
    tool_low = {t.lower() for t in found["tools"] + found["posting_tools"]}
    tool_words = {w for t in tool_low for w in re.findall(r"[a-z0-9+#.]+", t)}
    # A number that is part of a flagged name ("wset level 3") is the same finding.
    found["numbers"] = [n for n in found["numbers"] if n not in tool_words]
    german = is_german(generated)
    found["terms"] = sorted(t for t in terms(generated)
                            if t not in COMMON and t.lower() not in ok_low and t.lower() not in tool_words
                            and (not german or name_like(t)))
    found["posting_terms"] = sorted(
        t for t in terms(gen_aff)
        if t not in COMMON and posting and t.lower() not in src_low and t.lower() in posting.lower()
        and t.lower() not in allow_low and t.lower() not in tool_words and (not german or name_like(t)))
    found["seniority"] = sorted(word for word, pat in SENIORITY.items()
                                if re.search(pat, gen_aff_low) and not re.search(pat, src_low))
    src_lv, gen_lv = language_levels(src_text), language_levels(generated)
    found["languages"] = sorted(
        f"{lang} {LEVEL_NAMES[lv]} (your files: {LEVEL_NAMES.get(src_lv.get(lang), 'no level stated')})"
        for lang, lv in gen_lv.items() if lv > src_lv.get(lang, 0))
    borrowed = set()
    if posting:
        # The job title (the posting's first line, up to a dash) may be named, e.g. in the subject line.
        lines = [l.strip() for l in posting.splitlines() if l.strip()]
        title_low = ""
        if len(lines) > 1 and len(lines[0]) <= 120 and not lines[0].rstrip().endswith("."):
            title_low = re.split(r"\s[–—-]\s|\(", lines[0])[0].lower()
        post_grams = {g for n in (2, 3) for g in ngrams(posting, n) if g not in title_low}
        # Sentences that talk about the employer ("your training offer", "Ihr Angebot") describe
        # the job, not the applicant, so phrases there are not borrowed claims.
        about_you = "\n".join(x for x in sentences(gen_aff) if not ADDRESSING.search(x)).lower()
        for g in post_grams:
            content = [w for w in g.split() if w not in STOP]
            from_own_words = content and all(has(w, src_low) for w in content)
            if has(g, about_you) and not has(g, src_low) and not has(g, allow_low) and not from_own_words:
                borrowed.add(g)
        # Keep the longest phrases only.
        borrowed = {g for g in borrowed if not any(g != o and g in o for o in borrowed)}
        borrowed = {g for g in borrowed if g not in tool_low}
    found["borrowed"] = sorted(borrowed)
    return found


LABELS = [
    ("numbers", "NUMBERS not in your files (check each one)"),
    ("tools", "TOOLS/SKILLS/CERTIFICATES not in your files (remove unless you really have them, then add them to your CV)"),
    ("posting_tools", "TOOLS/SKILLS the posting asks for but your files don't show (fine only when describing the job, never as your skill)"),
    ("seniority", "SENIORITY words your files never use (did you really do this?)"),
    ("languages", "LANGUAGE LEVEL higher than your files state"),
    ("borrowed", "BORROWED phrases from the posting, not in your files (fine only if they describe the job, not you)"),
    ("terms", "TERMS not in your files or the posting"),
    ("posting_terms", "TERMS only the posting mentions (fine for the company, its products or markets; never as your skill)"),
]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("generated")
    p.add_argument("--source", action="append", required=True, help="your own file: master CV, story bank, portfolio, config (repeatable)")
    p.add_argument("--posting", help="the job posting text")
    p.add_argument("--template", help="the template the document was built from (its fixed text is ignored)")
    p.add_argument("--allow", action="append", default=[], help="extra allowed term, e.g. the company name or city")
    p.add_argument("--vocab", action="append", default=[], help="a text file with extra tools, skills or licences to check, one per line (repeatable)")
    a = p.parse_args(argv)

    try:
        gen = read_text(a.generated)
        srcs = [read_text(s) for s in a.source]
        posting = read_text(a.posting) if a.posting else ""
        template = read_text(a.template) if a.template else ""
        extra = [l.strip() for v in a.vocab for l in read_text(v).splitlines()
                 if l.strip() and not l.strip().startswith("#")]
    except (OSError, KeyError, zipfile.BadZipFile) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    found = analyse(gen, srcs, posting, a.allow, template, extra)
    if not any(found.values()):
        print("ok: every number, tool, title and language level was found in your own files")
        return 0
    for key, label in LABELS:
        if found[key]:
            print(f"{label}: " + ", ".join(found[key]))
    return 1


if __name__ == "__main__":
    sys.exit(main())
