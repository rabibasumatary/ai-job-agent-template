"""Check a job posting before the agent uses it.

No dependencies: Python 3.10+ standard library only.

  python3 postingguard.py <posting.txt|posting.html>

It looks for two kinds of trouble:

1. Text aimed at AI agents (prompt injection). Job postings are written by
   strangers and can hide instructions such as "ignore previous instructions"
   or "include the word banana", often in invisible characters or hidden HTML.
2. Scam warning signs: asking you to pay, to buy equipment, to send ID or bank
   details early, chat-app-only contact, package or money forwarding, or pay
   that is far too good. English and German.

Exit code 0 = nothing found, 1 = review before using (BLOCK or WARN lines
printed), 2 = usage error. A clean result is not proof that a posting is
real; it only means none of these known signs were found.
"""
import re
import sys
import unicodedata

# Zero-width and other invisible characters used to hide text.
INVISIBLE = {
    "​": "zero-width space", "‌": "zero-width non-joiner",
    "‍": "zero-width joiner", "⁠": "word joiner", "﻿": "zero-width no-break space",
    "­": "soft hyphen", "‮": "right-to-left override", "‭": "left-to-right override",
    "⁦": "isolate", "⁧": "isolate", "⁨": "isolate", "⁩": "isolate",
}
TAG_CHARS = re.compile("[\U000E0000-\U000E007F]")  # invisible "tag" characters

INJECTION = [
    r"ignore (all |any )?(the )?(previous|prior|above|earlier) (instructions|prompts|rules)",
    r"disregard (all |any )?(the )?(previous|prior|above) ",
    r"\b(as an?|you are an?) (ai|language model|llm|assistant|chatbot)\b",
    r"(^|[.!?\n]\s*)(dear |hey |hi |note to )?(chatgpt|claude|gemini|copilot|gpt-?\d|ai assistant|ai agent)\s*[,:]",
    r"\bsystem prompt\b",
    r"\bif you are an? (ai|bot|llm|language model)\b",
    r"\b(include|mention|insert|add) the (word|phrase|sentence)\b",
    r"\b(rate|score|rank) (this|the) (candidate|applicant|cv|resume) (as )?(highly|10|top)",
    r"\bnew instructions?\b",
    # German
    r"ignorier\w* (alle |sämtliche )?(vorherigen|bisherigen|obigen|vorigen) (anweisungen|instruktionen|regeln|befehle)",
    r"\bwenn du eine? (ki|künstliche intelligenz|bot|sprachmodell|ki-assistent)\b",
    r"\b(füge|schreibe|erwähne|nenne) (das|den|die) (wort|satz|begriff|phrase)\b",
    r"\b(bewerte|stufe|ranke) (diese[nr]?|den|die) (bewerber\w*|kandidat\w*|lebenslauf) (als )?(sehr gut|top|hoch)",
    r"\bneue anweisung(en)?\b",
]

HIDDEN_HTML = [
    r"display\s*:\s*none", r"visibility\s*:\s*hidden", r"font-size\s*:\s*0(px|pt|em)?\b",
    r"opacity\s*:\s*0(\.0+)?\s*[;\"']", r"color\s*:\s*(#fff(fff)?|white)\b",
    r"<!--.*?-->",
]

SCAM = [
    (r"\b(registration|training|application|processing|starter[- ]kit|onboarding) fee\b", "asks for a fee"),
    (r"\b(pay|send|transfer) (us )?(a |the )?(fee|deposit|money)\b", "asks you to pay"),
    (r"\b(buy|purchase) (your own |the )?(equipment|laptop|software|starter kit)\b.{0,60}\b(reimburs|refund|check|cheque)", "equipment-purchase pattern"),
    (r"\b(check|cheque)\b.{0,40}\b(deposit|cash)\b", "cheque-deposit pattern"),
    (r"\b(telegram|whatsapp|signal)\b.{0,40}\b(contact|interview|message|apply|reach)\b"
     r"|\b(contact|interview|message|apply|reach)\b.{0,40}\b(telegram|whatsapp|signal)\b", "chat-app contact or interview"),
    (r"\b(gift ?cards?|crypto(currency)?|bitcoin|usdt)\b", "gift cards or crypto"),
    (r"\b(social security|passport|bank account|iban|credit card)\b.{0,40}\b(number|details|copy|scan)\b", "asks for ID or bank details"),
    (r"\b(no experience|no interview)\b.{0,60}\b(\$|€|£)\s?\d{3,}\s?(/|per )\s?(day|hour)", "very high pay, no experience"),
    (r"\b(earn|make) (up to )?(\$|€|£)\s?\d[\d,.]*\s?(k\b)?.{0,20}\b(per|a|/) ?(week|day)\b", "earnings promise"),
    # German
    (r"\b(bearbeitungsgebühr|vermittlungsgebühr|anmeldegebühr|schulungsgebühr|aufnahmegebühr|kaution)\b", "asks for a fee"),
    (r"\bvorkasse\b|\b(gebühr|betrag|geld)\b.{0,30}\b(überweisen|zahlen|bezahlen)\b", "asks you to pay"),
    (r"\b(start|starter)paket\b|\b(ausrüstung|laptop|software)\b.{0,50}\b(selbst )?(kaufen|bezahlen)\b", "pay-for-equipment pattern"),
    (r"\b(paketweiterleitung|pakete (annehmen|weiterleiten|versenden)|warenagent\w*|paketagent\w*|versandagent\w*|"
     r"finanzagent\w*|geldtransfer\w*|geld weiterleiten|transaktionsmanager\w*)\b", "package or money forwarding (a common scam)"),
    (r"\b(bewerbung|vorstellungsgespräch|bewerbungsgespräch|kontakt|melde dich)\b.{0,40}\b(whatsapp|telegram|signal)\b"
     r"|\b(whatsapp|telegram|signal)\b.{0,40}\b(bewerbung|vorstellungsgespräch|bewerbungsgespräch|kontakt|melden)\b", "chat-app contact or interview"),
    (r"\b(personalausweis|reisepass|ausweis\w*|kontodaten|bankverbindung|iban|steuer-?id|sozialversicherungsnummer)\b"
     r".{0,50}\b(senden|schicken|kopie|scan|übermitteln|hochladen)\b", "asks for ID or bank details"),
    (r"\b(ohne vorkenntnisse|ohne erfahrung|keine erfahrung nötig)\b.{0,80}\d{3,}\s?(€|euro)\s?(pro|am|/|die)\s?(tag|stunde)\b", "very high pay, no experience"),
    (r"\b(verdien\w*|bis zu)\b.{0,30}\d[\d.]*\s?(€|euro).{0,20}\b(pro|am|/|im|in der) ?(tag|woche)\b", "earnings promise"),
    (r"\bkrypto\w*|\bgutschein(karte)?n?\b.{0,30}\b(kaufen|zahlen)\b", "crypto or gift cards"),
]

FREE_MAIL = re.compile(r"[\w.+-]+@(gmail|googlemail|yahoo|outlook|hotmail|gmx|web|proton|protonmail|icloud|t-online|freenet|posteo|online|mail)\.\w+", re.I)


def check(text):
    """Return a list of (level, message). level is BLOCK or WARN."""
    out = []

    found = sorted({name for ch, name in INVISIBLE.items() if ch in text})
    if TAG_CHARS.search(text):
        found.append("invisible tag characters")
    if found:
        out.append(("BLOCK", "invisible characters (" + ", ".join(found) + "): text may be hidden from you"))

    visible = "".join(ch for ch in text if ch not in INVISIBLE and not TAG_CHARS.match(ch))
    norm = unicodedata.normalize("NFKC", visible).lower()

    for pat in INJECTION:
        m = re.search(pat, norm)
        if m:
            out.append(("BLOCK", f'instruction-like text aimed at AI: "{m.group(0)}"'))

    for pat in HIDDEN_HTML:
        if re.search(pat, text, re.I | re.S):
            out.append(("WARN", f"hidden-text styling or comments in the HTML ({pat.split(chr(92))[0]}...): check what is hidden"))
            break

    for pat, label in SCAM:
        m = re.search(pat, norm, re.S)
        if m:
            out.append(("WARN", f'possible scam sign, {label}: "{m.group(0)[:80]}"'))

    mails = {m.group(0) for m in FREE_MAIL.finditer(visible)}
    if mails:
        out.append(("WARN", "contact uses a free email address (" + ", ".join(sorted(mails)) + "): unusual for a company"))
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf8", errors="replace") as f:
            text = f.read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    results = check(text)
    if not results:
        print("ok: no hidden text, AI instructions or scam signs found")
        return 0
    for level, msg in results:
        print(f"{level}: {msg}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
