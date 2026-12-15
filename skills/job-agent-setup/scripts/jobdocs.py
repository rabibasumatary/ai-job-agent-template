"""Build application documents (.docx) from templates with [[PLACEHOLDERS]].

No dependencies: Python 3.10+ standard library only.

Commands
--------
  python3 jobdocs.py check  <template.docx|dir>
      List the placeholders in a template and warn about any that Word split
      across several text runs (those cannot be filled; retype them in one go).

  python3 jobdocs.py fill   <template.docx|dir> <out.docx> <fields.json>
      Fill any template. In fields.json:
        "KEY": "text"            replaces [[KEY]] inside its paragraph
        "KEY": ["a", "b", ...]   repeats the paragraph holding [[KEY]] once per
                                 item (use for body paragraphs, bullets, skills)
      Every placeholder in the template must get a value, and every key in
      fields.json must exist in the template, so typos fail loudly.

  python3 jobdocs.py letter <template.docx|dir> <out.docx> <fields.json>
      Same as fill, but also checks the cover-letter fields
      DATE, COMPANY, LOCATION, SUBJECT, GREETING and BODY (a list) are present.

  python3 jobdocs.py pack   <unpacked_dir> <out.docx>
      Zip an unpacked .docx folder back into a .docx file.

Afterwards render and check the page count, for example:
  soffice --headless --convert-to pdf out.docx && pdfinfo out.pdf | grep Pages
"""
import json
import os
import re
import shutil
import sys
import tempfile
import zipfile
from xml.sax.saxutils import escape

LETTER_FIELDS = ["DATE", "COMPANY", "LOCATION", "SUBJECT", "GREETING", "BODY"]
DOC_XML = "word/document.xml"

# A paragraph: <w:p> or <w:p ...attributes...> up to its </w:p>.
# Word adds attributes such as w14:paraId, so they must be allowed.
PARA_RE = re.compile(r"<w:p(?:\s[^>]*)?>.*?</w:p>", re.S)
PH_RE = re.compile(r"\[\[([A-Z0-9_]+)\]\]")


class TemplateError(Exception):
    pass


def _read_template(tpl):
    """Return (source, document_xml). source is the .docx path, or None for a folder."""
    if os.path.isdir(tpl):
        path = os.path.join(tpl, DOC_XML)
        if not os.path.exists(path):
            raise TemplateError(f"{tpl} has no {DOC_XML}; is it an unpacked .docx?")
        with open(path, encoding="utf8") as f:
            return None, f.read()
    if not zipfile.is_zipfile(tpl):
        raise TemplateError(f"{tpl} is not a .docx file or an unpacked .docx folder")
    with zipfile.ZipFile(tpl) as z:
        return tpl, z.read(DOC_XML).decode("utf8")


def _visible_text(para_xml):
    return "".join(re.findall(r"<w:t(?:\s[^>]*)?>([^<]*)</w:t>", para_xml))


def check(tpl):
    """Return (placeholders, problems) for a template."""
    _, x = _read_template(tpl)
    found, problems = [], []
    for m in PARA_RE.finditer(x):
        para = m.group(0)
        intact = PH_RE.findall(para)
        found += intact
        text_keys = PH_RE.findall(_visible_text(para))
        for key in text_keys:
            if key not in intact:
                problems.append(f"[[{key}]] is split across text runs; delete it and retype it in one go")
        if "[[" in _visible_text(para) and not text_keys:
            problems.append(f"malformed placeholder in: {_visible_text(para)[:60]!r}")
    return found, problems


def _fill_xml(x, fields):
    keys_in_tpl = set(PH_RE.findall(x))
    missing = sorted(keys_in_tpl - set(fields))
    unknown = sorted(set(fields) - keys_in_tpl)
    if missing:
        raise TemplateError(f"no value given for: {', '.join(missing)}")
    if unknown:
        raise TemplateError(f"not in template (typo?): {', '.join(unknown)}")

    def repl_para(m):
        para = m.group(0)
        keys = PH_RE.findall(para)
        list_keys = [k for k in keys if isinstance(fields[k], list)]
        if len(list_keys) > 1:
            raise TemplateError(f"one paragraph holds several list fields: {list_keys}")
        for k in keys:
            if not isinstance(fields[k], list):
                para = para.replace(f"[[{k}]]", escape(str(fields[k])))
        if list_keys:
            k = list_keys[0]
            return "".join(para.replace(f"[[{k}]]", escape(str(item))) for item in fields[k])
        return para

    x = PARA_RE.sub(repl_para, x)
    left = PH_RE.findall(x)
    if left:
        raise TemplateError(f"placeholders left unfilled (split across runs?): {left}")
    return x


def pack(d, out):
    """Zip an unpacked .docx directory back into a .docx file.
    [Content_Types].xml goes first, as Word expects."""
    if os.path.exists(out):
        os.remove(out)
    names = []
    for root, _, files in os.walk(d):
        for f in files:
            names.append(os.path.relpath(os.path.join(root, f), d))
    names.sort(key=lambda n: (n != "[Content_Types].xml", n))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:
            z.write(os.path.join(d, n), n)


def fill(tpl, out, fields):
    src, x = _read_template(tpl)
    x = _fill_xml(x, fields)
    tmp = tempfile.mkdtemp()
    try:
        work = os.path.join(tmp, "u")
        if src is None:
            shutil.copytree(tpl, work)
        else:
            with zipfile.ZipFile(src) as z:
                z.extractall(work)
        with open(os.path.join(work, DOC_XML), "w", encoding="utf8") as f:
            f.write(x)
        pack(work, out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def letter(tpl, out, fields):
    missing = [k for k in LETTER_FIELDS if k not in fields]
    if missing:
        raise TemplateError(f"cover letter needs: {', '.join(missing)}")
    if not isinstance(fields["BODY"], list) or not fields["BODY"]:
        raise TemplateError("BODY must be a non-empty list of paragraphs")
    fill(tpl, out, fields)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd, args = argv[1], argv[2:]
    need = {"check": 1, "fill": 3, "letter": 3, "pack": 2}
    if cmd not in need or len(args) != need[cmd]:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        if cmd == "check":
            found, problems = check(args[0])
            print("placeholders:", ", ".join(f"[[{k}]]" for k in found) or "none")
            for p in problems:
                print("PROBLEM:", p)
            return 1 if problems else 0
        if cmd == "pack":
            pack(args[0], args[1])
        else:
            with open(args[2], encoding="utf8") as f:
                fields = json.load(f)
            (letter if cmd == "letter" else fill)(args[0], args[1], fields)
        print(f"ok: {args[1]}")
        return 0
    except (TemplateError, OSError, json.JSONDecodeError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
