"""BASIC 2 BASIC - builds the static reference site from the database.

The site is made only of HTML, CSS and JavaScript files: it opens with a
double click on site/index.html (no server needed) and can be published
as it is on any web space.

Usage:
    python build_site.py                       (basic2basic.db -> site/)
    python build_site.py basic2basic.db --output site

Requires Jinja2 and Markdown:  python -m pip install jinja2 markdown

Long text fields (notes, descriptions) are written in Markdown: lists,
tables, `code`, **bold**. Raw HTML in the texts is shown as text.
"""

import argparse
import csv
import html as H
import json
import math
import re
import shutil
import sqlite3
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

try:
    from jinja2 import Environment, FileSystemLoader, select_autoescape
    from markupsafe import Markup, escape
except ImportError:
    sys.exit("Jinja2 is missing: run  python -m pip install jinja2")

try:
    import markdown as markdown_lib
except ImportError:                      # the site is still built, texts stay plain
    markdown_lib = None

from render_syntax import Renderer

FOLDER = Path(__file__).resolve().parent


# ---------------------------------------------------------------------
# Markdown in the text fields
# ---------------------------------------------------------------------
_markdown = None


def md_block(text):
    """Markdown -> HTML (paragraphs, lists, tables). Raw HTML is escaped."""
    global _markdown
    if text is None or str(text).strip() == "":
        return Markup("")
    text = str(text)
    if markdown_lib is None:
        return Markup("<p>") + escape(text).replace("\n", Markup("<br>\n")) + Markup("</p>")
    if _markdown is None:
        _markdown = markdown_lib.Markdown(extensions=["tables", "sane_lists", "fenced_code"], output_format="html")
        _markdown.preprocessors.deregister("html_block")     # no raw HTML blocks
        _markdown.inlinePatterns.deregister("html")          # no raw HTML tags
    return Markup(link_answers(link_keys(link_refs(dialogue_blocks(_markdown.reset().convert(text))))))


DIALOGUE = re.compile(r'<pre><code class="language-dialogue">(.*?)</code></pre>', re.S)


def dialogue_blocks(html):
    """A dialogue between the computer and the user is a fenced block marked dialogue: what the computer says is between
    double braces ({{USER NUMBER--}}), the rest of the line is what the user types (site rule G15)."""
    def block(mt):
        lines = []
        for ln in mt.group(1).rstrip("\n").split("\n"):
            out, pos = [], 0
            for a in re.finditer(r"\{\{(.*?)\}\}", ln):
                if ln[pos:a.start()]:
                    out.append('<code class="typed">%s</code>' % ln[pos:a.start()])
                out.append('<samp class="answer">%s</samp>' % a.group(1))
                pos = a.end()
            if ln[pos:]:
                out.append('<code class="typed">%s</code>' % ln[pos:])
            lines.append("".join(out))
        return '<pre class="dialogue">%s</pre>' % "\n".join(lines)
    return DIALOGUE.sub(block, html) if "language-dialogue" in html else html


ANSWER_MARK = re.compile(r"\{\{([^{}<>]{1,80})\}\}")


def link_answers(html):
    """What the computer answers is written {{READY}} in the texts of the data and shown as an answer (outside <code> and tags)."""
    if "{{" not in html:
        return html
    return "".join(piece if piece.startswith("<") else ANSWER_MARK.sub(r'<samp class="answer">\1</samp>', piece)
                   for piece in _HTML_PIECE.split(html))


KEY_MARK = re.compile(r"\[\[([^\[\]<>]{1,24})\]\]")


_MODIFIERS = {"SHIFT", "CNTL", "CTRL", "CONTROL", "ALT", "ALT MODE", "CMD", "COMMODORE", "FUNC", "FCTN"}


def key_caps(name, title=None):
    """A key or a combination of keys as key caps, one cap for each key: "SHIFT + CNTL + A" and "CNTL-A" are shown as
    <kbd>SHIFT</kbd> + <kbd>CNTL</kbd> + <kbd>A</kbd> (site rule G11). The title, if any, goes on the first cap."""
    name = str(name).strip()
    parts = [x.strip() for x in re.split(r"\s+\+\s+", name) if x.strip()] or [name]
    if len(parts) == 1:
        mt = re.fullmatch(r"([A-Za-z ]{3,8})-(\S{1,3})", name)
        if mt and mt.group(1).strip().upper() in _MODIFIERS:
            parts = [mt.group(1).strip(), mt.group(2)]
    out = []
    for n, x in enumerate(parts):
        t = ' title="%s"' % escape(title) if title and n == 0 else ""
        out.append("<kbd%s>%s</kbd>" % (t, x if "<" in x else escape(x)))
    return Markup(" + ".join(out))


def link_keys(html):
    """A key to press is written [[CR]] in the texts of the data and shown as a key cap (outside <code> and tags);
    a combination ([[SHIFT]] + [[A]]) is one key cap for each key."""
    if "[[" not in html:
        return html
    return "".join(piece if piece.startswith("<") else KEY_MARK.sub(lambda mt: str(key_caps(mt.group(1))), piece)
                   for piece in _HTML_PIECE.split(html))


# References to sources: "[2]" and "[1] pp. 1-2" in a text become a mark whose details (title, author, year, pages)
# show when the cursor is over it. [n] is the source whose id is the first id of the system's block + n; write_page
# sets the block of the page (REFS["base"]) and the sources (REFS["sources"]).
REFS = {"inlink": False, "base": None, "sources": {}, "ranks": {}, "block_machine": {}, "root": ""}
_PG = r"(?:[A-Za-z]-)?\d+[A-Za-z]?|[ivxlcdmIVXLCDM]+\b"                      # a printed page: 12, 12b, A-3, xiv
_LB = r"(?:\d+|[A-Z])(?:\.[A-Za-z0-9]+)*[A-Za-z]?\b"                                     # a label: 4.2, A.2, B
_RG = lambda x: r"(?:%s)(?:\s*[-\u2013]\s*(?:%s))?" % (x, x)
_PART = (r"(?:pp?\.|pp?\b)\s*" + _RG(_PG) + r"(?:\s*,\s*" + _RG(_PG) + r")*"                    # p. 5, pp. 5-7, p. 5, 7 (and the old p 5)
         r"|(?:App|Tab|Fig|Pt|Sh|Col|Fn|Ex|Ln|ch|sec)\.\s*" + _RG(_LB) + r"|(?:ch|chap|chapter|sect?|section)\s*\d+[\w.]*(?:\s*[-\u2013]\s*\d+[\w.]*)?" +   # ch. 3, sec. 4.2, App. A.2, Tab. 5, Ln. 120
         r"|@\s*\$[0-9A-Fa-f]+(?:\s*-\s*\$[0-9A-Fa-f]+)?"                                     # @ $1F3
         r"|\u00a7\s*\d+[\w.]*")
# the grammar of docs/schema/source-references.md: [N] then a locator of parts joined by "; "; the form with no locator stays valid
REF_MARK = re.compile(r"(?<!\[)\[(\d{1,6})\](?!\])(?:[,;]?\s*((?:" + _PART + r")(?:\s*;\s*(?:" + _PART + r"))*))?")
_HTML_PIECE = re.compile(r"(<code[^>]*>.*?</code>|<[^>]+>)", re.S)


def ref_tip(src, pages):
    """The text that shows over a reference: the details of the source and the pages cited."""
    lines = ["<b>%s</b>" % escape(src["title"])]
    who = " \u00b7 ".join(str(x) for x in (src.get("author"), src.get("publisher"), src.get("year")) if x)
    if who:
        lines.append(str(escape(who)))
    if src.get("url"):
        lines.append(str(escape(src["url"])))
    if pages:
        lines.append(str(escape(re.sub(r"\s+", " ", pages))))
    return "<br>".join(lines)


def source_block(sid):
    """First id of the block of ids of the system that a source belongs to (ZX80: 0, Casio: 100000, ...)."""
    return 0 if sid < 100000 else sid // 100000 * 100000


SOURCE_PAREN = re.compile(r"\s*\((?:see\s+)?(?:sources?\s+)(\[\d{1,6}\](?:\s*,\s*\[\d{1,6}\])*(?:[,;]\s*(?:(?:pp?|ch|sect?|sec|App|Tab|Fig|Pt|Sh|Col|Fn|Ex|Ln)\.?\s*[\w.\u2013-]+|@\s*\$[0-9A-Fa-f]+))?)\)(\.?)")


def link_refs(html):
    """Turn the references of an HTML text (outside <code> and tags) into marks with a tip; a number that is
    not a source of the system stays as it is."""
    base = REFS["base"]
    if base is None or "[" not in html:
        return html
    html = SOURCE_PAREN.sub(lambda m: ". " + m.group(1), html)          # "text (source [1])." -> "text. [1]" (rule A17)

    def mark(mt):
        src = REFS["sources"].get(base + int(mt.group(1)))
        if not src:
            return mt.group(0)
        sid = base + int(mt.group(1))
        label = str(REFS["ranks"].get(sid, mt.group(1)))          # the number of the source in the list of its system (rule G13)
        mach = REFS["block_machine"].get(source_block(sid))
        if mach and not REFS["inlink"]:
            return '<a class="ref" href="%smachines/%s.html#source-%s">[%s]<span class="ref-tip">%s</span></a>' % (REFS["root"], mach, label, label, ref_tip(src, mt.group(2)))
        return '<span class="ref" tabindex="0">[%s]<span class="ref-tip">%s</span></span>' % (label, ref_tip(src, mt.group(2)))

    return "".join(piece if piece.startswith("<") else REF_MARK.sub(mark, piece) for piece in _HTML_PIECE.split(html))


_ABBREVIATIONS = {"p", "pp", "e.g", "i.e", "no", "vs", "approx", "etc", "fig", "tab", "cf"}
_NO_SPLIT_START = ("-", "*", "+", "|", "#", ">", "`" * 3, "    ")


def _sentences(text):
    """Split a paragraph at the end of its sentences (not inside quotes `...` or brackets)."""
    out, start, depth, code = [], 0, 0, False
    for i, ch in enumerate(text):
        if ch == "`":
            code = not code
        elif not code and ch in "([":
            depth += 1
        elif not code and ch in ")]":
            depth = max(0, depth - 1)
        elif ch in ".!?" and not code and depth == 0 and text[i + 1:i + 2] == " ":
            word = re.search(r"([\w.]*)$", text[start:i])
            if word and word.group(1).lower() in _ABBREVIATIONS:
                continue
            nxt = text[i + 2:i + 3]
            if nxt and (nxt.isupper() or nxt in "`*($"):
                out.append(text[start:i + 1].strip())
                start = i + 2
    out.append(text[start:].strip())
    return [x for x in out if x]


def _split_top(text, sep):
    """Split at a separator outside `quotes` and brackets."""
    out, start, depth, code = [], 0, 0, False
    for i, ch in enumerate(text):
        if ch == "`":
            code = not code
        elif not code and ch in "([":
            depth += 1
        elif not code and ch in ")]":
            depth = max(0, depth - 1)
        elif ch == sep and not code and depth == 0:
            out.append(text[start:i].strip())
            start = i + 1
    out.append(text[start:].strip())
    return [x for x in out if x]


def lead_rest(text, short=110):
    """A description for a table cell: its first sentence (two if the first is short) and the rest."""
    if not text or not str(text).strip():
        return None, None
    # a fenced block (the dialogue of HELLO) keeps its lines and is never cut into sentences
    fences = re.findall(r"```.*?```", str(text), flags=re.S)
    flat = str(text)
    for n, fnc in enumerate(fences):
        flat = flat.replace(fnc, "\nFENCE%dEND\n" % n, 1)
    sentences = _sentences(" ".join(flat.split()))
    sentences = [re.sub(r"FENCE(\d+)END", lambda mt: "\n\n" + fences[int(mt.group(1))] + "\n\n", x) for x in sentences]
    lead = sentences[0]
    take = 1
    if len(lead) < short and len(sentences) > 1 and len(lead) + len(sentences[1]) < 2 * short:
        lead += " " + sentences[1]
        take = 2
    rest = " ".join(sentences[take:])
    return lead, rest or None


def md_compact(text, short=220):
    """A description that takes little room: its first sentences."""
    if text is None or not str(text).strip():
        return Markup("")
    first = re.split(r"\n\s*\n", str(text).strip())[0]
    return Markup("<p>%s</p>" % md_inline(lead_rest(first, short)[0]))


def md_readable(text, long_paragraph=320, target=230):
    """Markdown for descriptions: a bold label that opens a paragraph becomes a heading of its own,
    and a long paragraph is cut at the end of its sentences into paragraphs of a few lines."""
    if text is None or str(text).strip() == "":
        return Markup("")
    blocks = []
    for block in re.split(r"\n\s*\n", str(text).strip()):
        block = block.strip()
        if not block:
            continue
        if block.startswith(_NO_SPLIT_START) or re.match(r"^\d+[.)] ", block):
            blocks.append(block)
            continue
        label = re.match(r"^\*\*([^*]+?)\*\*[:.]?\s+(.*)$", block, re.S)
        if label:
            blocks.append("**%s**" % label.group(1).strip().rstrip(":."))
            block = label.group(2).strip()
        if len(block) > long_paragraph and "\n" not in block:
            chunk = ""
            for sentence in _sentences(block):
                parts = _split_top(sentence.rstrip("."), ";") if len(sentence) > target else []
                if len(parts) >= 3:          # a long enumeration of clauses: a list
                    if chunk:
                        blocks.append(chunk)
                        chunk = ""
                    blocks.append("\n".join("- " + x[:1].upper() + x[1:] if x[:1] != "`" else "- " + x for x in parts))
                    continue
                if chunk and len(chunk) + len(sentence) > target:
                    blocks.append(chunk)
                    chunk = sentence
                else:
                    chunk = (chunk + " " + sentence).strip()
            if chunk:
                blocks.append(chunk)
        else:
            blocks.append(block)
    html = str(md_block("\n\n".join(blocks)))
    html = re.sub(r"<p><strong>([^<]+)</strong></p>", r'<p class="label">\1</p>', html)
    return Markup('<div class="readable">%s</div>' % html)


def md_of_machine(text, m):
    """Inline Markdown of a text about one machine on a page that is about many (the index): its references are those of the machine."""
    before = REFS["base"]
    REFS["base"] = block_of(m["code"], m["id"], m)
    REFS["inlink"] = True                 # the text is inside a link (a card): a reference there cannot be a link
    try:
        return md_inline(text)
    finally:
        REFS["base"] = before
        REFS["inlink"] = False


def md_inline(text):
    """Like md_block, without the <p> around a single paragraph (for table cells and sentences)."""
    html = str(md_block(text))
    if html.startswith("<p>") and html.endswith("</p>") and html.count("<p>") == 1:
        html = html[3:-4]
    return Markup(html)

# ---------------------------------------------------------------------
# Syntax as HTML: keywords, parameters, literals and notation symbols get
# different classes. The pieces are marked with control characters while
# rendering and turned into <span> at the end, so the spacing logic stays
# the one of render_syntax.
# ---------------------------------------------------------------------
MARKS = {"\x01": "kw", "\x03": "par", "\x05": "lit"}
CLOSERS = {"\x01": "\x02", "\x03": "\x04", "\x05": "\x06"}
ALL_MARKS = "".join(MARKS) + "".join(CLOSERS.values())


def _plain(text):
    return text.translate({ord(c): None for c in ALL_MARKS})


class HtmlRenderer(Renderer):
    def render(self, node):
        kind = node["kind"]
        if kind == "LITERAL":
            return "\x05" + node["text"] + "\x06"
        if kind == "KEYWORD":
            return "\x01" + self.keywords[node["keyword_id"]] + "\x02"
        if kind == "COMMAND":
            return "\x03<" + self.command_names[node["command_ref_id"]] + ">\x04"
        if kind == "PARAMETER":
            p = self.parameters[node["parameter_id"]]
            if p["construct_type_id"] is None or not self.expand:
                if p["construct_type_id"] is not None:
                    self.constructs_used.add(p["construct_type_id"])
                return "\x03" + p["name"] + "\x04"
        return super().render(node)

    def _join(self, pieces):
        out = ""
        for text, attached in pieces:
            if not text:
                continue
            bare, tail = _plain(text), _plain(out)
            needs_space = (
                tail
                and not attached
                and not bare.startswith((",", ";", ")"))
                and not tail.endswith("(")
            )
            out += (" " if needs_space else "") + text
        return out


def syntax_html(text):
    """Turns the marked string into HTML."""
    if text is None:
        return None
    out, i = [], 0
    while i < len(text):
        c = text[i]
        if c in MARKS:
            j = text.index(CLOSERS[c], i)
            out.append(f'<span class="{MARKS[c]}">{escape(text[i + 1:j])}</span>')
            i = j + 1
        elif text.startswith("...", i):
            out.append('<span class="meta">...</span>')
            i += 3
        elif c in "[]<>|":
            out.append(f'<span class="meta">{escape(c)}</span>')
            i += 1
        else:
            out.append(str(escape(c)))
            i += 1
    return Markup("".join(out))


def same_syntax(rendered, original):
    """True if the rendered syntax and the manual's one match (spaces ignored)."""
    if not rendered or not original:
        return None
    norm = lambda s: re.sub(r"\s+", "", s).upper()
    return norm(_plain(rendered)) == norm(original)


# ---------------------------------------------------------------------
# Page addresses (relative to the site root)
# ---------------------------------------------------------------------
SYMBOLS = {"$": "S", "*": "-star-", "/": "-slash-", "+": "-plus-", "-": "-minus-", "=": "-eq-",
           "<": "-lt-", ">": "-gt-", "(": "-lparen-", ")": "-rparen-", '"': "-quote-", ";": "-semicolon-",
           ",": "-comma-", ":": "-colon-", "?": "-question-", "!": "-excl-", "'": "-apos-", ".": "-dot-",
           "^": "-caret-", "\\": "-bslash-", "&": "-amp-", "#": "-hash-"}


def slug(text):
    if not re.search(r"[A-Za-z0-9]", text):          # operators: ** -> star-star
        text = "".join(SYMBOLS.get(c, "-") for c in text)
    else:
        text = text.replace("$", "S")
    return re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-") or "x"


def entry_url(e):
    return f"entries/{slug(e['name'])}-{e['id']}.html"


def block_structures(d):
    """The block structures of the database (tables block_structure and block_structure_part, rule of 2026-12-13), by id:
    {"id", "code", "name", "layer_id", "parts": [{position, role, optional, repeatable, items: [(entry, form|None)]}]},
    and the structures of each dialect (the last layer wins)."""
    if "bs" in _SITE:
        return _SITE["bs"]
    out = {"by_id": {}, "by_dialect": defaultdict(list), "problems": []}
    try:
        for b in d.q("SELECT * FROM block_structure"):
            out["by_id"][b["id"]] = {"id": b["id"], "code": b["code"], "name": b["name"], "layer_id": b["layer_id"], "parts": [],
                                     "description": b["description"]}
        pos = {}
        for r in d.q("SELECT * FROM block_structure_part ORDER BY structure_id, position, id"):
            st = out["by_id"].get(r["structure_id"])
            if st is None:
                continue
            key = (r["structure_id"], r["position"])
            if key not in pos:
                pos[key] = {"position": r["position"], "role": r["role"], "optional": r["optional"], "repeatable": r["repeatable"],
                            "items": []}
                st["parts"].append(pos[key])
            pos[key]["items"].append((d.entries[r["entry_id"]], d.forms.get(r["form_id"])))
        for r in d.q("SELECT dialect_id, block_structure_id FROM v_dialect_block_structure"):
            out["by_dialect"][r["dialect_id"]].append(r["block_structure_id"])
        out["problems"] = d.q("SELECT * FROM v_block_structure_problem")
    except sqlite3.OperationalError:          # database without block structures
        pass
    _SITE["bs"] = out
    return out


def entry_block_structures(d, e):
    """The structures that the entry is part of, in the dialects where the entry is: one item for each structure."""
    bs = block_structures(d)
    seen, out = set(), []
    for did in d.entry_dialects[e["id"]]:
        for sid in bs["by_dialect"].get(did, []):
            st = bs["by_id"][sid]
            if sid in seen or not any(x[0]["id"] == e["id"] for part in st["parts"] for x in part["items"]):
                continue
            seen.add(sid)
            out.append(dict(st, dialects=[d.dialects[x] for x in d.entry_dialects[e["id"]] if sid in bs["by_dialect"].get(x, [])]))
    return out


def entry_structure_blocks(d, e):
    """Section Structures (rule A16): the structures of the entry as each dialect sees them, one block for each distinct structure
    (same name and same parts); the dialects of a block are grouped by family. Block: {"name", "description", "parts", "families"}."""
    groups = {}
    for st in entry_block_structures(d, e):
        sig = (st["name"], tuple((p["role"], p["optional"], p["repeatable"], tuple((x["id"], f["id"] if f else None) for x, f in p["items"]))
                                 for p in st["parts"]))
        g = groups.setdefault(sig, {"name": st["name"], "description": st.get("description"), "parts": st["parts"], "dialects": []})
        g["dialects"] += [x for x in st["dialects"] if x not in g["dialects"]]
        if not g["description"]:
            g["description"] = st.get("description")
    out = []
    for g in groups.values():
        fams = {}
        for x in sorted(g["dialects"], key=lambda x: (x["name"], x["version"] or "")):
            fams.setdefault(x["name"], []).append(x)
        g["families"] = [(fam, [(x, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"]) for x in m],
                          len(m) == 1) for fam, m in fams.items()]
        out.append(g)
    return sorted(out, key=lambda g: (g["name"], g["families"][0][0] if g["families"] else ""))


# Actions of the statements that open or close a block: their pages always have the section Structures (rule A16)
STRUCTURE_ACTIONS = {"FLOW_FOR", "FLOW_NEXT", "FLOW_GOSUB", "FLOW_RETURN", "FLOW_ON_GOSUB", "FN_DEFINE", "FN_END"}


def structure_required(d, e):
    """Whether the entry must have a structure (rule A16): it has an action of a block; the definition of a function (FN_DEFINE) opens
    a block only in the dialects that have a closing keyword (an entry with FN_END): the one-line DEF is not a structure."""
    codes = entry_action_codes(d, e["id"]) & STRUCTURE_ACTIONS
    if "FN_DEFINE" in codes:
        cache = _SITE.setdefault("fn_end_dialects", {})
        for did in d.entry_dialects[e["id"]]:
            if did not in cache:
                cache[did] = any("FN_END" in entry_action_codes(d, r["entry_id"]) for r in d.dialect_entries[did])
        if not any(cache[did] for did in d.entry_dialects[e["id"]]):
            codes = codes - {"FN_DEFINE"}
    return bool(codes)


def example_listing(d, code, dids):
    """The listing of an example (rule A17): the code as typed, the keywords of the dialects in bold, the strings left alone."""
    kws = sorted({d.keywords[k]["text"] for did in dids for k in d.dialect_keywords[did] if d.keywords[k]["text"].replace(" ", "").isalpha()},
                 key=lambda t: -len(t))
    rx = re.compile(r'("[^"\n]*"?)|(?<![A-Za-z0-9$])(%s)(?![A-Za-z0-9$])' % "|".join(re.escape(t) for t in kws)) if kws else None
    def line(ln):
        if rx is None:
            return H.escape(ln)
        return _mark(rx, ln)
    return Markup("\n".join(line(ln) for ln in code.rstrip("\n").split("\n")))


def _mark(rx, ln):
    out, pos = [], 0
    for m in rx.finditer(ln):
        out.append(H.escape(ln[pos:m.start()]))
        out.append('<b class="kw">%s</b>' % H.escape(m.group(2)) if m.group(2) else H.escape(m.group(0)))
        pos = m.end()
    out.append(H.escape(ln[pos:]))
    return "".join(out)


def example_dialogue(code, result):
    """The output of an example as a dialogue (rule A17, G15): RUN typed when the code is a program, what the computer writes as
    answer; for a direct statement the statement is what is typed."""
    if not result:
        return None
    lines = ['<code class="typed">RUN</code>'] if re.match(r"\s*\d+\s", code) else \
            ['<code class="typed">%s</code>' % H.escape(ln) for ln in code.rstrip("\n").split("\n")]
    lines += ['<samp class="answer">%s</samp>' % H.escape(ln) for ln in result.rstrip("\n").split("\n")]
    return Markup('<pre class="dialogue">%s</pre>' % "\n".join(lines))


def entry_example_groups(d, e, forms):
    """Section Examples (rule A17): the examples grouped by form (the example without form belongs to the only form of the
    statement; with several forms it is shown first, as general), the dialects of each example (the dialects of its machine, or all
    those of the entry) grouped by family, the gap "no example" for every form without one. At most 4 for each form (the test)."""
    all_ids = sorted(d.entry_dialects[e["id"]], key=lambda i: (d.dialects[i]["name"], d.dialects[i]["version"] or ""))
    def fams(dids):
        g = {}
        for i in dids:
            g.setdefault(d.dialects[i]["name"], []).append(d.dialects[i])
        return [(fam, [(x, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"]) for x in m],
                 len(m) == 1) for fam, m in g.items()]
    def item(x):
        dids = [r["dialect_id"] for r in d.machine_dialect if r["machine_id"] == x["machine_id"] and r["dialect_id"] in all_ids] if x["machine_id"] else []
        dids = dids or all_ids
        return {"x": x, "all": dids == all_ids and len(all_ids) > 1, "families": fams(dids), "source": d.sources.get(x["source_id"]),
                "listing": example_listing(d, x["code"], dids), "dialogue": example_dialogue(x["code"], x["expected_result"])}
    many = len(forms) > 1
    by_form = defaultdict(list)
    for x in d.examples[e["id"]]:
        by_form[x["form_id"] if (x["form_id"] or many) else (forms[0]["f"]["id"] if forms else None)].append(x)
    groups = []
    if many and by_form.get(None):
        groups.append({"form": None, "title": "General", "items": [item(x) for x in by_form[None]], "gap": False})
    for i, f in enumerate(forms, 1):
        its = by_form.get(f["f"]["id"], [])
        groups.append({"form": f["f"], "title": (f["f"].get("title") or "Form %d" % i) if many else None,
                       "items": [item(x) for x in its], "gap": not its})
    if not forms and by_form.get(None):
        groups.append({"form": None, "title": None, "items": [item(x) for x in by_form[None]], "gap": False})
    elif not forms:
        groups.append({"form": None, "title": None, "items": [], "gap": True})
    return groups


def entry_layer_chain(d, e, replacements):
    """The chain of the entries that redefine one another (rule A20), the oldest first: the entries before this one, this one, the
    entries after it (and those that replace it in a dialect without being linked). Empty when the entry is alone.
    Row: {"entry", "layer", "current", "change", "families"}."""
    before, x = [], e
    while x.get("redefines_id") and x["redefines_id"] in d.entries and d.entries[x["redefines_id"]] not in before:
        x = d.entries[x["redefines_id"]]
        before.insert(0, x)
    after, todo = [], [e]
    while todo:
        cur = todo.pop(0)
        for o in sorted((o for o in d.entries.values() if o.get("redefines_id") == cur["id"]), key=lambda o: (o["layer_id"], o["id"])):
            if o not in after:
                after.append(o)
                todo.append(o)
    for r in replacements:
        if r["entry"] not in after and r["entry"]["id"] != e["id"]:
            after.append(r["entry"])
    chain = before + [e] + after
    if len(chain) == 1:
        return []
    rows = []
    for i, x in enumerate(chain):
        fams = {}
        for did in sorted(d.entry_dialects[x["id"]], key=lambda i: (d.dialects[i]["name"], d.dialects[i]["version"] or "")):
            fams.setdefault(d.dialects[did]["name"], []).append(d.dialects[did])
        change = "Removed" if x.get("operation") == "REMOVE" else ("First definition" if i == 0 and not x.get("redefines_id") else x.get("difference_notes"))
        rows.append({"entry": x, "layer": d.layers[x["layer_id"]], "current": x["id"] == e["id"], "change": change,
                     "families": [(fam, [(y, dialect_name(y) if len(m) == 1 or not y["version"] or dialect_name(y) == y["name"] else y["version"]) for y in m],
                                   len(m) == 1) for fam, m in fams.items()]})
    return rows


def precedence_rows(forms):
    """Row Precedence of an operator (rule A21): one item for each form with a class of operators ({"form", "text", "missing"});
    the grouping (parentheses) has none. Empty when the entry is not an operator."""
    rows = []
    for x in forms:
        c, f = x["op_class"], x["f"]
        if not c:
            continue
        title = (f.get("title") or "Form %s" % f["position"]) if len(forms) > 1 else None
        if f.get("precedence"):
            side = {"LEFT": ", left to right", "RIGHT": ", right to left"}.get(f.get("associativity"), "")
            rows.append({"form": title, "text": "%s%s" % (f["precedence"], side), "missing": False})
        elif c["code"] != "GROUPING":
            rows.append({"form": title, "text": None, "missing": True})
    return rows


def nav_rows(nav):
    """Navigation between the entries (rule A22): the dialects with the same previous and next entry and the same position are
    one row; the rows in the alphabetical order of the family. Row: {"families", "prev", "next", "position", "total"}."""
    groups = {}
    for n in nav:
        key = (n["prev"]["id"] if n["prev"] else None, n["next"]["id"] if n["next"] else None, n["position"], n["total"])
        groups.setdefault(key, {"prev": n["prev"], "next": n["next"], "position": n["position"], "total": n["total"], "dialects": []})["dialects"].append(n["dialect"])
    rows = []
    for g in groups.values():
        fams = {}
        for x in sorted(g["dialects"], key=lambda x: (x["name"], x["version"] or "")):
            fams.setdefault(x["name"], []).append(x)
        g["families"] = [(fam, [(x, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"]) for x in m],
                          len(m) == 1) for fam, m in fams.items()]
        rows.append(g)
    shown = lambda g: "; ".join(("" if alone else fam + " ") + ", ".join(lb for _x, lb in m) for fam, m, alone in g["families"])
    return sorted(rows, key=shown)


def own_entry(d, k, did=None):
    """The entry of the same name as the keyword: the one active in the dialect `did`, or in a dialect of the keyword."""
    want = {did} if did else {x for x in d.dialects if k["id"] in d.dialect_keywords[x]}
    name = k["text"].upper().replace(" ", "")
    for e in sorted(d.entries.values(), key=lambda e: e["id"]):
        if e["name"].upper().replace(" ", "") == name and want & set(d.entry_dialects[e["id"]]):
            return e
    return None


def keyword_uses(d, k, dia):
    """What the column "Used in" of the keywords table of the dialect shows: the structure and the role of the entry of the
    keyword, then the entries of the dialect that use the keyword (once for each name), each with its structure and role."""
    did = dia["id"]
    ke = keyword_entries(d, k)
    roles = lambda e: [(st["name"], part["role"].lower()) for st in entry_block_structures(d, e) if did in [x["id"] for x in st["dialects"]]
                       for part in st["parts"] if any(x[0]["id"] == e["id"] for x in part["items"])]
    own = own_entry(d, k, did)
    used, seen = [], set()
    for e in ke["used_in"]:
        if did not in d.entry_dialects[e["id"]] or e["name"] in seen or (own and e["id"] == own["id"]):
            continue
        seen.add(e["name"])
        used.append((e, roles(e)))
    return {"own_roles": roles(own) if own and did in d.entry_dialects[own["id"]] else [], "used": used}


_KW_CACHE = {}


def keyword_entries(d, k):
    """Entries that use the keyword in their syntax (tree, otherwise the words of the entry name). There are no pages of
    keywords: the keyword leads to its own entry or, if it has none, it lists the entries that use it (site rule A5)."""
    key = (id(d), k["id"])
    if key in _KW_CACHE:
        return _KW_CACHE[key]
    if (id(d), "all") not in _KW_CACHE:
        by_kw = defaultdict(set)
        for fid, kids in d.form_keywords.items():
            for kid in kids:
                by_kw[kid].add(d.forms[fid]["entry_id"])
        with_tree = {d.forms[f]["entry_id"] for f in d.form_keywords}
        by_text = defaultdict(list)
        for kw in d.keywords.values():
            by_text[kw["text"].upper()].append(kw)
        for e in d.entries.values():
            if e["id"] in with_tree:
                continue
            for piece in (x.strip().upper() for x in e["name"].split("...")):
                for kw in by_text.get(piece, []):
                    if any(kw["id"] in d.dialect_keywords[x] for x in d.entry_dialects[e["id"]]):
                        by_kw[kw["id"]].add(e["id"])
        _KW_CACHE[(id(d), "all")] = by_kw
    ids = _KW_CACHE[(id(d), "all")].get(k["id"], set())
    mine = [x for x in ids if d.entries[x]["name"].upper().replace(" ", "") == k["text"].upper().replace(" ", "")]
    others = sorted((d.entries[x] for x in ids if x not in mine), key=lambda e: (e["category_id"], e["name"].upper()))
    own = None
    for x in sorted(mine):          # the entry of the same name that belongs to a dialect of the keyword
        if set(d.entry_dialects[x]) & {did for did in d.dialects if k["id"] in d.dialect_keywords[did]}:
            own = d.entries[x]
            break
    _KW_CACHE[key] = {"own": own, "used_in": others}
    return _KW_CACHE[key]


def keyword_url(k, d=None, here=None, dia=None):
    """Address of what a keyword leads to: its own entry (the one of the dialect `dia`, if given), or None (no pages of
    keywords). `here` = the entry of the page, to avoid a link to the same page."""
    d = d or _SITE["d"]
    own = own_entry(d, k, dia["id"] if dia else None)
    if own is None or (here is not None and own["id"] == here["id"]):
        return None
    return entry_url(own)


def keyword_target(k, dia):
    """Where a keyword leads in the token grid and in the search (rule A5, updated): its own entry; without one, the only entry
    of the dialect that uses it (the tip says which); without one, when several entries use it, the keywords table of the
    dialect ("panel"); when no entry uses it, nothing. Returns {"url", "panel", "tip"}."""
    d = _SITE["d"]
    own = keyword_url(k, d, None, dia)
    if own:
        return {"url": own, "panel": False, "tip": None}
    used = [e for e, _roles in keyword_uses(d, k, dia)["used"]]
    names = sorted({e["name"] for e in used})
    if len(names) == 1:
        return {"url": entry_url(used[0]), "panel": False, "tip": "Used in " + names[0]}
    if names:
        return {"url": None, "panel": True, "tip": "Used in " + ", ".join(names[:6]) + (" and others" if len(names) > 6 else "")}
    return {"url": None, "panel": False, "tip": None}


_SITE = {}


def dialect_url(d):
    return f"dialects/{d['code']}.html"


def diagnostics_url(d):
    return f"dialects/{d['code']}-diagnostics.html"


def machine_url(m):
    return f"machines/{m['code']}.html"


# ---------------------------------------------------------------------
# Reading the database
# ---------------------------------------------------------------------
class SiteData:
    def __init__(self, conn):
        conn.row_factory = sqlite3.Row
        self.conn = conn
        def q(sql, *a):
            rows = [dict(r) for r in conn.execute(sql, a)]
            for r in rows:
                if r.get("location"):          # page and location of a source are two columns (user decision 2026-12-27): one text for the pages
                    r["page"] = place_text(r.get("page"), r["location"])
            return rows
        by_id = lambda rows: {r["id"]: r for r in rows}
        self.q = q

        self.machines = by_id(q("SELECT * FROM machine ORDER BY manufacturer, year, name"))
        # order of the dialects: by name (case-insensitive), then by version in natural order (1.0, 2.0, 10.0; 1st before 2nd edition)
        self.dialects = by_id(sorted(q("SELECT * FROM dialect"),
                                     key=lambda r: ((r["name"] or "").lower(), natural_key(r["version"] or ""), r["id"])))
        self.layers = by_id(q("SELECT * FROM layer"))
        self.categories = by_id(q("SELECT * FROM category ORDER BY id"))
        try:
            self.operator_classes = by_id(q("SELECT * FROM operator_class ORDER BY position, id"))
        except sqlite3.OperationalError:      # database without operator classes
            self.operator_classes = {}
        self.type_classes = by_id(q("SELECT * FROM type_class"))
        self.truth_values = defaultdict(dict)      # dialect_id -> {"TRUE_VALUE": value, "FALSE_VALUE": value}
        try:
            for r in q("SELECT dialect_id, code, value FROM v_dialect_feature_all WHERE code IN ('TRUE_VALUE', 'FALSE_VALUE')"):
                if r["value"] not in (None, "", "None"):
                    self.truth_values[r["dialect_id"]][r["code"]] = r["value"]
        except sqlite3.OperationalError:
            pass
        self.table_kinds = by_id(q("SELECT * FROM table_kind"))
        self.data_types = by_id(q("SELECT * FROM data_type"))
        self.sources = by_id(q("SELECT * FROM source"))
        self.groups = by_id(q("SELECT * FROM action_group ORDER BY name"))
        self.actions = by_id(q("SELECT * FROM action ORDER BY code"))
        self.constructs = by_id(q("SELECT * FROM construct"))
        self.keywords = by_id(q("SELECT * FROM keyword"))
        self.entries = by_id(q("SELECT * FROM entry"))
        self.forms = by_id(q("SELECT * FROM syntax_form ORDER BY entry_id, position"))
        self.parameters = by_id(q("SELECT * FROM parameter ORDER BY id"))
        self.variable_kinds = by_id(q("SELECT * FROM variable_kind"))
        self.parameter_kinds = by_id(q("SELECT * FROM parameter_kind"))
        self.standard_types = by_id(q("SELECT * FROM standard_type")) if self.table_exists("standard_type") else {}
        # parameter types accepted by each parameter (from its nodes, in tree order)
        self.parameter_node_kinds = defaultdict(list)
        for r in q("SELECT parameter_id, parameter_kind_id FROM syntax_node "
                   "WHERE parameter_id IS NOT NULL AND parameter_kind_id IS NOT NULL ORDER BY id"):
            if r["parameter_kind_id"] not in self.parameter_node_kinds[r["parameter_id"]]:
                self.parameter_node_kinds[r["parameter_id"]].append(r["parameter_kind_id"])

        self.machine_dialect = q("SELECT * FROM machine_dialect")
        self.stacks = defaultdict(list)        # dialect -> layers in order
        for r in q("SELECT * FROM dialect_layer ORDER BY position"):
            self.stacks[r["dialect_id"]].append(r)

        # active entries per dialect (layer view)
        self.dialect_entries = defaultdict(list)
        self.entry_dialects = defaultdict(list)
        for r in q("SELECT * FROM v_dialect_entry"):
            self.dialect_entries[r["dialect_id"]].append(r)
            self.entry_dialects[r["entry_id"]].append(r["dialect_id"])

        self.syntax_diff = {}          # why the syntax of the manual differs from the rebuilt one (rule A60); empty without the table
        try:
            for r in q("SELECT * FROM syntax_difference"):
                self.syntax_diff[r["form_id"]] = r
        except sqlite3.OperationalError:
            pass
        self.entry_forms = defaultdict(list)
        for f in self.forms.values():
            self.entry_forms[f["entry_id"]].append(f)
        self.form_parameters = defaultdict(list)
        for p in self.parameters.values():
            if p["form_id"] is not None:
                self.form_parameters[p["form_id"]].append(p)

        self.limits = defaultdict(list)
        for r in q("SELECT * FROM parameter_limit ORDER BY machine_id IS NOT NULL, id"):
            self.limits[r["parameter_id"]].append(r)
        self.allowed_values = defaultdict(list)
        for r in q("SELECT * FROM allowed_value ORDER BY id"):
            self.allowed_values[r["parameter_id"]].append(r)

        self.form_actions = defaultdict(list)
        self.action_forms = defaultdict(list)
        for r in q("SELECT * FROM form_action"):
            self.form_actions[r["form_id"]].append(r)
            self.action_forms[r["action_id"]].append(r)

        # note of an action of a form for one dialect (last layer wins); fallback form_action.notes
        self.fa_notes = {}
        try:
            for r in q("SELECT * FROM v_dialect_form_action_note"):
                self.fa_notes[(r["dialect_id"], r["form_id"], r["action_id"])] = r["notes"]
        except sqlite3.OperationalError:          # database without the table
            pass

        self.tokens = defaultdict(list)
        for r in q("SELECT * FROM token ORDER BY machine_id IS NOT NULL, machine_id, hex_value"):
            self.tokens[r["keyword_id"]].append(r)
        self.abbreviations = defaultdict(list)
        for r in q("SELECT * FROM abbreviation ORDER BY machine_id IS NOT NULL, machine_id"):
            self.abbreviations[r["keyword_id"]].append(r)

        self.examples = defaultdict(list)
        for r in q("SELECT * FROM example ORDER BY entry_id, position"):
            self.examples[r["entry_id"]].append(r)
        self.references = q("SELECT * FROM reference")
        self.fact_src = defaultdict(list)          # fact_source: the sources of a row, by (table, id) or (table, row_key); empty without the table
        try:
            for r in q("SELECT * FROM fact_source ORDER BY id"):
                self.fact_src[(r["table_name"], r["row_id"] if r["row_id"] is not None else r["row_key"])].append(r)
        except sqlite3.OperationalError:
            pass
        self.keyboards = defaultdict(list)          # keyboards of a machine (user decision 2026-12-28); empty without the table or rows
        self.eff_keys = {}          # keyboard id -> {key_code id: id of the keyboard the row comes from} (v_effective_key)
        try:
            for r in q("SELECT * FROM keyboard ORDER BY machine_id, is_default DESC, id"):
                self.keyboards[r["machine_id"]].append(r)
            for r in q("SELECT keyboard_id, key_code_id, source_keyboard_id FROM v_effective_key"):
                self.eff_keys.setdefault(r["keyboard_id"], {})[r["key_code_id"]] = r["source_keyboard_id"]
        except sqlite3.OperationalError:
            pass
        self.entry_sources = defaultdict(list)          # the sources of an entry: fact_source rows of the table "entry" (entry_source is deprecated)
        for (tn, rid), rows in self.fact_src.items():
            if tn == "entry":
                for r in rows:
                    self.entry_sources[rid].append({"entry_id": rid, "source_id": r["source_id"], "notes": r["notes"],
                                                    "page": place_text(r["page"], r["location"]) or None})
        self.colors = defaultdict(list)
        for r in q("SELECT * FROM color ORDER BY code"):
            self.colors[r["machine_id"]].append(r)
        self.attributes = defaultdict(list)
        for r in q("SELECT * FROM attribute ORDER BY position, id"):
            self.attributes[r["machine_id"]].append(r)

        # tables that always exist, their state, and the one-off tables
        self.table_kinds_ordered = q("SELECT * FROM table_kind ORDER BY position, id")
        self.table_status = {}
        for r in q("SELECT * FROM table_status"):
            owner = ("L", r["layer_id"]) if r["layer_id"] is not None else ("M", r["machine_id"])
            self.table_status[(r["table_kind_id"],) + owner] = r

        # keywords of each dialect, and keywords used by each form (from the nodes)
        self.dialect_keywords = defaultdict(list)
        for r in q("SELECT * FROM v_dialect_keyword"):
            self.dialect_keywords[r["dialect_id"]].append(r["keyword_id"])
        self.form_keywords = defaultdict(list)
        for r in q("SELECT form_id, keyword_id FROM syntax_node "
                   "WHERE form_id IS NOT NULL AND keyword_id IS NOT NULL ORDER BY id"):
            if r["keyword_id"] not in self.form_keywords[r["form_id"]]:
                self.form_keywords[r["form_id"]].append(r["keyword_id"])

        # procedures, firmware commands, and everything that carries out an action (v_action_cover)
        self.procedures, self.firmwares, self.firmware_commands = {}, {}, {}
        self.steps = defaultdict(list)
        self.command_actions = defaultdict(list)
        self.procedure_actions = defaultdict(list)
        self.fw_access = defaultdict(list)       # firmware id -> accesses (CARD, CALL, CALL_SELECT)
        try:
            self.cover = q("SELECT * FROM v_action_cover")
            self.procedures = by_id(q("SELECT * FROM procedure ORDER BY name"))
            self.firmwares = by_id(q("SELECT * FROM firmware ORDER BY machine_id, code"))
            self.firmware_commands = by_id(q("SELECT * FROM firmware_command ORDER BY firmware_id, position"))
            for r in q("SELECT * FROM procedure_step ORDER BY procedure_id, position"):
                self.steps[r["procedure_id"]].append(r)
            for r in q("SELECT * FROM procedure_action"):
                self.procedure_actions[r["procedure_id"]].append(r)
            for r in q("SELECT * FROM firmware_command_action"):
                self.command_actions[r["firmware_command_id"]].append(r)
            try:
                for r in q("SELECT * FROM firmware_access ORDER BY firmware_id, id"):
                    self.fw_access[r["firmware_id"]].append(r)
            except sqlite3.OperationalError:      # database without access modes
                pass
        except sqlite3.OperationalError:          # database without procedures or firmware: entries only
            self.procedures, self.firmwares, self.firmware_commands = {}, {}, {}
            self.cover = []
            no_effect = {a["id"] for a in self.actions.values() if a["code"] == "SYS_NO_EFFECT"}
            for r in q("SELECT * FROM form_action"):
                if r["action_id"] in no_effect:          # a token with no effect is never an equivalence
                    continue
                f = self.forms[r["form_id"]]
                for did in self.entry_dialects[f["entry_id"]]:
                    self.cover.append({"dialect_id": did, "machine_id": None, "action_id": r["action_id"],
                                       "kind": "ENTRY", "entry_id": f["entry_id"], "form_id": f["id"],
                                       "procedure_id": None, "firmware_command_id": None,
                                       "coverage": r["coverage"], "notes": r["notes"],
                                       "verified": None, "evidence": None})
        # what a firmware has besides its commands (each table only if the database has it)
        self.fw_ignored, self.fw_keys, self.fw_states = defaultdict(list), defaultdict(list), defaultdict(list)
        self.fw_command_states = defaultdict(dict)                 # command id -> state id -> row
        self.fw_kinds, self.kind_marks = defaultdict(list), defaultdict(list)
        self.has_command_trees = False
        for table, store, key, order in (("firmware_ignored_code", self.fw_ignored, "firmware_id", "first_code"),
                                         ("firmware_input_key", self.fw_keys, "firmware_id", "code"),
                                         ("firmware_state", self.fw_states, "firmware_id", "id")):
            try:
                for r in q("SELECT * FROM %s ORDER BY %s" % (table, order)):
                    store[r[key]].append(r)
            except sqlite3.OperationalError:
                pass
        try:
            for r in q("SELECT * FROM firmware_command_state"):
                self.fw_command_states[r["firmware_command_id"]][r["state_id"]] = r
        except sqlite3.OperationalError:
            pass
        try:
            for r in q("SELECT * FROM parameter_kind WHERE firmware_id IS NOT NULL ORDER BY firmware_id, id"):
                self.fw_kinds[r["firmware_id"]].append(r)
            for r in q("SELECT * FROM parameter_kind_base_mark ORDER BY parameter_kind_id, radix"):
                self.kind_marks[r["parameter_kind_id"]].append(r)
        except sqlite3.OperationalError:
            pass
        try:
            self.has_command_trees = bool(q("SELECT 1 FROM pragma_table_info('syntax_node') WHERE name = 'firmware_command_id'"))
        except sqlite3.OperationalError:
            pass
        # standard names of the ASCII control codes (only for machines with char_encoding ASCII or ASCII_BIT7)
        try:
            self.ascii_control = {}
            for r in q("SELECT * FROM ascii_control"):
                r = dict(r)
                r["title"] = "ASCII control code %s: %s%s" % (r["abbreviation"], r["name"],
                                                              " (also %s)" % r["aliases"] if r["aliases"] else "")
                self.ascii_control[r["code"]] = r
        except sqlite3.OperationalError:          # database without the table
            self.ascii_control = {}
        self.cover_by_action = defaultdict(list)
        for r in self.cover:
            self.cover_by_action[r["action_id"]].append(r)

        self.renderer = HtmlRenderer(conn)
        self.renderer_expanded = HtmlRenderer(conn, expand=True)

    # --- ASCII names ----------------------------------------------------
    def ascii_name(self, machine_id, code):
        # standard name of the control code (computed on code & $7F), only if the machine uses ASCII
        m = self.machines.get(machine_id)
        if code is None or not m or m.get("char_encoding") not in ("ASCII", "ASCII_BIT7"):
            return None
        return self.ascii_control.get(code & 0x7F)

    # --- what carries out an action ---------------------------------------
    def cover_item(self, r):
        # a row of v_action_cover, ready for the templates
        item = {"kind": r["kind"], "dialect": self.dialects[r["dialect_id"]], "coverage": r["coverage"],
                "notes": r["notes"], "machine": self.machines.get(r["machine_id"]),
                "entry": None, "form": None, "procedure": None, "steps": [], "command": None,
                "firmware": None, "evidence": r["evidence"], "verified": r["verified"],
                "link_evidence": r.get("link_evidence")}          # evidence of the link to the action (form_action, procedure_action, firmware_command_action)
        if r["kind"] == "ENTRY":
            item["entry"] = self.entries[r["entry_id"]]
            item["form"] = self.forms[r["form_id"]]
        elif r["kind"] == "PROCEDURE":
            item["procedure"] = self.procedures[r["procedure_id"]]
            item["steps"] = self.steps[r["procedure_id"]]
        else:
            item["command"] = self.firmware_commands[r["firmware_command_id"]]
            item["firmware"] = self.firmwares[item["command"]["firmware_id"]]
        return item

    # --- layers ------------------------------------------------------
    def winning_entry(self, dialect_id, name, category_id):
        """Entry that wins in the dialect (even if REMOVE), or None."""
        position = {s["layer_id"]: s["position"] for s in self.stacks[dialect_id]}
        candidates = [e for e in self.entries.values()
                      if e["layer_id"] in position and e["name"].upper() == name.upper()
                      and e["category_id"] == category_id]
        return max(candidates, key=lambda e: position[e["layer_id"]], default=None)

    def fs_over(self, table, row):
        """The source of a row comes from fact_source only (user decision 2026-12-27): the columns source_id, page, location of the row are
        set from its first source (lowest number in the references list); without a source they are empty."""
        rows = self.fact_src.get((table, row.get("id")), []) if row.get("id") is not None else []
        rows = sorted(rows, key=lambda r: (REFS["ranks"].get(r["source_id"], 10 ** 9), r["id"]))
        row["source_id"] = rows[0]["source_id"] if rows else None
        row["page"] = (place_text(rows[0]["page"], rows[0]["location"]) or None) if rows else None
        row["location"] = None
        return row

    def fs_apply_all(self):
        for fl in self.entry_forms.values():
            for r in fl:
                self.fs_over("syntax_form", r)
        for el in self.examples.values():
            for r in el:
                self.fs_over("example", r)
        for r in self.procedures.values():
            self.fs_over("procedure", r)
        for r in self.firmware_commands.values():
            self.fs_over("firmware_command", r)

    def fact_marks(self, pairs):
        """A57: the sources of rows kept in fact_source, as [[label, tip], ...] for the popups: label = the number of the source in its system
        (rule G13), tip = title, author, year and the place ("p. 52 · Fig. 7-12"). pairs = [(table, id or row_key), ...]; one entry for each
        distinct source and place; sorted by number."""
        seen, out = set(), []
        for pair in pairs:
            if pair[1] is None:
                continue
            for r in self.fact_src.get(tuple(pair), []):
                src = REFS["sources"].get(r["source_id"]) or self.sources.get(r["source_id"])
                where = place_text(r["page"], r["location"])
                if not src or (r["source_id"], where) in seen:
                    continue
                seen.add((r["source_id"], where))
                tip = " \u00b7 ".join(str(x) for x in (src.get("title"), src.get("author"), src.get("year")) if x)
                out.append((REFS["ranks"].get(r["source_id"], 10 ** 9), [str(REFS["ranks"].get(r["source_id"], r["source_id"])), tip + (" \u00b7 " + where if where else "")]))
        return [x[1] for x in sorted(out, key=lambda x: x[0])]

    def name_convention(self, dialect_id):
        """Naming convention for the control codes without a name (A53): column control_name_fallback of the layers of the dialect, the
        last layer that states it wins; None when the database has no such column or no layer states it."""
        if not hasattr(self, "_name_conv"):
            self._name_conv = {}
        if dialect_id not in self._name_conv:
            conv = None
            try:
                for r in self.q("SELECT l.control_name_fallback AS c FROM dialect_layer dl JOIN layer l ON l.id = dl.layer_id "
                                "WHERE dl.dialect_id = ? ORDER BY dl.position", dialect_id):
                    conv = r["c"] or conv
            except sqlite3.OperationalError:
                pass
            self._name_conv[dialect_id] = conv
        return self._name_conv[dialect_id]

    def feature_text(self, kind_id, value):
        """Closed lists of the features (user decision 2026-12-27, A49): for a kind with value_mode LIST the value is the code of
        feature_value and the site shows its text; a FREE kind, or a value that is not a code (data not migrated yet), is shown as it is."""
        if not hasattr(self, "_feature_texts"):
            try:
                self._feature_texts = {(r["feature_kind_id"], r["code"]): r["text"] for r in self.q("SELECT feature_kind_id, code, text FROM feature_value")}
            except sqlite3.OperationalError:          # database before the closed lists
                self._feature_texts = {}
        return self._feature_texts.get((kind_id, value), value)

    def parties(self, view_sql, key):
        """Producers and developers of a dialect (view v_dialect_party) or a layer (table layer_party): {"PRODUCER": [{"name", "url"}], "DEVELOPER": [...]},
        or None when it has none (the old text of the author is the fallback; user decision 2026-12-27)."""
        if not hasattr(self, "_party_codes"):
            try:
                self._party_codes = {r["id"]: r["code"] for r in self.q("SELECT id, code FROM party")}
            except sqlite3.OperationalError:
                self._party_codes = {}
        try:
            rows = self.q(view_sql, key)
        except sqlite3.OperationalError:          # database before the parties of the layers
            return None
        out = {"PRODUCER": [], "DEVELOPER": []}
        for r in rows:
            out[r["role"]].append({"name": r["party_name"],
                                   "url": "lineage/party-%s.html" % slug(self._party_codes[r["party_id"]]) if r["party_id"] in self._party_codes else None})
        return out if out["PRODUCER"] or out["DEVELOPER"] else None

    def feature_evidence(self):
        """{feature id: evidence} (column new on 2026-12-27; empty before)."""
        if not hasattr(self, "_feature_ev"):
            try:
                self._feature_ev = {r["id"]: r["evidence"] for r in self.q("SELECT id, evidence FROM feature WHERE evidence IS NOT NULL")}
            except sqlite3.OperationalError:
                self._feature_ev = {}
        return self._feature_ev

    def active(self, view, column, dialect_id):
        return [r[column] for r in self.q(f"SELECT {column} FROM {view} WHERE dialect_id = ?",
                                          dialect_id)]

    @property
    def internal_token_by_id(self):
        if not hasattr(self, "_internal_tokens"):
            try:
                self._internal_tokens = {r["id"]: r for r in self.q("SELECT * FROM internal_token")}
            except sqlite3.OperationalError:          # database without internal tokens
                self._internal_tokens = {}
        return self._internal_tokens

    def color_rgb(self, color_id):
        """'#RRGGBB' of a color row, or None."""
        if color_id is None:
            return None
        if not hasattr(self, "_color_rgb"):
            try:
                self._color_rgb = {r["id"]: r["rgb"] for r in self.q("SELECT id, rgb FROM color")}
            except sqlite3.OperationalError:
                self._color_rgb = {}
        return self._color_rgb.get(color_id)

    def color_name(self, color_id):
        if color_id is None:
            return None
        if not hasattr(self, "_color_name"):
            try:
                self._color_name = {r["id"]: r["name"] for r in self.q("SELECT id, name FROM color")}
            except sqlite3.OperationalError:
                self._color_name = {}
        return self._color_name.get(color_id)

    def charset_cuts(self):
        """{charset id: (rows, video standard)}: the rows that the video hardware shows when they are fewer than the glyph's
        (table charset_display: COMX-35 NTSC shows 8 of 9); the rest of the glyph is dimmed in the tables."""
        try:
            rows = self.q("SELECT cd.charset_id, cd.video_standard, cd.rows_displayed, c.height FROM charset_display cd "
                          "JOIN charset c ON c.id = cd.charset_id")
        except sqlite3.OperationalError:          # database without the table
            return {}
        out = {}
        for r in rows:
            if r["rows_displayed"] < r["height"] and (r["charset_id"] not in out or r["rows_displayed"] < out[r["charset_id"]][0]):
                out[r["charset_id"]] = (r["rows_displayed"], r["video_standard"])
        return out

    def charset_standards(self):
        """{charset id: [[video standard, rows shown], ...]} for the sets that the video standards show with a different number
        of rows (COMX-35: PAL 9, NTSC 8); the longest first. The popup of a glyph draws it for each standard (rule A45)."""
        try:
            rows = self.q("SELECT charset_id, video_standard, rows_displayed FROM charset_display ORDER BY charset_id, rows_displayed DESC, video_standard")
        except sqlite3.OperationalError:
            return {}
        by = defaultdict(list)
        for r in rows:
            by[r["charset_id"]].append([r["video_standard"], r["rows_displayed"]])
        return {k: v for k, v in by.items() if len({x[1] for x in v}) > 1}

    def charset_colors(self):
        """Colour of the character sets drawn in colour: only color_mode row_bits or glyph with a default palette.
        Returns ({charset id: html attributes for the table}, {charset id: legend}); empty without the data."""
        attrs, legends = {}, {}
        try:
            sets = self.q("SELECT * FROM charset WHERE color_mode IN ('row_bits', 'glyph') AND default_palette_id IS NOT NULL")
        except sqlite3.OperationalError:          # database without colour in the character sets
            return attrs, legends
        for cs in sets:
            pal = self.q("SELECT * FROM palette WHERE id = ?", cs["default_palette_id"])
            ents = self.q("SELECT e.*, c.name AS color_name, c.rgb, c.rgb_source, c.code AS color_code "
                          "FROM palette_entry e JOIN color c ON c.id = e.color_id WHERE e.palette_id = ? ORDER BY e.idx",
                          cs["default_palette_id"])
            if not pal or not any(e["rgb"] for e in ents):
                continue
            def bits(text):
                hi, _, lo = (text or "").partition("-")
                return int(hi), int(lo or hi)
            a = ""
            if cs["color_mode"] == "row_bits":
                dhi, dlo = bits(cs["dot_bits"])
                chi, clo = bits(cs["color_bits"])
                size = max(e["idx"] for e in ents) + 1
                rgb = [None] * size
                for e in ents:
                    rgb[e["idx"]] = e["rgb"]
                a = (' data-dot-hi="%d" data-dot-lo="%d" data-color-hi="%d" data-color-lo="%d" data-palette="%s"'
                     % (dhi, dlo, chi, clo, escape(json.dumps(rgb))))
            attrs[cs["id"]] = Markup(a)
            palettes = []
            legends[cs["id"]] = {"mode": cs["color_mode"], "palette": pal[0], "entries": ents, "palettes": palettes,
                                 "derived": any(e["rgb"] and e["rgb_source"] == "DERIVED" for e in ents)}
        return attrs, legends

    def action_note(self, dialect_id, fa):
        """The note of a form action for a dialect: its layer's own, else the general one."""
        return self.fa_notes.get((dialect_id, fa["form_id"], fa["action_id"]), fa["notes"])

    def layered(self, table, keys, dialect_id):
        """Rows of a layered table as the dialect sees them (the last layer wins, REMOVE deletes), like the
        v_dialect_* views; [] if the database does not have the table."""
        try:
            rows = self.q("SELECT t.*, dl.position AS _pos FROM dialect_layer dl JOIN %s t ON t.layer_id = dl.layer_id "
                          "WHERE dl.dialect_id = ? ORDER BY dl.position, t.id" % table, dialect_id)
        except sqlite3.OperationalError:
            return []
        won = {}
        for r in rows:
            won[tuple(r[k] for k in keys)] = r
        return [r for r in won.values() if r["operation"] != "REMOVE"]

    def table_exists(self, name):
        return bool(self.q("SELECT 1 FROM sqlite_master WHERE name = ?", name))

    def glyph_no_unicode(self):
        """{(charset_id, glyph number): {"notes", "pua", "pua_name"}} of the glyphs reviewed with no Unicode equivalent
        (glyph.no_unicode = 1); pua = project private-use code point, if any. Empty when the database has no such column."""
        if not hasattr(self, "_no_unicode"):
            try:
                try:
                    rows = self.q("SELECT charset_id, code, notes, unicode_pua AS pua, pua_name FROM glyph WHERE no_unicode = 1")
                except sqlite3.OperationalError:          # database without the private-use columns
                    rows = self.q("SELECT charset_id, code, notes, NULL AS pua, NULL AS pua_name FROM glyph WHERE no_unicode = 1")
                self._no_unicode = {(r["charset_id"], r["code"]): {"notes": r["notes"] or "", "pua": r["pua"], "pua_name": r["pua_name"]}
                                    for r in rows}
            except sqlite3.OperationalError:
                self._no_unicode = {}
        return self._no_unicode

    def mark_no_unicode(self, g, charset_id, code):
        """Adds no_unicode, no_unicode_notes, unicode_pua and pua_name to a glyph row; charset_id is the set that holds the glyph itself."""
        info = self.glyph_no_unicode().get((g.get("source_charset_id") or charset_id, code))
        g["no_unicode"] = info is not None
        g["no_unicode_notes"] = info["notes"] if info else ""
        g["unicode_pua"] = info["pua"] if info else None
        g["pua_name"] = info["pua_name"] if info else None
        return g

    def error_label(self, code):
        if not code:
            return None
        if not hasattr(self, "_errors_by_code"):
            self._errors_by_code = {r["code"]: r for r in self.q("SELECT * FROM error")}
        e = self._errors_by_code.get(code)
        return {"code": code, "message": e["message"] if e else None, "number": e["number"] if e else None}

    def dialect_machines(self, dialect_id):
        return [r for r in self.machine_dialect if r["dialect_id"] == dialect_id]

    def table_states(self, layer_ids, machine_ids):
        """State of every always-present table for some layers and machines."""
        out = []
        for k in self.table_kinds_ordered:
            if k["scope"] == "DIALECT":
                owners = [(self.layers[i], self.table_status.get((k["id"], "L", i))) for i in layer_ids]
            else:
                owners = [(self.machines[i], self.table_status.get((k["id"], "M", i))) for i in machine_ids]
            out.append({"k": k, "owners": owners})
        return out

    # --- syntax ------------------------------------------------------
    def form_syntax(self, form_id):
        self.renderer.constructs_used = set()
        raw = self.renderer.render_form(form_id)
        constructs = sorted(self.renderer.constructs_used)
        expanded = self.renderer_expanded.render_form(form_id) if constructs else None
        return raw, expanded, constructs

    def command_syntax(self, command_id):
        """(rebuilt syntax as HTML, notes of the nodes in tree order, True if it is a line grammar) or None."""
        root = self.renderer.command_root.get(command_id)
        if root is None:
            return None
        raw = self.renderer.render(root)
        notes, stack, is_line = [], [root], False
        while stack:
            n = stack.pop()
            if n["kind"] == "COMMAND":
                is_line = True
            if n["notes"]:
                notes.append(n["notes"])
            stack.extend(reversed(self.renderer.children.get(n["id"], [])))
        return raw, notes, is_line

    def construct_syntax(self, construct_id):
        return syntax_html(self.renderer.render_construct(construct_id))


# ---------------------------------------------------------------------
# Page contexts
# ---------------------------------------------------------------------
def limit_text(minimum, maximum, min_inc=1, max_inc=1):
    """Allowed values of a parameter (rule A8): "0-9" for whole bounds that belong to the range, otherwise with the signs
    (>= 1, x < 5, 0 < x <= 1); never the brackets of the mathematics."""
    if minimum is None and maximum is None:
        return None
    f = lambda v: "%g" % v
    whole = lambda v: v is None or float(v).is_integer()
    if minimum is not None and maximum is not None:
        if minimum == maximum:
            return f(minimum)
        if min_inc and max_inc and whole(minimum) and whole(maximum):
            return ("%s-%s" if minimum >= 0 else "%s to %s") % (f(minimum), f(maximum))
        return "%s %s x %s %s" % (f(minimum), "\u2264" if min_inc else "<", "\u2264" if max_inc else "<", f(maximum))
    if minimum is not None:
        return "%s %s" % ("\u2265" if min_inc else ">", f(minimum))
    return "%s %s" % ("\u2264" if max_inc else "<", f(maximum))


def interval(minimum, maximum, min_inc=1, max_inc=1):
    if minimum is None and maximum is None:
        return None
    fmt = lambda x: ("%g" % x) if x is not None else "∞"
    a = ("[" if min_inc else "(") if minimum is not None else "("
    b = ("]" if max_inc else ")") if maximum is not None else ")"
    lo = fmt(minimum) if minimum is not None else "−∞"
    return f"{a}{lo}, {fmt(maximum)}{b}"


def keyword_tokens(d, kid):
    """All the tokens of a keyword: general ones first, then by machine; on the same machine
    a keyword can have several tokens, one per context (token.context, NULL = the only one)."""
    out = []
    for t in d.tokens[kid]:
        m = d.machines.get(t["machine_id"])
        out.append({"hex": t["hex_value"], "machine": m, "notes": t["notes"], "context": t.get("context")})
    return out


# Where an entry can be used (entry.usage_mode)
USAGE_MODES = {
    "DIRECT": ("Direct mode only", "direct only", "Typed without a line number only; not in a program"),
    "PROGRAM": ("Programs only", "program only", "Only in a program line; not as a direct command"),
    "BOTH": ("Direct mode and programs", None, "Typed without a line number or in a program line"),
}


def usage_mode(e):
    """(label, short tag or None, explanation) of the entry's usage_mode; None if not known."""
    return USAGE_MODES.get(e.get("usage_mode"))


def keyword_abbreviations(d, kid):
    return [{"text": a["text"], "machine": d.machines.get(a["machine_id"]), "notes": a["notes"], "kind": a.get("kind")}
            for a in d.abbreviations[kid]]


def group_by_machine(items, value_key, all_ids):
    """Rule A13: the values that are equal on several machines are written once. items: [{"machine": dict or None, ...}];
    value_key(item) is what makes two items equal. Group: {"item", "machines"}; machines is empty when the value is valid
    everywhere (no machine, or all the machines of the dialects of the entry)."""
    groups = {}
    for it in items:
        g = groups.setdefault(value_key(it), {"item": it, "machines": [], "all": False})
        if it["machine"] is None:
            g["all"] = True
        else:
            g["machines"].append(it["machine"])
    for g in groups.values():
        if g["all"] or (all_ids and {m["id"] for m in g["machines"]} >= all_ids):
            g["machines"] = []
    return list(groups.values())


def keyword_columns(d, keywords, machines, key_codes):
    """A38: the columns Abbreviation and Typed as of the panel Keywords. Abbreviation: the rows of the table abbreviation that are not key
    sequences (text without [[ ]]); Typed as: the rows of the keyboard codes that point to the keyword (modifier + key). Values equal on
    all the machines are written once (A13). Fills k["abbr_groups"], k["typed"] and returns the number of abbreviations that are key
    sequences (they belong to the keyboard codes: a data gap)."""
    all_ids = {m["m"]["id"] for m in machines}
    by_kw = defaultdict(list)
    for kc in key_codes:
        if kc.get("keyword_id"):
            by_kw[kc["keyword_id"]].append(kc)
    seq = 0
    for k in keywords:
        kid = k["k"]["id"]
        items = []
        for a in k["abbr"]:
            if "[[" in (a["text"] or ""):
                seq += 1
            elif a["text"]:
                items.append({"machine": a["machine"], "text": a["text"]})
        k["abbr_groups"] = group_by_machine(items, lambda i: i["text"], all_ids)
        typed = [{"machine": d.machines.get(kc["machine_id"]), "mod": kc["modifier"], "key": kc["key"]} for kc in by_kw.get(kid, [])]
        k["typed"] = group_by_machine(typed, lambda i: (i["mod"], i["key"]), all_ids)
    return seq


def keyword_popups(d, keywords, machines, dia):
    """Rule A69: for each keyword of the panel Keywords, the circle (evidence), the sources of the row and the data of the popup that a click
    on the row opens: tokens on each machine, abbreviations, the keyword that replaces it or that it replaces, the entries that use it with
    their roles, the layer, the notes and the sources with their place."""
    several = len(machines) > 1
    replaced_by = defaultdict(list)
    for kw in d.keywords.values():
        if kw.get("redefines_id"):
            replaced_by[kw["redefines_id"]].append(kw)
    for k in keywords:
        kw = k["k"]
        ev = (kw.get("evidence") or "")[:1] or None
        k["ev"], k["vf"] = ev, 1 if kw.get("verified") else 0
        k["src"] = d.fact_marks([("keyword", kw["id"])])
        toks = []
        for m, ts in zip(machines, k["tokens"]):
            for t in ts:
                toks.append("%s$%s%s" % ((m["m"]["name"] + ": ") if several else "", t["hex"], (" (%s)" % t["context"]) if t.get("context") else ""))
        also = []
        if kw.get("redefines_id") and kw["redefines_id"] in d.keywords:
            also.append("replaces %s" % d.keywords[kw["redefines_id"]]["text"])
        for r in replaced_by.get(kw["id"], []):
            lay = d.layers.get(r["layer_id"]) or {}
            also.append("replaced by %s%s" % (r["text"], (" in " + lay["name"]) if lay.get("name") else ""))
        ku = k["ku"] = keyword_uses(d, kw, dia)          # also used by the column Used in of the table: computed once
        uses = [{"n": name, "r": role} for name, role in ku["own_roles"]]
        uses += [{"n": x["name"], "u": entry_url(x), "r": ", ".join("%s: %s" % rl for rl in rls)} for x, rls in ku["used"]]
        abbr = [("%s%s" % (g["item"]["text"], (" (%s)" % ", ".join(m["name"] for m in g["machines"])) if g["machines"] else "")) for g in k.get("abbr_groups", [])]
        k["kp"] = {a: b for a, b in {"k": kw["text"], "t": toks, "ab": abbr, "l": (k["layer"] or {}).get("name"), "al": also, "u": uses,
                                     "n": kw.get("notes"), "e": ev, "f": 1 if kw.get("verified") else None, "src": k["src"],
                                     "ni": 1 if k.get("unimpl") else None}.items() if b not in (None, "", [])}


def keyword_unimplemented(d, did):
    # keywords of the dialect used only by entries marked not implemented (entry.implemented = 0)
    by_text = {d.keywords[k]["text"].upper(): k for k in d.dialect_keywords[did]}
    used = defaultdict(list)
    for r in d.dialect_entries[did]:
        e = d.entries[r["entry_id"]]
        kids = []
        for f in d.entry_forms[e["id"]]:
            kids += d.form_keywords[f["id"]]
        if not kids:          # entry without a syntax tree: recognized by its name (FOR...TO)
            kids = [by_text[p.strip().upper()] for p in e["name"].split("...") if p.strip().upper() in by_text]
        for k in set(kids):
            used[k].append(e)
    return {k for k, es in used.items() if all(e.get("implemented") == 0 for e in es)}


COVER_ORDER = {"ENTRY": 0, "PROCEDURE": 1, "FIRMWARE": 2}


def returns_line(d, e, f, rtype):
    """Line "Returns:" of the Syntax section (rule of 2026-12-14): functions and operators only. Relational and logical operators:
    fixed text with the true and false values of each dialect; the others: type of the dialect and, if recorded, the range."""
    if d.categories[e["category_id"]]["name"] not in ("Function", "Operator"):
        return None
    oc = d.operator_classes.get(f.get("operator_class_id"))
    relation = bool(oc and oc["code"] in ("RELATIONAL", "LOGICAL"))
    if f.get("returns_value", 1) == 0:                  # no value: TAB, SPC, AT; relations that exist only in the condition of IF
        return {"kind": "no_value", "in_if": relation}
    if relation:
        groups = {}
        for did in d.entry_dialects[e["id"]]:
            tv = d.truth_values.get(did, {})
            groups.setdefault((tv.get("TRUE_VALUE"), tv.get("FALSE_VALUE")), []).append(d.dialects[did])
        out = []
        for (t, fl), dias in groups.items():
            out.append({"true": t, "false": fl, "dialects": [dialect_name(x) for x in dias] if len(groups) > 1 else []})
        return {"kind": "truth", "groups": out}
    if not rtype:
        return {"kind": "missing"}
    tc = d.type_classes.get(rtype["type_class_id"])
    rng = limit_text(f["return_min"], f["return_max"], f["return_min_inclusive"], f["return_max_inclusive"])
    if not rng and tc and tc["code"] == "STRING":
        rng = "Maximum length: %s characters" % rtype["max_length"] if rtype["max_length"] else "Any length"
    return {"kind": "type", "type": rtype, "range": rng}


def entry_context(d, e):
    active_dialects = [d.dialects[x] for x in d.entry_dialects[e["id"]]]

    # dialects that contain the entry's layer but where the entry has been
    # redefined or removed by a later layer
    replacements = []
    for did, stack in d.stacks.items():
        if any(s["layer_id"] == e["layer_id"] for s in stack) and did not in d.entry_dialects[e["id"]]:
            w = d.winning_entry(did, e["name"], e["category_id"])
            if w:
                replacements.append({"dialect": d.dialects[did], "entry": w,
                                     "layer": d.layers[w["layer_id"]]})

    # notes derived from the dialect features (view v_entry_feature_note)
    try:
        feature_notes = [dict(r, dialect=d.dialects[r["dialect_id"]]) for r in d.q(
            "SELECT * FROM v_entry_feature_note WHERE entry_id = ? "
            "ORDER BY section_position, position, dialect_id", e["id"])]
    except sqlite3.OperationalError:          # database without the view
        feature_notes = []
    many = len(d.entry_dialects[e["id"]]) > 1

    forms = []
    for f in d.entry_forms[e["id"]]:
        raw, expanded, constructs = d.form_syntax(f["id"])
        parameters = []
        for p in d.form_parameters[f["id"]]:
            parameters.append({
                "p": p,
                "kinds": [d.parameter_kinds[k] for k in d.parameter_node_kinds[p["id"]]],
                "construct": d.constructs.get(p["construct_type_id"]),
                "table": d.table_kinds.get(p["table_kind_id"]),
                "limits": [{"text": limit_text(l["minimum"], l["maximum"], l["min_inclusive"], l["max_inclusive"]),
                            "machine": d.machines.get(l["machine_id"]), "notes": l["notes"],
                            "evidence": l.get("evidence")}
                           for l in d.limits[p["id"]]],
                "allowed": [{"value": x["value"], "meaning": x["meaning"], "evidence": x.get("evidence"),
                            "machine": d.machines.get(x["machine_id"])} for x in d.allowed_values[p["id"]]],
                # the error given for a value that is not allowed, as each dialect of the entry defines it
                "errors": [{"dialect": d.dialects[r["dialect_id"]], "error": r}
                           for r in d.q("SELECT x.dialect_id, e.* FROM v_dialect_error x JOIN error e ON e.id = x.error_id "
                                        "WHERE e.code = ? ORDER BY x.dialect_id", p["error_code"])
                           if r["dialect_id"] in d.entry_dialects[e["id"]]] if p["error_code"] else [],
                "features": group_features(d, [n for n in feature_notes if n["target"] == "ALLOWED" and n["parameter_id"] == p["id"]],
                                           d.entry_dialects[e["id"]]),
            })
        rtype = d.data_types.get(f["return_type_id"])
        actions = []
        for fa in d.form_actions[f["id"]]:
            equivalents = defaultdict(list)
            for r in d.cover_by_action[fa["action_id"]]:
                if r["dialect_id"] in d.entry_dialects[e["id"]]:
                    continue
                if r["kind"] == "ENTRY" and r["entry_id"] == e["id"]:
                    continue
                equivalents[r["dialect_id"]].append(d.cover_item(r))
            for items in equivalents.values():
                items.sort(key=lambda q: COVER_ORDER[q["kind"]])
            if d.actions[fa["action_id"]]["code"] == "SYS_NO_EFFECT":      # never an equivalence
                equivalents = {}
            # notes that differ by dialect (layer): shown under the general one
            dnotes = [(d.dialects[x], d.fa_notes[(x, fa["form_id"], fa["action_id"])]) for x in d.entry_dialects[e["id"]]
                      if (x, fa["form_id"], fa["action_id"]) in d.fa_notes]
            near = defaultdict(list)          # same operation on another medium (action.family): the device changes
            fam = d.actions[fa["action_id"]].get("family")
            if fam and d.actions[fa["action_id"]]["code"] != "SYS_NO_EFFECT":
                for fid2, xs in d.form_actions.items():
                    for x2 in xs:
                        a2 = d.actions[x2["action_id"]]
                        if a2.get("family") != fam or a2["id"] == fa["action_id"] or fid2 == f["id"]:
                            continue
                        f2 = d.forms[fid2]
                        for did in d.entry_dialects[f2["entry_id"]]:
                            if did not in d.entry_dialects[e["id"]]:
                                near[did].append({"entry": d.entries[f2["entry_id"]], "form": f2, "action": a2})
            actions.append({
                "near": [(d.dialects[k], near[k]) for k in d.dialects if k in near],
                "near_rows": near_rows(d, near),
                "dnotes": dnotes,
                "action": d.actions[fa["action_id"]], "coverage": fa["coverage"], "notes": fa["notes"], "evidence": fa.get("evidence"), "verified": fa.get("verified"),
                "equivalents": [(d.dialects[k], equivalents[k]) for k in d.dialects if k in equivalents],
                "eq_rows": equivalent_rows(d, equivalents),
            })
        forms.append({
            "f": f,
            "syntax": syntax_html(raw),
            "expanded": syntax_html(expanded),
            "constructs": [{"c": d.constructs[c], "syntax": d.construct_syntax(c)} for c in constructs],
            "matches": same_syntax(raw, f["original_syntax"]),
            "why": syntax_why(d, f["id"]),
            "source": d.sources.get(f["source_id"]),
            "rtype": rtype,
            "rtype_class": d.type_classes.get(rtype["type_class_id"]) if rtype else None,
            "returns": returns_line(d, e, f, rtype),
            "ret": interval(f["return_min"], f["return_max"], f["return_min_inclusive"], f["return_max_inclusive"]),
            "op_class": d.operator_classes.get(f.get("operator_class_id")),
            "feature_returns": [n for n in feature_notes if n["target"] == "RETURN" and n["form_id"] == f["id"]],
            "parameters": parameters,
            "notes": form_notes(f, parameters),
            "actions": actions,
        })

    # keywords: from the syntax tree, otherwise from the entry name
    kids = []
    for f in d.entry_forms[e["id"]]:
        for kid in d.form_keywords[f["id"]]:
            if kid not in kids:
                kids.append(kid)
    if not kids:
        pieces = [p.strip().upper() for p in e["name"].split("...") if p.strip()]
        for did in d.entry_dialects[e["id"]]:
            for kid in d.active("v_dialect_keyword", "keyword_id", did):
                if d.keywords[kid]["text"].upper() in pieces and kid not in kids:
                    kids.append(kid)
        kids.sort(key=lambda k: pieces.index(d.keywords[k]["text"].upper()))
    all_machines = {m["machine_id"] for did in d.entry_dialects[e["id"]] for m in d.dialect_machines(did)}
    keywords = []
    for k in kids:
        kw = d.keywords[k]
        abbr = []
        for g in group_by_machine(keyword_abbreviations(d, k), lambda a: (a["text"], a["kind"]), all_machines):
            text = (g["item"]["text"] or "").strip()
            if text.upper() == kw["text"].upper():            # the keyword itself is the same as no abbreviation
                text = ""
            abbr.append({"text": text, "kind": g["item"]["kind"], "machines": g["machines"], "notes": g["item"]["notes"]})
        if len(kw["text"]) == 1:                            # one character: nothing to abbreviate
            abbr = [a for a in abbr if a["text"]]
        elif not abbr or all(not a["text"] for a in abbr) and len(abbr) == 1:
            abbr = [{"text": "", "kind": None, "machines": [], "notes": None}]
        keywords.append({"k": kw, "abbr": abbr,
                         "tokens": [{"t": g["item"], "machines": g["machines"]} for g in
                                    group_by_machine(keyword_tokens(d, k), lambda t: (t["hex"], t["context"]), all_machines)]})

    structures = entry_block_structures(d, e)
    structure_blocks = entry_structure_blocks(d, e)
    structure_gap = not structure_blocks and structure_required(d, e)
    references = []          # kind SEE_ALSO only: the block structures are in block_structure
    if SHOW_MANUAL_REFERENCES:
        for r in d.references:
            if r["entry_id"] == e["id"]:
                references.append(("See also", d.entries[r["related_entry_id"]]))
            elif r["related_entry_id"] == e["id"]:
                references.append(("See also", d.entries[r["entry_id"]]))
    shown = {x["id"] for _, x in references} | {x["id"] for st in structures for part in st["parts"] for x, _f in part["items"]}
    same_action, same_action_more = related_by_action(d, e, shown)
    action_sets = action_set_groups(d, e, shown | {r["entry"]["id"] for r in same_action}, {r["entry"]["name"].upper() for r in same_action})

    container = bool(e.get("container"))
    children = []
    if container:
        for x in sorted((x for x in d.entries.values() if x.get("parent_id") == e["id"]), key=lambda x: natural_key(x["name"].upper())):
            first = re.split(r"(?<=[.!?])\s", (x["description"] or "").strip(), 1)[0] if x["description"] else ""
            children.append({"e": x, "text": first})
    parent = d.entries.get(e.get("parent_id")) if e.get("parent_id") else None
    example_groups = entry_example_groups(d, e, forms)
    sources = []
    for x in sorted(d.entry_sources[e["id"]], key=lambda r: (REFS["ranks"].get(r["source_id"], 10 ** 9), r["source_id"])):
        src = d.sources[x["source_id"]]
        kind = (src["kind"] or "").upper()
        sources.append({"source": src, "page": x["page"], "notes": x["notes"], "mark": source_mark(src, x["page"]),
                        "kind": {"LISTING": "Listing", "IMAGE": "Image", "WEB": "Web page"}.get(kind, kind.capitalize() if kind and kind != "OTHER" else ""),
                        "needs_page": kind in ("MANUAL", "BOOK", "MAGAZINE")})

    return {
        "e": e, "container": container, "children": children, "parent": parent,
        "category": d.categories[e["category_id"]],
        "op_classes": [c["name"] for c in sorted({f["op_class"]["id"]: f["op_class"] for f in forms if f["op_class"]}.values(),
                                                key=lambda c: c["position"])],
        "usage": usage_mode(e),
        "layer": d.layers[e["layer_id"]],
        "previous": d.entries.get(e["redefines_id"]),
        "later": [x for x in d.entries.values() if x["redefines_id"] == e["id"]],
        "dialects": active_dialects,
        "layer_chain": entry_layer_chain(d, e, replacements),
        "precedence_rows": precedence_rows(forms),
        "forms": forms,
        "keywords": keywords,
        "structures": structures,
        "structure_blocks": structure_blocks,
        "structure_gap": structure_gap,
        "references": references,
        "same_action": same_action,
        "same_action_more": same_action_more,
        "action_sets": action_sets,
        "example_groups": example_groups,
        "sources": sources,
        "tables": entry_tables(d, e, active_dialects),
        "notes_list": notes_context(d, e, forms, [n for n in feature_notes if n["target"] == "NOTE"])[0],
        "features": notes_context(d, e, forms, [n for n in feature_notes if n["target"] == "NOTE"])[1],
        "many_dialects": many,
        "errors": entry_errors(d, e),
        "error_groups": error_groups(d, entry_errors(d, e)),
    }


def near_rows(d, near):
    """Near equivalents of an action (rule A10): one row for each different command and device (action), with the dialects
    grouped by family like the equivalents. near = {dialect_id: [{"entry", "form", "action"}]}."""
    rows = {}
    for did in d.dialects:
        for q in near.get(did, []):
            key = (q["entry"]["name"], (q["form"] or {}).get("title"), q["action"]["code"])
            rows.setdefault(key, {"q": q, "items": []})["items"].append((d.dialects[did], q))
    out = []
    for key, r in rows.items():
        fams = {}
        for x, q in r["items"]:
            fams.setdefault(x["name"], []).append((x, q))
        families = [(name, [(x, q, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"])
                            for x, q in m], len(m) == 1) for name, m in fams.items()]
        out.append({"q": r["q"], "families": families, "count": len(r["items"])})
    out.sort(key=lambda r: (r["q"]["action"]["code"], -r["count"], r["q"]["entry"]["name"]))
    return out


def equivalent_rows(d, equivalents):
    """Equivalents of an action (rule A9): one row for each different equivalent (same name, form, coverage and note), with
    the dialects that have it grouped by family (the name of the dialect without the version). equivalents = {dialect_id: [item]}.
    Row: {"q": a representative item, "families": [(family name, [(dialect, item, short label)])], "count"}."""
    rows = {}
    for did in d.dialects:
        for q in equivalents.get(did, []):
            if q["kind"] == "ENTRY":
                key = ("E", q["entry"]["name"], (q["form"] or {}).get("title"), q["coverage"], q["notes"])
            elif q["kind"] == "PROCEDURE":
                key = ("P", q["procedure"]["name"], q["coverage"], q["notes"], q["verified"])
            else:
                key = ("F", q["command"]["name"], q["command"].get("syntax"), q["firmware"]["id"], q["coverage"], q["notes"])
            rows.setdefault(key, {"q": q, "items": []})["items"].append((d.dialects[did], q))
    out = []
    for key, r in rows.items():
        fams = {}
        for x, q in r["items"]:
            fams.setdefault(x["name"], []).append((x, q))
        families = []
        for name, members in fams.items():
            alone = len(members) == 1
            families.append((name, [(x, q, dialect_name(x) if alone or not x["version"] or dialect_name(x) == x["name"]
                                     else x["version"]) for x, q in members], alone))
        out.append({"q": r["q"], "families": families, "count": len(r["items"])})
    out.sort(key=lambda r: (-r["count"], (r["q"]["entry"]["name"] if r["q"]["kind"] == "ENTRY" else "~")))
    return out


# Entries linked by hand (table reference, kind SEE_ALSO) are hidden for now (user decision 2026-12-13): the automatic related
# entries of the same action are shown first; the hand-made links are rated one by one and the useful ones are shown again.
SHOW_MANUAL_REFERENCES = False
RELATED_LIMIT = 10


def entry_action_codes(d, entry_id):
    cache = _SITE.setdefault("entry_actions", {})
    if entry_id not in cache:
        cache[entry_id] = {d.actions[fa["action_id"]]["code"] for f in d.entry_forms[entry_id] for fa in d.form_actions[f["id"]]
                           if d.actions[fa["action_id"]]["code"] != "SYS_NO_EFFECT"}
    return cache[entry_id]


def related_by_action(d, e, exclude):
    """Related entries (rule A15): the entries of the same dialect with an action of this entry (not those already shown on the
    page). Returns ([{"entry", "action"}] up to RELATED_LIMIT, alphabetical, the number of the others)."""
    mine = entry_action_codes(d, e["id"])
    if not mine:
        return [], 0
    found = {}
    for did in d.entry_dialects[e["id"]]:
        for r in d.dialect_entries[did]:
            o = r["entry_id"]
            if o == e["id"] or o in exclude or o in found:
                continue
            shared = mine & entry_action_codes(d, o)
            if shared:
                found[o] = sorted(shared)[0]
    rows = sorted(({"entry": d.entries[o], "action": a} for o, a in found.items()), key=lambda x: x["entry"]["name"].upper())
    return rows[:RELATED_LIMIT], max(0, len(rows) - RELATED_LIMIT)


def action_set_groups(d, e, exclude, exclude_names=()):
    """Related entries (rule A15b): for each set of actions (action_collection) that holds an action of this entry, the entries of the
    same dialect whose action is in the set (not this one, not those already shown), alphabetical, at most RELATED_LIMIT.
    Group: {"name", "rows": [{"entry", "action"}]}."""
    try:
        sets = d.q("SELECT c.id, c.name, a.code FROM action_collection c JOIN action_collection_member m ON m.collection_id = c.id "
                   "JOIN action a ON a.id = m.action_id ORDER BY c.id, m.position")
    except sqlite3.OperationalError:          # database without the sets
        return []
    by_set = defaultdict(lambda: {"name": None, "codes": []})
    for r in sets:
        by_set[r["id"]]["name"] = r["name"]
        by_set[r["id"]]["codes"].append(r["code"])
    mine = entry_action_codes(d, e["id"])
    out, used = [], set(exclude) | {e["id"]}
    names = set(exclude_names) | {e["name"].upper()}
    for g in by_set.values():
        if not mine & set(g["codes"]):
            continue
        found = {}
        for did in d.entry_dialects[e["id"]]:
            for r in d.dialect_entries[did]:
                o = r["entry_id"]
                if o in used or o in found or d.entries[o]["name"].upper() in names:
                    continue
                shared = set(g["codes"]) & entry_action_codes(d, o)
                if shared:
                    found[o] = sorted(shared)[0]
        rows, seen = [], set()
        for x in sorted(({"entry": d.entries[o], "action": a} for o, a in found.items()), key=lambda x: x["entry"]["name"].upper()):
            if x["entry"]["name"].upper() not in seen:       # an entry of the same name in another dialect counts once
                seen.add(x["entry"]["name"].upper())
                rows.append(x)
        rows = rows[:RELATED_LIMIT]
        if rows:
            out.append({"name": g["name"], "rows": rows})
            used |= {r["entry"]["id"] for r in rows}
            names |= {r["entry"]["name"].upper() for r in rows}
    return out


def split_notes(text):
    """The notes of a text: each paragraph, or each item of a list, is a note."""
    items = []
    for block in re.split(r"\n\s*\n", (text or "").strip()):
        lines = [ln for ln in block.splitlines() if ln.strip()]
        if lines and all(re.match(r"^\s*(?:[-*+]|\d+\.)\s+", ln) for ln in lines):
            items += [re.sub(r"^\s*(?:[-*+]|\d+\.)\s+", "", ln).strip() for ln in lines]
        elif lines:
            items.append(" ".join(ln.strip() for ln in lines))
    return items


def form_notes(f, parameters):
    """Notes of a form (rules A8 and A14): the paragraphs or list items of its description and the rule of the missing line of
    its parameters."""
    items = split_notes(f.get("description"))
    for p in parameters:
        if p["p"].get("missing_line") == "NEXT_LINE":
            items.append("If the line `%s` does not exist, the next existing line is used." % p["p"]["name"])
        elif p["p"].get("missing_line") == "ERROR":
            items.append("If the line `%s` does not exist, an error is reported." % p["p"]["name"])
    return items


def notes_context(d, e, forms, feature_rows):
    """Section Notes (rule A14): the notes of the forms (with the form when the statement has several), then those of the entry;
    the features that apply, one row for each feature and value, with the dialects grouped by family."""
    notes = []
    for x in forms:
        title = (x["f"].get("title") or "Form %s" % x["f"]["position"]) if len(forms) > 1 else None
        notes += [{"text": t, "form": title} for t in x["notes"]]
    notes += [{"text": t, "form": None} for t in split_notes(e.get("notes"))]
    cond = next((x["op_class"] for x in forms if x["op_class"] and x["op_class"]["code"] == "CONDITIONAL"), None)
    if cond and cond["description"]:
        notes.append({"text": cond["description"].rstrip(".") + ".", "form": None})      # rule A21: the explanation of the class
    rows = {}
    for n in feature_rows:
        rows.setdefault((n["name"], d.feature_text(n["feature_kind_id"], n["value"]), bool(n["verified"])), []).append(n)
    features = []
    for (name, value, verified), items in rows.items():
        fams = {}
        for n in items:
            fams.setdefault(n["dialect"]["name"], []).append(n["dialect"])
        features.append({"name": name, "value": value, "verified": verified, "first": items[0]["dialect"], "count": len(items),
                         "families": [(fam, [(x, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"]) for x in m], len(m) == 1)
                                      for fam, m in fams.items()]})
    features.sort(key=lambda r: (r["name"], r["value"]))
    return notes, features


def source_mark(src, pages=None):
    """The reference [n] of a source (rule A8): the number of the source in the list of its system, a link to that
    list on the machine page, the details of the source over it. Empty when there is no source."""
    if not src:
        return ""
    sid = src["id"]
    label = str(REFS["ranks"].get(sid, sid))
    tip = ref_tip(src, pages)
    mach = REFS["block_machine"].get(source_block(sid))
    if mach:
        return Markup('<a class="ref" href="%smachines/%s.html#source-%s">[%s]<span class="ref-tip">%s</span></a>' % (REFS["root"], mach, label, label, tip))
    return Markup('<span class="ref" tabindex="0">[%s]<span class="ref-tip">%s</span></span>' % (label, tip))


def error_groups(d, errors):
    """Errors of an entry (rule A11): one table for each set of dialects that have the same rows (code, message, cause, forms,
    verified); the dialects of a set are grouped by family. Group: {"families", "rows" (errors), "warnings", "count"}."""
    by_dialect = {}
    for g in sorted(errors, key=lambda g: g["automatic"]):         # the rows written by hand win over the derived ones
        cause = re.sub(r"\s+", " ", (g["cause"] or "").strip()).rstrip(". ").lower()
        key = (g["error"]["number"], g["error"]["message"], cause, tuple(g["forms"]))
        rows = by_dialect.setdefault(g["dialect"]["id"], {})
        if key in rows:               # the same error and cause (the parameter does not count): one row, verified only if all are
            rows[key] = dict(rows[key], verified=bool(rows[key]["verified"]) and bool(g["verified"]))
        else:
            rows[key] = g
    sets = {}
    for did in d.dialects:
        if did in by_dialect:
            sets.setdefault(frozenset((k, bool(g["verified"])) for k, g in by_dialect[did].items()), []).append(did)
    groups = []
    for keys, dids in sets.items():
        rows = sorted((by_dialect[dids[0]][k] for k, _ in keys),
                      key=lambda g: (g["error"]["number"] is None, g["error"]["number"] or 0, g["error"]["message"] or ""))
        fams = {}
        for did in dids:
            fams.setdefault(d.dialects[did]["name"], []).append(d.dialects[did])
        families = [(name, [(x, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"]) for x in m], len(m) == 1)
                    for name, m in fams.items()]
        warns = [g for g in rows if g["error"].get("severity") == "WARNING"]
        for g in warns:
            g["behaviour"] = warning_behaviour(d, g["error"])
        groups.append({"families": families, "rows": [g for g in rows if g not in warns], "warnings": warns, "count": len(dids)})
    groups.sort(key=lambda g: -g["count"])
    return groups


def warning_behaviour(d, err):
    """Text of the column Behaviour of a warning (A37): once, repeats, or becomes error N (the message when it has no number)."""
    if err.get("behaviour") == "ONCE":
        return "once"
    if err.get("behaviour") == "REPEATS":
        return "repeats"
    tid = err.get("escalates_to_error_id")
    t = d.q("SELECT number, message FROM error WHERE id = ?", tid) if tid else []
    return ("becomes error %s" % t[0]["number"] if t[0]["number"] is not None else "becomes %s" % t[0]["message"]) if t else "becomes an error"


def entry_errors(d, e):
    """Errors the entry can give (view v_entry_error): one line for each dialect, error and cause,
    with the parameters and forms it comes from."""
    try:
        rows = d.q("SELECT * FROM v_entry_error WHERE entry_id = ? ORDER BY dialect_id, number, position", e["id"])
    except sqlite3.OperationalError:          # database without the view
        return []
    all_forms = {f["id"] for f in d.entry_forms[e["id"]]}
    groups = {}
    for r in rows:
        err = d.q("SELECT * FROM error WHERE id = ?", r["error_id"])[0]
        cause = r["cause"] or err["description"]
        g = groups.setdefault((r["dialect_id"], r["error_id"], cause), {
            "dialect": d.dialects[r["dialect_id"]], "error": err, "cause": cause,
            "parameters": [], "forms": set(), "verified": True, "rules": set(), "evidences": []})
        if r["parameter_id"]:
            name = d.q("SELECT name FROM parameter WHERE id = ?", r["parameter_id"])[0]["name"]
            if name not in g["parameters"]:
                g["parameters"].append(name)
        g["forms"].add(r["form_id"])
        g["verified"] = g["verified"] and bool(r["verified"])
        g["rules"].add(r["rule"])
        ev = r.get("evidence")          # no scale between the values (D-0423): one mark for each distinct evidence of the group
        if ev and ev not in g["evidences"]:
            g["evidences"].append(ev)
    result = []
    for g in groups.values():
        forms = g.pop("forms")
        # the forms are named only when the error does not concern all of them
        g["forms"] = ([d.forms[f]["title"] or f"Form {d.forms[f]['position']}" for f in sorted(forms)]
                      if len(all_forms) > 1 and None not in forms and forms != all_forms else [])
        g["automatic"] = "MANUAL" not in g["rules"]
        result.append(g)
    return result


# panel of the dialect page that shows each table kind (None: the "All tables" panel)
TABLE_PANELS = {"GLYPHS": "characters", "CHARACTER_CODES": "characters", "SCREEN_CODES": "screens",
                "KEYBOARD_CODES": "keys", "ERRORS": "errors", "OPERATOR_PRECEDENCE": "operators",
                "VARIABLE_LAYOUT": "variables", "PROGRAM_LAYOUT": "program", "MUSICAL_NOTES": "notes",
                "CONTROL_STRUCTURES": "control"}
RULE_TEXT = {"PARAMETER": "parameter {}", "ACTION": "action {}", "OPERATOR": "operator", "MANUAL": "{}"}


CLASS_LABEL = {"INTEGER": "Integer", "REAL": "Real", "STRING": "Character string", "BOOLEAN": "Boolean", "NUMERIC": "Numeric", "ANY": "Any"}
ROLE_LABEL = {"GENERAL": "General", "LOOP_CONTROL": "Loop control", "FORMAL_PARAMETER": "Formal parameter",
              "USER_FUNCTION": "User function", "OTHER": "Other"}
CLASS_ACCEPTS = {"NUMERIC": "Any numeric type", "INTEGER": "Integer", "REAL": "Real", "STRING": "Any string type",
                 "ANY": "Any type", "BOOLEAN": "Boolean"}


def range_text(minimum, maximum):
    """Range of a data type for the Data types panel: "-32768 to 32767", or "±1.70141E38" when it is symmetric."""
    if minimum is None and maximum is None:
        return None
    def num(x):
        if x == int(x) and abs(x) < 1e7:
            return str(int(x))
        return ("%.6g" % x).replace("e+0", "E").replace("e+", "E").replace("e-0", "E-").replace("e-", "E-")
    if minimum is not None and maximum is not None and minimum == -maximum and maximum != 0 and abs(maximum) >= 1e7:
        return "±" + num(maximum)
    return "%s to %s" % (num(minimum) if minimum is not None else "−∞", num(maximum) if maximum is not None else "∞")


NOTE_NAMES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
NOTE_FLATS = {"C#": "Db", "D#": "Eb", "F#": "Gb", "G#": "Ab", "A#": "Bb"}
NOTE_LABEL_DEFAULT = {"PAIR": "Note, octave", "SINGLE": "Pitch", "DIVISOR": "Divisor"}


def midi_text(midi):
    """International name of a MIDI number (scientific pitch notation, A4 = 69): C#4 / Db4."""
    name = NOTE_NAMES[midi % 12]
    octave = midi // 12 - 1
    flat = NOTE_FLATS.get(name)
    return "%s%d" % (name, octave) + (" / %s%d" % (flat, octave) if flat else "")


def nearest_midi(freq):
    return int(round(69 + 12 * math.log2(freq / 440.0)))


def equal_hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12.0)


def delta_text(freq, ref):
    """Difference of a frequency from the equal-tempered one, in percent, with its sign (A73)."""
    p = (freq / ref - 1) * 100
    return ("+" if round(p, 1) > 0 else "\u2212" if round(p, 1) < 0 else "") + "%.1f %%" % abs(p)


def note_groups(d, did):
    """A73: the table of musical notes of a dialect, one group for each machine (machine_id NULL = every machine) with the frequency rule
    of the layer. A row has the international name and MIDI number (the nearest equal-tempered note of its frequency, A4 = 440 Hz; for
    SINGLE rules and for a row without frequency the stored note and octave), the generating values, the equal-tempered frequency and
    the frequencies of the machine with their difference in percent (one column, or PAL and NTSC)."""
    notes = [dict(r) for r in d.q("SELECT n.* FROM v_dialect_musical_note x JOIN musical_note n ON n.id = x.musical_note_id "
                                  "WHERE x.dialect_id = ? ORDER BY n.machine_id, n.octave, n.value, n.id", did)]
    if not notes:
        return []
    try:
        rules = [dict(r) for r in d.q("SELECT r.* FROM v_dialect_musical_note_rule x JOIN musical_note_rule r ON r.id = x.musical_note_rule_id WHERE x.dialect_id = ?", did)]
    except sqlite3.OperationalError:
        rules = []
    groups = []
    for mid in dict.fromkeys(n["machine_id"] for n in notes):
        rows_in = [n for n in notes if n["machine_id"] == mid]
        rule = next((r for r in rules if r["machine_id"] == mid), None) or next((r for r in rules if r["machine_id"] is None), None)
        kind = (rule or {}).get("value_kind") or "PAIR"
        dual = any(n.get("frequency_pal_hz") is not None for n in rows_in)
        rows = []
        for n in rows_in:
            freqs = ([n["frequency_pal_hz"], n["frequency_ntsc_hz"]] if n.get("frequency_pal_hz") is not None
                     else [n["frequency_hz"], n["frequency_hz"]] if n.get("frequency_hz") is not None else [None, None])
            ref_f = next((f for f in freqs if f), None)
            midi = None
            if ref_f and kind != "SINGLE":
                midi = nearest_midi(ref_f)
                if n.get("note") in NOTE_NAMES:          # the note letter of the machine is kept; the octave is the one nearest to the frequency
                    pc = NOTE_NAMES.index(n["note"])
                    midi = pc + 12 * int(round((69 + 12 * math.log2(ref_f / 440.0) - pc) / 12.0))
            elif n.get("note") and n.get("octave") is not None and n["note"] in NOTE_NAMES:
                midi = (n["octave"] + 1) * 12 + NOTE_NAMES.index(n["note"])
            eq = equal_hz(midi) if midi is not None else None
            val = ""
            if n.get("value") is not None:
                val = "%g" % n["value"]
                if kind == "PAIR" and n.get("octave") is not None:
                    val += ", %d" % n["octave"]
            rows.append({"n": n, "name": midi_text(midi) if midi is not None else "", "midi": midi, "gv": val,
                         "equal": eq, "f": freqs, "d": [delta_text(f, eq) if f and eq else "" for f in freqs],
                         "src": d.fact_marks([("musical_note", n["id"])])})
        label = ((rule or {}).get("value_labels") or NOTE_LABEL_DEFAULT.get(kind, "Values"))
        groups.append({"m": d.machines.get(mid) if mid else None, "rule": rule, "kind": kind, "label": label[:1].upper() + label[1:],
                       "dual": dual, "rows": rows, "src": d.fact_marks([("musical_note_rule", rule["id"])]) if rule else []})
    return groups


def type_row(d, t):
    """A data type for the Data types panel (rule A30): standard type, class, size, mantissa, exponent, format, sign."""
    std = d.standard_types.get(t.get("standard_type_id"))
    cls = d.type_classes[t["type_class_id"]]["code"]
    is_string = cls == "STRING"
    bits = None if is_string else (t["bytes"] * 8 if t.get("bytes") else (std["bits"] if std else None))
    mantissa = None
    if t.get("mantissa_bits"):
        mantissa = "%d bits" % t["mantissa_bits"] + (" or %d, chosen at start" % t["mantissa_bits_alt"] if t.get("mantissa_bits_alt") else "")
    elif t.get("mantissa_digits"):
        mantissa = "%d digits" % t["mantissa_digits"]
    elif std and std.get("mantissa_bits"):
        mantissa = "%d bits" % std["mantissa_bits"]
    exponent = ("%d bits" % t["exponent_bits"] if t.get("exponent_bits") else
                "%d digits" % t["exponent_digits"] if t.get("exponent_digits") else None)
    if t.get("exponent_min") is not None and t.get("exponent_max") is not None:
        exponent = (exponent + ", " if exponent else "") + "%d to %d" % (t["exponent_min"], t["exponent_max"])
    fmt = []
    if t.get("is_bcd") == 1:
        fmt.append("BCD")
    elif t.get("is_bcd") == 0:
        fmt.append("binary")
    if t.get("point_kind"):
        fmt.append(t["point_kind"].lower())
    signed = None
    if not is_string:
        signed = "yes" if t.get("is_signed") == 1 else "no" if t.get("is_signed") == 0 else None
    row = {"t": t, "std": std, "class": CLASS_LABEL.get(cls, cls.title()), "is_string": is_string, "is_real": cls == "REAL",
           "bits": bits, "mantissa": mantissa, "exponent": exponent, "format": ", ".join(fmt),
           "signed": signed, "interval": range_text(t["minimum"], t["maximum"])}
    row["src"] = d.fact_marks([("data_type", t["id"])])
    rng = ("up to %d characters" % t["max_length"]) if is_string and t.get("max_length") else row["interval"]
    pop = {"n": t["name"], "sz": ("%d bytes" % t["bytes"]) if t.get("bytes") else None, "rg": rng, "ma": mantissa, "ex": exponent,
           "fm": row["format"] or None, "sg": signed, "sge": (t.get("signed_evidence") or "")[:1] or None,
           "vu": (t.get("variable_use") or "").lower().replace("_", " ") or None, "nt": t.get("notes"),
           "e": (t.get("evidence") or "")[:1] or None, "f": 1 if t.get("verified") else None, "src": row["src"]}
    row["dp"] = {a: b for a, b in pop.items() if b not in (None, "", [])}
    return row


def variable_groups(d, variable_kinds):
    """Variable kinds grouped by standard type for the Variable types panel (rule A30): scalar first, then arrays."""
    groups = {}
    for x in variable_kinds:
        v = x["v"]
        std = d.standard_types.get(x["type"].get("standard_type_id"))
        key = std["id"] if std else 1000000 + x["type"]["id"]
        g = groups.setdefault(key, {"std": std, "type": x["type"], "rows": []})
        form = "Scalar" if not v["dimensions"] else "Array, up to %d dimension%s" % (v["dimensions"], "" if v["dimensions"] == 1 else "s")
        g["rows"].append({"v": v, "form": form, "role": ROLE_LABEL.get(v.get("role") or "GENERAL", "General"), "order": v["dimensions"] > 0})
    out = sorted(groups.values(), key=lambda g: (g["std"]["id"] if g["std"] else 1000000 + g["type"]["id"]))
    for g in out:
        g["rows"].sort(key=lambda r: (r["order"], r["v"]["id"]))
    return out


def variable_use_notes(d, types):
    """A30: sentences under the Variable types table from data_type.variable_use: SCALAR_ONLY -> no arrays of the type, NONE -> no variables of the type."""
    def names(use):
        ts = [t for t in types if t.get("variable_use") == use and t.get("operation") != "REMOVE"]
        return [t["name"] for t in sorted(ts, key=lambda t: t["id"])]
    out = []
    for use, text in (("SCALAR_ONLY", "No arrays of %s."), ("NONE", "No variables of type %s.")):
        n = names(use)
        if n:
            out.append(text % ", ".join(n))
    return out


def code_attribute_maps(d):
    """A40: the intrinsic attributes (table code_attribute) of the screen codes ("S") and of the character codes ("C"), by row id:
    [{"label", "rgb", "following", "inverse"}]; empty without the data."""
    out = {"S": defaultdict(list), "C": defaultdict(list)}
    try:
        rows = d.q("SELECT a.*, k.code AS kcode, k.name AS kname, k.value_type, c.name AS cname, c.rgb AS crgb, p.name AS pname "
                   "FROM code_attribute a JOIN attribute_kind k ON k.id = a.attribute_kind_id "
                   "LEFT JOIN color c ON c.id = a.color_id LEFT JOIN palette p ON p.id = a.palette_id ORDER BY a.id")
    except sqlite3.OperationalError:          # database without the table
        return out
    for r in rows:
        if r["value_type"] == "BOOLEAN":
            label = r["kname"] if r["value"] else r["kname"] + ": no"
        elif r["value_type"] == "COLOR":
            label = "%s: %s" % (r["kname"], r["cname"] or "")
        else:
            label = "%s: %s" % (r["kname"], r["pname"] or "")
        item = {"label": label, "rgb": r["crgb"] if r["value_type"] == "COLOR" else None, "following": r["scope"] == "FOLLOWING",
                "kcode": r["kcode"], "on": bool(r["value"]) if r["value_type"] == "BOOLEAN" else None,
                "inverse": r["kcode"] == "INVERSE" and bool(r["value"]) and r["scope"] == "CELL"}
        if r["screen_code_id"] is not None:
            out["S"][r["screen_code_id"]].append(item)
        else:
            out["C"][r["character_code_id"]].append(item)
    return out


def modifier_count(mod):
    """A62: how many modifier keys a key row needs ('' -> 0, 'SHIFT' -> 1, 'SHIFT+CTRL' -> 2)."""
    return len([x for x in re.split(r"[+\s]+", (mod or "").strip()) if x])


def pick_primary(codes, mods):
    """A62: the primary character code among the codes that print one screen code. One code: that code. Several: the typable one that a key
    alone gives, else the one whose key needs the fewest modifiers; a tie, or no key at all: None (the owner chooses, or nothing to choose).
    mods = {character code: fewest modifiers of a key that gives it}."""
    codes = sorted(set(codes))
    if len(codes) == 1:
        return codes[0]
    typable = [c for c in codes if c in mods]
    if not typable:
        return None
    best = min(mods[c] for c in typable)
    top = [c for c in typable if mods[c] == best]
    return top[0] if len(top) == 1 else None


def printed_by_text(first, more):
    """A40: 'character code 193 (and 1, 129)' (primary outside the parentheses), 'character codes 1, 129' without a primary,
    'no character code' when none prints the screen code."""
    if first:
        return "character code %d" % first[0] + (" (and %s)" % ", ".join(str(x) for x in more) if more else "")
    if more:
        return ("character codes " if len(more) > 1 else "character code ") + ", ".join(str(x) for x in more)
    return "no character code"


def ranges_text(nums):
    """A61: 32, 97-108, 110 from a list of numbers (runs of three or more as a range)."""
    nums = sorted(set(nums))
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append("%d-%d" % (nums[i], nums[j]) if j - i >= 2 else ", ".join(str(x) for x in nums[i:j + 1]))
        i = j + 1
    return ", ".join(out)


# the attributes of a cell that are drawn as a small tag top right (A61); the effect of bright, underline and conceal is also drawn in the cell
CELL_ATTR_TAGS = {"FLASH": "F", "BRIGHT": "B", "UNDERLINE": "U", "CONCEAL": "H", "DOUBLE_HEIGHT": "D", "DOUBLE_WIDTH": "W"}


def special_screen_rows(d, mid, attr_maps, printed_by, primary):
    """A41: the screen codes that the video hardware interprets (hw_interpreted = 1) of a machine, grouped by code:
    [{"code", "rows": [{mode, effect, set, attrs, printed, notes}]}]."""
    try:
        try:
            srows = d.q("SELECT sc.* FROM v_machine_screen_code v JOIN screen_code sc ON sc.id = v.screen_code_id "
                        "WHERE v.machine_id = ? AND sc.hw_interpreted = 1 ORDER BY sc.code, sc.mode_id", mid)
        except sqlite3.OperationalError:          # database before the sets of the modules
            srows = d.q("SELECT * FROM screen_code WHERE machine_id = ? AND hw_interpreted = 1 ORDER BY code, mode_id", mid)
        modes = {m["id"]: m["name"] for m in d.q("SELECT id, name FROM character_mode")}
    except sqlite3.OperationalError:
        return []
    by = defaultdict(list)
    for r in srows:
        pb = sorted(printed_by.get((mid, r["code"]), ()))
        prim = primary.get((mid, r["code"]))
        by[r["code"]].append({"id": r["id"], "name": r["name"], "evidence": r["evidence"], "verified": r["verified"],
                              "mode": modes.get(r["mode_id"]), "effect": r["hw_effect"],
                              "set": (d.q("SELECT name FROM charset WHERE id = ?", r["selects_charset_id"])[0]["name"]
                                      if r["selects_charset_id"] else None),
                              "attrs": [a["label"] + (" (for the following cells)" if a["following"] else "") for a in attr_maps["S"].get(r["id"], [])],
                              "printed": printed_by_text([prim] if prim in pb else [], [x for x in pb if x != prim]) if pb else "",
                              "notes": r["notes"]})
    return [{"code": c, "rows": v} for c, v in sorted(by.items())]


# machines whose character grid uses the new cell format (user rule of 2026-12-24, tried on the Apple I first)
# One source text for the reliability marks (rule A48): the popup (static/evidence_defs.js) and the page reliability.html.
EVIDENCE_TEXT = [("M", "Manual", "A source states it (manual, listing, datasheet); not tested."),
                 ("T", "Tested", "Checked on the machine or an emulator (the two are not told apart)."),
                 ("I", "Inferred", "Deduced (for example proposed by Claude, from a listing or by analogy): neither stated by a source nor tested."),
                 ("V", "Verified", "The circle is filled: the editor has checked this row. Only the editor sets it: what Claude writes starts unverified.")]
GENEALOGY_TEXT = [("N", "Not yet read on a source", "The place of this node or link in the genealogy has not been read on a source yet: it rests on the features and the dates."),
                  ("D", "In doubt", "A source states it, but other sources dispute it or it is only probable.")]
FMT2_MACHINES = None          # None = every machine (being tried: the rule is not frozen)



def control_fallback(d, did, machine_ids, code):
    """A53: the name of a control code that has none in the source, by the naming convention of the dialect (column control_name_fallback of
    its layers, the last one that states it wins): ASCII_ABBREVIATION (standard ASCII abbreviation), CONTROL_LETTER (codes 1-26 are CTRL + A..Z),
    NONE. A dialect that does not state it uses the ASCII abbreviation on machines with an ASCII encoding. Returns (text, how) or (None, "NONE")."""
    conv = d.name_convention(did)
    if conv == "CONTROL_LETTER" and code is not None and 1 <= code <= 26:
        return "CTRL + " + chr(64 + code), "CONVENTION"
    if conv in (None, "ASCII_ABBREVIATION"):
        for mid in machine_ids:
            a = d.ascii_name(mid, code)
            if a:
                return a["abbreviation"], "ASCII"
    return None, "NONE"


def control_names(r):
    """A53: short and long name of a control code row. `name` is the short designation of the source or, when the source has none, its long
    name; `full_name` (when present) is the long name that goes with a short one."""
    name, full = (r.get("name") or None), (r.get("full_name") or None)
    return (name if full else None), (full or name)

def control_code_rows(d, did, machines, typed_by_code):
    """A39: the control codes of the dialect (kind CONTROL of its layers and of the firmware of its machines), grouped by code:
    [{"code", "rows": [{name, mode, action, typed, source, evidence, notes}]}]. Order: code, then mode. Empty without the data."""
    try:
        rows = [dict(r, _src=("layer", d.layers[r["layer_id"]]["name"] if r["layer_id"] in d.layers else "")) for r in
                d.layered("character_code", ("code", "mode_id"), did) if r["kind"] == "CONTROL"]
        mids = [m["m"]["id"] for m in machines]
        fids = sorted({x["firmware_id"] for mid in mids for x in d.q("SELECT firmware_id FROM v_machine_module WHERE machine_id = ?", mid)
                       if x["firmware_id"]})
        if fids:
            for r in d.q("SELECT * FROM character_code WHERE kind = 'CONTROL' AND operation <> 'REMOVE' AND firmware_id IN (%s)"
                         % ",".join(str(f) for f in fids)):
                fw = d.q("SELECT name FROM firmware WHERE id = ?", r["firmware_id"])
                rows.append(dict(r, _src=("firmware", fw[0]["name"] if fw else "")))
        mode_name = {m["id"]: m["name"] for m in d.q("SELECT id, name FROM character_mode")}
    except (sqlite3.OperationalError, KeyError):          # database without the columns
        return []
    by_code = defaultdict(list)
    for r in rows:
        typed = list(dict.fromkeys(typed_by_code[(None, r["code"])] + [t for mid in {m["m"]["id"] for m in machines}
                                                                   for t in typed_by_code[(mid, r["code"])]]))
        if not r["action"]:          # the panel lists only the codes that have an action
            continue
        short, long_ = control_names(r)
        by_code[r["code"]].append({"name": r["name"], "short": short, "long": long_, "src": d.fact_marks([("character_code", r["id"])]), "mode": mode_name.get(r["mode_id"]), "action": r["action"], "typed": typed,
                                   "source": r["_src"][1], "evidence": r["evidence"], "notes": r["notes"], "_m": r["mode_id"] or 0})
    out = [{"code": c, "rows": sorted(v, key=lambda x: (x["_m"], x["source"]))} for c, v in sorted(by_code.items())]
    return out


FEATURE_LABEL = {"TRUTH_TEST": "Condition", "LINE_NUMBERS": "Line numbers"}     # short label of a feature in the cell of the allowed values


def group_features(d, rows, entry_dialects):
    """Features of a parameter (the "Allowed values" cell of the entry page; rule A49): the dialects that have the same feature with
    the same value are one line. The dialects are named only when they are not all the dialects of the entry. "to verify" once for a
    line when some row of it is not verified."""
    groups = {}
    for n in rows:
        text = d.feature_text(n["feature_kind_id"], n["value"])
        g = groups.setdefault((n["feature_kind_id"], text), {"name": FEATURE_LABEL.get(n.get("code"), n["name"]), "value": text, "listed": text != n["value"],
                                                                   "dialects": [], "verified": True})
        if n["dialect_id"] not in {x["id"] for x in g["dialects"]}:
            g["dialects"].append(n["dialect"])
        g["verified"] = g["verified"] and bool(n["verified"])
    out = list(groups.values())
    for g in out:
        g["all_dialects"] = {x["id"] for x in g["dialects"]} >= set(entry_dialects)
    return out


PARAM_GROUPS = ["Expressions", "Literals", "Variable names", "Specialised"]


def parameter_groups(d, parameter_kinds, limits):
    """Parameter types grouped by nature (rule A30): Expressions, Literals, Variable names, Specialised."""
    groups = {g: [] for g in PARAM_GROUPS}
    for x in parameter_kinds:
        p = x["p"]
        nat = p["nature"]
        code = p["code"]
        is_line = bool(p.get("is_line_number")) or "LINE" in code
        std = d.standard_types.get(d.data_types[p["data_type_id"]].get("standard_type_id")) if p.get("data_type_id") else None
        if nat == "EXPRESSION":
            grp, acc = "Expressions", None
        elif nat == "LITERAL":
            grp, acc = ("Specialised" if is_line else "Literals"), None
        elif nat in ("VARIABLE", "ARRAY_NAME", "ARRAY_ELEMENT"):
            grp = "Variable names"
            vk = x["variable_kind"]
            vstd = d.standard_types.get(d.data_types[vk["data_type_id"]].get("standard_type_id")) if vk else None
            form = {"VARIABLE": "Scalar", "ARRAY_NAME": "Array", "ARRAY_ELEMENT": "Array element"}[nat]
            acc = form + (", " + vstd["name"].lower() if vstd else (", " + d.data_types[vk["data_type_id"]]["name"].lower() if vk else ""))
        else:
            grp = "Specialised"
            acc = {"STATEMENT": "A statement", "FREE_TEXT": "Text", "FUNCTION_NAME": "A function name",
                   "PROGRAM_AREA": "A program area"}.get(nat)
        if acc is None:
            if std:
                acc = "%s only" % std["name"]
            else:
                tc = x["type_class"]["code"] if x["type_class"] else None
                acc = CLASS_ACCEPTS.get(tc, "")
                if nat == "CONDITION":
                    cv = {"BOOLEAN": "Boolean", "INTEGER": "Integer", "NUMERIC": "Any numeric type"}.get(p.get("condition_value"))
                    acc = cv or (acc or "")
        lim = (range_text(p.get("minimum"), p.get("maximum")) if p.get("minimum") is not None or p.get("maximum") is not None
               else limits.get(p["id"])) if is_line else None      # limits are those of the line numbers only
        groups[grp].append({"p": p, "accepts": acc, "limits": lim})
    return [{"title": g, "rows": groups[g]} for g in PARAM_GROUPS if groups[g]]


def dialect_has_table(d, kind, dia):
    """False only when the dialect (its layers, or its machines for a table of the machines) declares the table as not applicable."""
    if kind["scope"] == "DIALECT":
        states = [d.table_status.get((kind["id"], "L", s["layer_id"])) for s in d.stacks[dia["id"]]]
    else:
        states = [d.table_status.get((kind["id"], "M", m["machine_id"])) for m in d.dialect_machines(dia["id"])]
    states = [x for x in states if x]
    return not (states and all(x["status"] == "NOT_APPLICABLE" for x in states))


MACHINE_TABLE_PANELS = {"FIRMWARE_COMMANDS": "firmware"}


def monitor_row(d, action_rows, dialects, machine=None):
    """Row "Monitor" of the tables (user rule of 2026-12-14): the action SYS_MONITOR points to the section of the firmware that is the
    monitor (form_action.firmware_id / procedure_action.firmware_id), not to the table of the machine. No firmware recorded: gap."""
    fws, seen = [], set()
    for r in action_rows:
        fid = r.get("firmware_id") if hasattr(r, "get") else None
        if fid and fid not in seen:
            seen.add(fid)
            fw = d.firmwares.get(fid)
            if not fw:
                continue
            cands = [machine] if machine else [d.machines[x["machine_id"]] for dia in dialects for x in d.dialect_machines(dia["id"])]
            mids = {fw["machine_id"]} if fw.get("machine_id") else set()
            if fw.get("hardware_module_id"):
                try:
                    mids |= {x["machine_id"] for x in d.q("SELECT machine_id FROM v_machine_module WHERE hardware_module_id = ?", fw["hardware_module_id"])}
                except sqlite3.OperationalError:
                    pass
            host = next((m for m in cands if m["id"] in mids), None) or (d.machines.get(fw["machine_id"]) if fw.get("machine_id") else None)
            fws.append({"name": fw["name"], "machine": host, "anchor": "fw-" + fw["code"]})
    return {"k": {"name": "Monitor", "code": "MONITOR"}, "why": ["action SYS_MONITOR"], "monitor": fws}


def entry_tables(d, e, dialects):
    """Tables of the dialects used by the entry (view v_entry_table_kind), in the order of table_kind (rule A12): for each table
    the dialects that have it grouped by family; the reason is given only when it is an action."""
    try:
        rows = d.q("SELECT * FROM v_entry_table_kind WHERE entry_id = ?", e["id"])
    except sqlite3.OperationalError:          # database without the view
        return []
    why = defaultdict(set)
    for r in rows:
        if r["rule"] == "ACTION":
            why[r["table_kind_id"]].add(RULE_TEXT["ACTION"].format(r["detail"] or "").strip())
        else:
            why[r["table_kind_id"]]
    out = []
    monitor_kinds = {r["table_kind_id"] for r in rows if r["rule"] == "ACTION" and r["detail"] == "SYS_MONITOR"}
    monitor_done = False
    for kid in sorted(why, key=lambda k: d.table_kinds[k]["position"]):
        k = d.table_kinds[kid]
        if kid in monitor_kinds and len(why[kid]) == 1:          # reached only through SYS_MONITOR: row Monitor
            if not monitor_done:
                monitor_done = True
                acts = [fa for f in d.entry_forms[e["id"]] for fa in d.form_actions[f["id"]]
                        if d.actions[fa["action_id"]]["code"] == "SYS_MONITOR"]
                out.append(dict(monitor_row(d, acts, dialects), panel="tables", families=[], machines=[], machine_panel="", all=False, n=0))
            continue
        has = [x for x in dialects if dialect_has_table(d, k, x)]
        fams = {}
        for x in has:
            fams.setdefault(x["name"], []).append(x)
        families = [(name, [(x, dialect_name(x) if len(m) == 1 or not x["version"] or dialect_name(x) == x["name"] else x["version"]) for x in m], len(m) == 1)
                    for name, m in fams.items()]
        machines = []
        if k["scope"] == "MACHINE":          # rule A12b: the tables of the machines of the dialects
            for x in dialects:
                for r in d.dialect_machines(x["id"]):
                    st = d.table_status.get((k["id"], "M", r["machine_id"]))
                    m = d.machines[r["machine_id"]]
                    if not (st and st["status"] == "NOT_APPLICABLE") and m not in machines:
                        machines.append(m)
        out.append({"k": k, "why": sorted(why[kid]), "panel": TABLE_PANELS.get(k["code"], "tables"), "families": families,
                    "machines": machines, "machine_panel": MACHINE_TABLE_PANELS.get(k["code"], ""),
                    "all": len(has) == len(dialects) and len(dialects) > 1, "n": len(has)})
    return out


# Classes of the rows of the table of precedence, in the order of the panel (rule A35). The class of a form is operator_class
# (the vocabulary of base.sql); the unary arithmetic forms (actions OP_NEG, OP_POS) are a class of their own; MEMORY is the old name of
# INDIRECTION. "Function call" has no entry of the category Operator: its two rows are always present.
OP_CLASS_ORDER = ["FUNCTION_CALL", "GROUPING", "UNARY_ARITHMETIC", "ARITHMETIC", "STRING", "LOGICAL", "BITWISE", "CONDITIONAL",
                  "RELATIONAL", "INDIRECTION"]
OP_CLASS_NAME = {"FUNCTION_CALL": "Function call", "GROUPING": "Grouping", "UNARY_ARITHMETIC": "Unary arithmetic",
                 "ARITHMETIC": "Arithmetic", "STRING": "String", "LOGICAL": "Logical", "BITWISE": "Bitwise",
                 "CONDITIONAL": "Conditional", "RELATIONAL": "Relational", "INDIRECTION": "Indirection"}


ASSOC_TEXT = {"LEFT": "left to right", "RIGHT": "right to left", "NONE": "not applicable"}


def operator_rows(d, entries):
    """Rows of the panel Operator precedence: [{"precedence", "cls", "class_name", "assoc", "items": [{"e", "title"}], "gap"}].
    One row for each (precedence, class, associativity); the rows with the same precedence follow the order of the classes. The
    parentheses, the unary plus and the two calls of functions (intrinsic, defined by the user) are always in the list: without data
    their row is a gap (precedence and associativity not recorded)."""
    groups, where = {}, {}
    seq = 0
    have_unary_plus = False
    for x in entries:
        forms = [f for f in d.entry_forms[x["id"]] if f.get("precedence") is not None]
        for f in forms:
            acts = {d.actions[fa["action_id"]]["code"] for fa in d.form_actions[f["id"]]}
            oc = d.operator_classes.get(f.get("operator_class_id"))
            code = oc["code"] if oc else "ARITHMETIC"
            code = "INDIRECTION" if code == "MEMORY" else code
            if acts & {"OP_NEG", "OP_POS"}:
                code = "UNARY_ARITHMETIC"
            if "OP_POS" in acts:
                have_unary_plus = True
            key = (f["precedence"], code, f.get("associativity"))
            if key not in groups:
                seq += 1
                groups[key] = {"precedence": f["precedence"], "cls": code, "assoc": f.get("associativity"), "items": [], "gap": False, "seq": seq}
            same = next((i for i in groups[key]["items"] if i["e"]["id"] == x["id"]), None)
            if same is None:          # an entry once in a row; the forms that it has in the row are kept for the circle and the popup
                groups[key]["items"].append({"e": x, "title": f["title"], "order": f["id"], "forms": [f]})
            else:
                same["forms"].append(f)
            where.setdefault(x["id"], set()).add(key)
    rows = sorted(groups.values(), key=lambda r: (-r["precedence"], OP_CLASS_ORDER.index(r["cls"]) if r["cls"] in OP_CLASS_ORDER else 99, r["seq"]))
    if not rows:
        return []
    for r in rows:
        r["items"].sort(key=lambda i: i["order"])
        r["class_name"] = OP_CLASS_NAME.get(r["cls"], r["cls"].title())
        r["src"] = d.fact_marks([("syntax_form", f["id"]) for i in r["items"] for f in i["forms"]])
        r["pp"] = [{a: b for a, b in {"o": i["e"]["name"], "t": f["title"], "p": r["precedence"], "a": ASSOC_TEXT.get(r["assoc"], "not recorded"),
                                      "e": (f.get("evidence") or "")[:1] or None, "f": 1 if f.get("verified") else None,
                                      "src": d.fact_marks([("syntax_form", f["id"])])}.items() if b not in (None, "", [])}
                   for i in r["items"] for f in i["forms"]]
        for i in r["items"]:          # the circles of the operator: one for each distinct evidence of its forms
            i["ev"] = list(dict.fromkeys(((f.get("evidence") or "")[:1], 1 if f.get("verified") else 0) for f in i["forms"] if f.get("evidence")))
        for i in r["items"]:          # the form is named only when the entry is in more than one row
            if len(where[i["e"]["id"]]) < 2:
                i["title"] = None
    gaps = []
    if not any(r["cls"] == "GROUPING" for r in rows):
        gaps.append((0, "GROUPING", [{"e": None, "title": None, "text": "( )"}]))
    if not have_unary_plus:
        gaps.append((1, "UNARY_ARITHMETIC", [{"e": None, "title": "unary plus", "text": "+"}]))
    gaps = [(0, "FUNCTION_CALL", [{"e": None, "title": None, "text": "intrinsic function, SIN(x)"}]),
            (0, "FUNCTION_CALL", [{"e": None, "title": None, "text": "function defined by the user"}])] + gaps
    for pos, code, items in reversed(gaps):
        row = {"precedence": None, "cls": code, "assoc": None, "items": items, "gap": True, "class_name": OP_CLASS_NAME[code]}
        if code == "UNARY_ARITHMETIC":          # after the other unary operators
            idx = max([i for i, r in enumerate(rows) if r["cls"] == "UNARY_ARITHMETIC"], default=-1) + 1
            if idx == 0:
                idx = next((i for i, r in enumerate(rows) if r["cls"] == "ARITHMETIC"), len(rows))
            rows.insert(idx, row)
        else:          # function calls and parentheses: at the top
            top = 0 if code == "FUNCTION_CALL" else sum(1 for r in rows if r["gap"] and r["cls"] == "FUNCTION_CALL")
            rows.insert(top, row)
    return rows


ERROR_POPUP_ENTRIES = 5      # entries listed in the popup of an error (A72)


def error_rows(d, did):
    """A37: rows of the panel Error messages: numbered errors first (ascending), then the ones without a number (alphabetical by message);
    each row has `raised_by` (entries of the dialect that list the error, A11), `trappable` (False only when error.trappable is 0;
    NULL means the dialect has no trapping mechanism) and, for a WARNING (severity, behaviour: ONCE, REPEATS, ESCALATES), `escalates`
    (the error it becomes). A database without these columns reads every row as an ERROR."""
    rows = d.q("SELECT e.* FROM v_dialect_error x JOIN error e ON e.id = x.error_id WHERE x.dialect_id = ?", did)
    raised = {}
    causes = {}       # (error, entry) -> (cause, evidence) of the first row that has a cause (A72)
    try:
        for r in d.q("SELECT error_id, entry_id, cause, evidence FROM v_entry_error WHERE dialect_id = ? AND error_id IS NOT NULL "
                     "ORDER BY position, form_id, parameter_id", did):
            raised.setdefault(r["error_id"], set()).add(r["entry_id"])
            key = (r["error_id"], r["entry_id"])
            if key not in causes or (not causes[key][0] and r["cause"]):
                causes[key] = (r["cause"], r["evidence"])
    except sqlite3.OperationalError:
        pass
    out = []
    for r in rows:
        r = dict(r)
        r["raised_by"] = sorted((d.entries[i] for i in raised.get(r["id"], ()) if i in d.entries), key=lambda e: e["name"].upper())
        r["trappable"] = r.get("trappable", 1) != 0      # NULL (no trapping mechanism) is not "cannot be trapped": only 0 is
        r["severity"] = r.get("severity") or "ERROR"
        r["warning"] = r["severity"] == "WARNING"
        r["layer"] = d.layers.get(r["layer_id"])
        r["src"] = d.fact_marks([("error", r["id"])])
        rb = []
        for x in r["raised_by"][:ERROR_POPUP_ENTRIES]:
            cause, ev = causes.get((r["id"], x["id"]), (None, None))
            rb.append({a: b for a, b in {"n": x["name"], "u": entry_url(x), "c": cause, "e": (ev or "")[:1] or None}.items() if b})
        pop = {"n": r["message"], "no": r["number"], "d": r.get("description"), "e": (r.get("evidence") or "")[:1] or None,
               "f": 1 if r.get("verified") else None, "src": r["src"], "rb": rb,
               "more": max(0, len(r["raised_by"]) - ERROR_POPUP_ENTRIES) or None}
        r["dp"] = {a: b for a, b in pop.items() if b not in (None, "", [])}
        out.append(r)
    by_id = {r["id"]: r for r in out}
    for r in out:                                     # a warning that ends in an error: the error it becomes (A37)
        tid = r.get("escalates_to_error_id")
        if r["warning"] and tid:
            r["escalates"] = by_id.get(tid) or (dict(d.q("SELECT * FROM error WHERE id = ?", tid)[0]) if d.q("SELECT 1 FROM error WHERE id = ?", tid) else None)
    out.sort(key=lambda r: (r["number"] is None, r["number"] if r["number"] is not None else 0, r["message"].upper()))
    return out


def firmware_short_name(fw):
    """Short name of a firmware for the column Where: the word in brackets when it is a single word (WozMon, ACI), else the name."""
    m = re.search(r"\(([^()\s]+)\)", fw["name"])
    return m.group(1) if m else fw["name"]


def firmware_where(d, cmd, dia, machine=None):
    """Where a firmware command is shown: its name, the firmware that carries it (short name) and the machine page that holds the
    section of that firmware (anchor fw-<code>)."""
    fw = d.firmwares.get(cmd["firmware_id"])
    host = None
    if fw:
        mids = {fw["machine_id"]} if fw.get("machine_id") else set()
        if fw.get("hardware_module_id"):
            try:
                mids |= {x["machine_id"] for x in d.q("SELECT machine_id FROM v_machine_module WHERE hardware_module_id = ?",
                                                      fw["hardware_module_id"])}
            except sqlite3.OperationalError:
                pass
        cands = [machine] if machine else [d.machines[x["machine_id"]] for x in d.dialect_machines(dia["id"])]
        host = next((m for m in cands if m["id"] in mids), None) or (d.machines.get(fw["machine_id"]) if fw.get("machine_id") else None)
    return {"command": cmd["name"], "firmware": firmware_short_name(fw) if fw else "", "machine": host,
            "anchor": ("fw-" + fw["code"]) if fw else ""}


def procedure_steps(d, p, dia, machine):
    """Steps of a procedure for the table of the panel (rule A32): number, text, kind, Where (the firmware command of the step with the
    firmware that carries it, linked to the section of the firmware on the machine page) and the expected result."""
    out = []
    for s in d.steps[p["id"]]:
        where = None
        cmd = d.firmware_commands.get(s["firmware_command_id"]) if s["firmware_command_id"] else None
        if cmd:
            where = firmware_where(d, cmd, dia, machine)
        elif s["entry_id"] and s["entry_id"] in d.entries:
            where = {"entry": d.entries[s["entry_id"]]}
        out.append({"n": s["position"], "kind": s["kind"], "text": s["text"], "where": where, "result": s["expected_result"],
                    "evidence": s.get("evidence"), "verified": s.get("verified")})
    return out


EDITOR_CLASS_LABEL = {"NONE": "none: the line is retyped whole", "RECALL": "a command or a key recalls the line",
                      "EDIT_ENVIRONMENT": "EDIT environment with commands", "FULL_SCREEN": "full-screen editor"}


def editing_data(d, dia):
    """Panel Editing (rule A31): the configurations of the editor of the dialect (editor_config, layered), each with how it is selected
    (editor_config_switch) and the rows of its two tables, "Line entry" and "Line editing" (editor_row, in the order of the
    operations). Empty when the database has no such tables or no configuration."""
    configs = d.layered("editor_config", ("code",), dia["id"])
    if not configs:
        return []
    ops = {r["id"]: r for r in d.q("SELECT * FROM editor_operation")}
    keys = {r["id"]: r for r in d.q("SELECT * FROM key_code")}
    out = []
    for c in sorted(configs, key=lambda r: (r["position"], r["id"])):
        rows = {"ENTRY": [], "EDIT": []}
        for r in d.q("SELECT * FROM editor_row WHERE config_id = ? ORDER BY position, id", c["id"]):
            d.fs_over("editor_row", r)
            k, cmd = keys.get(r["key_code_id"]), d.firmware_commands.get(r["firmware_command_id"]) if r["firmware_command_id"] else None
            label = None
            if k:
                label = " + ".join(x for x in (k["modifier"], k["key"]) if x)
            rows[r["part"]].append({"op": ops[r["operation_id"]], "r": r, "key": label,
                                    "entry": d.entries.get(r["entry_id"]) if r["entry_id"] else None,
                                    "command": firmware_where(d, cmd, dia) if cmd else None,
                                    "source": d.sources.get(r["source_id"])})
        for part in rows:
            rows[part].sort(key=lambda x: (x["op"]["position"], x["r"]["position"], x["r"]["id"]))
        switches = []
        for sw in d.q("SELECT * FROM editor_config_switch WHERE config_id = ?", c["id"]):
            cmd = d.firmware_commands.get(sw["firmware_command_id"]) if sw["firmware_command_id"] else None
            switches.append({"sw": sw, "entry": d.entries.get(sw["entry_id"]) if sw["entry_id"] else None,
                             "command": firmware_where(d, cmd, dia) if cmd else None,
                             "procedure": d.procedures.get(sw["procedure_id"]) if sw["procedure_id"] else None})
        out.append({"c": c, "class_label": EDITOR_CLASS_LABEL.get(c["editor_class"], c["editor_class"]),
                    "edit_entry": d.entries.get(c["edit_entry_id"]) if c["edit_entry_id"] else None,
                    "switches": switches, "entry_rows": rows["ENTRY"], "edit_rows": rows["EDIT"]})
    return out


def procedure_tables(d, p, dia, machine):
    """Tables that a procedure brings in through its actions (action_table_kind): the action SYS_MONITOR gives the row Monitor (link to
    the firmware section, A12c); the others the tables of the machines (rule A12b); a machine declared not applicable is left out."""
    try:
        rows = d.q("SELECT DISTINCT atk.table_kind_id, a.code FROM procedure_action pa JOIN action a ON a.id = pa.action_id "
                   "JOIN action_table_kind atk ON atk.action_id = pa.action_id WHERE pa.procedure_id = ? ORDER BY atk.table_kind_id", p["id"])
    except sqlite3.OperationalError:
        return []
    out = []
    for kid in dict.fromkeys(r["table_kind_id"] for r in rows):
        k = d.table_kinds[kid]
        codes = sorted({r["code"] for r in rows if r["table_kind_id"] == kid})
        if codes == ["SYS_MONITOR"]:
            acts = [x for x in d.procedure_actions[p["id"]] if d.actions[x["action_id"]]["code"] == "SYS_MONITOR"]
            out.append(monitor_row(d, acts, [dia], machine))
            continue
        if k["scope"] != "MACHINE":
            continue
        cands = [machine] if machine else [d.machines[r["machine_id"]] for r in d.dialect_machines(dia["id"])]
        ms = []
        for m in cands:
            st = d.table_status.get((kid, "M", m["id"]))
            if not (st and st["status"] == "NOT_APPLICABLE") and m not in ms:
                ms.append(m)
        out.append({"k": k, "why": ["action " + ", ".join(codes)], "machines": ms, "machine_panel": MACHINE_TABLE_PANELS.get(k["code"], "")})
    return out


def initial_text(state):
    """Initial value of a state of the firmware (user decision 2026-12-27): initial_kind VALUE shows the text, NOT_STATED is a gap to verify,
    NOT_INITIALIZED says the machine does not set it; a row without a kind (data not migrated yet) shows its text as it is."""
    kind = state.get("initial_kind")
    if kind == "NOT_STATED":
        return "to verify"
    if kind == "NOT_INITIALIZED":
        return "not initialized by the machine"
    return state.get("initial_value") or ""


SYNTAX_DIFF_KIND = {"MANUAL_ERROR": "Manual error", "MANUAL_OMISSION": "Manual omission", "NOTATION": "Notation",
                    "VERSION": "Another version", "EXAMPLE": "Example", "OTHER": "Other"}


def syntax_why(d, form_id):
    """The explanation of the difference between the manual syntax and the rebuilt one (table syntax_difference), or None."""
    r = d.syntax_diff.get(form_id)
    if not r:
        return None
    return {"kind": SYNTAX_DIFF_KIND.get(r["kind"], r["kind"]), "description": r["description"], "evidence": r["evidence"],
            "verified": r.get("verified"), "id": r["id"]}


def place_text(page, location):
    """Where in a source (rule A50): the page as "p. 52" (the column holds the number only; a text that starts with a letter is kept), then
    the location after a dot ("p. 52 · sec. 3"); a location alone has no page."""
    pg = str(page).strip() if page not in (None, "") else ""
    if pg and not re.match(r"[A-Za-z]{1,4}\. ", pg):          # a text that starts with an abbreviation ("p. 52", "sec. 3") is kept; A-3, xii, 7.2 are pages
        pg = "p. " + pg
    if location and (location.strip() == pg or pg.endswith(" \u00b7 " + location.strip())):          # page and location with the same text, or the page already ends with the location: shown once
        location = None
    return " \u00b7 ".join(x for x in (pg, location) if x)


def feature_value_is_literal(value):
    """Rule A34: the value of a characteristic is in code font only when it is a literal: one character, or a code with a prefix ($3A, &H3A, 0x3A); any other value is plain text."""
    v = (value or "").strip()
    return bool(v) and (len(v) == 1 or re.fullmatch(r"(\$|&H?|0x)[0-9A-Fa-f]+", v) is not None)


LAYER_NOTE_MAX = 120          # characters of the note of a layer (rule A33)


def layer_rows(d, dia):
    """Panel Layers (rule A33): the layers of the dialect from the topmost to the core, with the presence (always, or with the module
    that holds it, linked to its section of the machine page), author, year, the number of entries it adds, replaces or removes,
    and its note when it is short enough."""
    counts = defaultdict(lambda: defaultdict(int))
    for r in d.q("SELECT layer_id, operation, COUNT(*) AS n FROM entry GROUP BY layer_id, operation"):
        counts[r["layer_id"]][r["operation"]] = r["n"]
    machines = [d.machines[x["machine_id"]] for x in d.dialect_machines(dia["id"])]
    out = []
    for s in sorted(d.stacks[dia["id"]], key=lambda x: -x["position"]):
        layer = d.layers[s["layer_id"]]
        module = link = None
        if layer.get("hardware_module_id"):
            try:
                mod = d.q("SELECT * FROM hardware_module WHERE id = ?", layer["hardware_module_id"])
                mm = {x["machine_id"] for x in d.q("SELECT machine_id FROM machine_hardware_module WHERE hardware_module_id = ?",
                                                   layer["hardware_module_id"])}
                fw = d.q("SELECT code FROM firmware WHERE hardware_module_id = ? ORDER BY id LIMIT 1", layer["hardware_module_id"])
            except sqlite3.OperationalError:
                mod, mm, fw = [], set(), []
            if mod:
                module = mod[0]["name"]
                host = next((m for m in machines if m["id"] in mm), None)
                if host:
                    link = machine_url(host) + "#" + (("fw-" + fw[0]["code"]) if fw else "module-" + mod[0]["code"])
        c = counts[layer["id"]]
        parts = [f"{verb} {c[op]}" for op, verb in (("ADD", "adds"), ("REPLACE", "replaces"), ("REMOVE", "removes")) if c.get(op)]
        note = (layer.get("notes") or "").strip()
        out.append({"position": s["position"], "layer": layer, "presence": s.get("presence") or "REQUIRED", "module": module,
                    "module_link": link, "parties": d.parties("SELECT x.party_id, p.name AS party_name, x.role FROM layer_party x JOIN party p ON p.id = x.party_id "
                                                                    "WHERE x.layer_id = ? ORDER BY x.role DESC, x.position", layer["id"]),
                    "entries": ", ".join(parts), "note": note if len(note) <= LAYER_NOTE_MAX else None,
                    "note_too_long": len(note) > LAYER_NOTE_MAX})
    return out


def build_memory_map(pointers, memory_areas):
    """Rule A65: the areas of memory drawn in order from the pointers that delimit them (START and END of the area PROGRAM, VARIABLES and of
    the pairs of OTHER). A limit with no pointer is open ('?'); two areas touch only when the END of the first is the START of the next (the same
    name), otherwise a gap '?' is drawn; an area of the table memory_area with no pointer is listed as of unknown position."""
    def label(p):
        return "$%04X" % p["fixed_value"] if p.get("fixed_value") is not None else p["name"]
    def first(area, kind):
        return next((p for p in pointers.get(area, []) if p["kind"] == kind), None)
    segs = []
    for area, title in (("PROGRAM", "Program"), ("VARIABLES", "Variables")):
        a, b = first(area, "START"), first(area, "END")
        if a or b:
            segs.append({"title": title, "sub": None, "start": label(a) if a else None, "end": label(b) if b else None,
                         "sname": a["name"] if a else None, "ename": b["name"] if b else None})
    starts = [p for p in pointers.get("OTHER", []) if p["kind"] == "START"]
    ends = [p for p in pointers.get("OTHER", []) if p["kind"] == "END"]
    for i in range(max(len(starts), len(ends))):
        a = starts[i] if i < len(starts) else None
        b = ends[i] if i < len(ends) else None
        if not (a and b):          # a single pointer of OTHER (a stack pointer, a buffer) is not an area
            continue
        segs.append({"title": "–".join(x["name"] for x in (a, b) if x), "sub": (a or b).get("points_to"),
                     "start": label(a) if a else None, "end": label(b) if b else None,
                     "sname": a["name"] if a else None, "ename": b["name"] if b else None})
    if not segs:
        return None
    items = []
    for i, sg in enumerate(segs):
        if i:
            prev = segs[i - 1]
            if not (prev["ename"] and prev["ename"] == sg["sname"]):
                items.append({"gap": True})
        items.append(sg)
    unknown = [a for a in memory_areas if a not in ("PROGRAM", "VARIABLES") and not pointers.get(a)]
    return {"items": items, "unknown": unknown}


def dialect_context(d, dia):
    did = dia["id"]
    stack = [{"position": s["position"], "layer": d.layers[s["layer_id"]]} for s in d.stacks[did]]
    machines = [{"m": d.machines[r["machine_id"]], "r": r} for r in d.dialect_machines(did)]

    entries = [d.entries[r["entry_id"]] for r in d.dialect_entries[did]]
    by_category = []
    for c in d.categories.values():
        items = sorted((x for x in entries if x["category_id"] == c["id"]), key=lambda x: x["name"].upper())
        if not items:
            continue
        rows = [{"e": x, "layer": d.layers[x["layer_id"]], "usage": usage_mode(x), "container": bool(x.get("container"))} for x in items]
        # operators: subgroups by class (an entry appears under every class of its forms)
        subgroups = []
        if c["code"] == "OPERATOR" and d.operator_classes:
            by_class = defaultdict(list)
            for r in rows:
                forms = d.entry_forms[r["e"]["id"]]
                classes = []
                for f in forms:
                    k = f.get("operator_class_id")
                    if k not in classes:
                        classes.append(k)
                for k in classes:
                    titles = ([f["title"] for f in forms if f.get("operator_class_id") == k and f["title"]]
                              if len(classes) > 1 else [])
                    by_class[k].append(dict(r, titles=titles))
            order = [k for k in d.operator_classes if k in by_class] + ([None] if None in by_class else [])
            subgroups = [(d.operator_classes.get(k), by_class[k]) for k in order]
        by_category.append((c, rows, subgroups))

    # keywords with the effective tokens on each machine that hosts the dialect: v_machine_token
    # gives one row per token (several per keyword when they depend on the context) and one row
    # with hex_value NULL for a keyword without tokens
    machine_tokens = defaultdict(lambda: defaultdict(list))
    byte_cells = defaultdict(lambda: defaultdict(list))        # machine -> byte -> keywords using it
    for r in d.q("SELECT * FROM v_machine_token WHERE dialect_id = ?", did):
        if r["hex_value"] is not None:
            machine_tokens[r["keyword_id"]][r["machine_id"]].append(
                {"hex": r["hex_value"], "context": r.get("context")})
            byte_cells[r["machine_id"]][int(r["hex_value"], 16)].append(
                {"k": d.keywords[r["keyword_id"]], "context": r.get("context"), "tid": r.get("token_id")})
    for per_machine in machine_tokens.values():
        for toks in per_machine.values():
            toks.sort(key=lambda t: t["hex"])
    unimpl = keyword_unimplemented(d, did)
    keywords = []
    for kid in d.active("v_dialect_keyword", "keyword_id", did):
        k = d.keywords[kid]
        keywords.append({"k": k, "layer": d.layers[k["layer_id"]], "unimpl": kid in unimpl,
                         "tokens": [machine_tokens[kid].get(m["m"]["id"], []) for m in machines],
                         "abbr": keyword_abbreviations(d, kid)})
    keywords.sort(key=lambda x: x["k"]["text"].upper())

    # token codes: one grid per machine that hosts the dialect (bytes in 16 columns, only the rows in use)
    token_grids = []
    try:
        tokinfo = {r["id"]: r for r in d.q("SELECT id, evidence, verified, notes FROM token")}
    except sqlite3.OperationalError:
        tokinfo = {}
    try:
        internal = d.q("SELECT i.*, x.dialect_id FROM v_dialect_internal_token x JOIN internal_token i "
                       "ON i.id = x.internal_token_id WHERE x.dialect_id = ? ORDER BY i.hex_value", did)
    except sqlite3.OperationalError:          # database without internal tokens
        internal = []
    for m in machines:
        mid = m["m"]["id"]
        cells = byte_cells.get(mid) or {}
        own_internal = [i for i in internal if i["machine_id"] in (None, mid)]
        internal_by_byte = defaultdict(list)
        for i in own_internal:
            if len(i["hex_value"]) == 2:
                internal_by_byte[int(i["hex_value"], 16)].append(i)
        if not cells and not own_internal:
            continue
        for items in cells.values():
            items.sort(key=lambda x: (x["k"]["text"].upper(), x["context"] or ""))

        def cell(b):
            items = cells.get(b, [])
            unique = []
            for x in items:
                if x["k"] not in unique:
                    unique.append(x["k"])
            evs, uses_pop = set(), []          # popup (rule A64): one block for each use of the byte, then the internal tokens
            for x in items:
                t = tokinfo.get(x.get("tid")) or {}
                e, f = (t.get("evidence") or "")[:1], 1 if t.get("verified") else 0
                if e:
                    evs.add((e, f))
                kt = keyword_target(x["k"], dia)
                others = [("$%s" % o["hex"]) + (" (%s)" % o["context"] if o["context"] else "")
                          for o in machine_tokens[x["k"]["id"]].get(mid, []) if int(o["hex"], 16) != b]
                u = {"k": x["k"]["text"], "x": x["context"], "e": e or None, "f": f or None, "n": (t.get("notes") or "").replace("`", "") or None,
                     "src": d.fact_marks([("token", x.get("tid"))]), "o": others or None, "url": kt["url"],
                     "panel": 1 if kt["panel"] else None, "ni": 1 if x["k"]["id"] in unimpl else None}
                uses_pop.append({a2: b2 for a2, b2 in u.items() if b2})
            ints = []
            for i in internal_by_byte.get(b, []):
                iv = {"name": i["name"], "role": (i.get("role") or "").lower().replace("_", " "), "payload": i.get("payload"), "n": i.get("notes"),
                      "e": (i.get("evidence") or "")[:1] or None, "f": 1 if i.get("verified") else None,
                      "src": d.fact_marks([("internal_token", i.get("id"))])}
                ints.append({a2: b2 for a2, b2 in iv.items() if b2})
                if iv["e"]:
                    evs.add((iv["e"], 1 if i.get("verified") else 0))
            return {"code": b, "uses": items, "keywords": unique, "internal": internal_by_byte.get(b, []),
                    "unimpl": bool(unique) and all(k["id"] in unimpl for k in unique),
                    "ev": sorted(evs), "tp": {"c": b, "u": uses_pop, "i": ints}}
        used = set(cells) | set(internal_by_byte)
        token_grids.append({"machine": m["m"], "n_bytes": len(used), "internal": own_internal,
                            "rows": [{"high": h, "cells": [cell(h * 16 + i) for i in range(16)]}
                                     for h in sorted({b // 16 for b in used})]})

    base_constants = []
    for kid in sorted(d.active("v_dialect_parameter_kind", "parameter_kind_id", did)):
        k = d.parameter_kinds[kid]
        for mk in d.kind_marks.get(kid, []):
            base_constants.append(dict(mark_text(d, k, mk), kind=k))
    types = [d.data_types[t] for t in d.active("v_dialect_data_type", "data_type_id", did)]
    types = [dict(type_row(d, t), type_class=d.type_classes[t["type_class_id"]]) for t in types]
    errors = error_rows(d, did)
    features = []
    for r in d.q("SELECT * FROM v_dialect_feature_all WHERE dialect_id = ? "
                 "ORDER BY section_position, position", did):
        if not features or features[-1]["section"] != r["section"]:
            features.append({"section": r["section"], "items": []})
        text = d.feature_text(r["feature_kind_id"], r["value"])
        prev = features[-1]["items"][-1] if features[-1]["items"] else None
        if prev and prev["feature_kind_id"] == r["feature_kind_id"] and r["feature_id"] is not None:     # kind MULTI: one row per code, one line here
            prev["value"] += "; " + text
            prev["value_code"] = False
            prev["verified"] = prev["verified"] and r["verified"]
            continue
        features[-1]["items"].append(dict(r, value=text, layer=d.layers.get(r["layer_id"]), value_code=text == r["value"] and feature_value_is_literal(r["value"]),
                                          evidence=d.feature_evidence().get(r["feature_id"])))
    for sec in features:
        sec["total"] = len(sec["items"])
        sec["entered"] = sum(1 for f in sec["items"] if f["feature_id"] is not None)
    features_missing = sum(1 for s in features for f in s["items"] if f["feature_id"] is None)
    features_to_verify = sum(1 for s in features for f in s["items"]
                             if f["feature_id"] is not None and not f["verified"])
    entry_ids = {x["id"] for x in entries}
    constructs = []
    for c in d.active("v_dialect_construct", "construct_id", did):
        try:
            users = d.q("SELECT DISTINCT f.entry_id FROM parameter p JOIN syntax_form f ON f.id = p.form_id WHERE p.construct_type_id = ?", c)
        except sqlite3.OperationalError:
            users = []
        used_by = sorted((d.entries[u["entry_id"]] for u in users if u["entry_id"] in entry_ids), key=lambda e: e["name"].upper())
        constructs.append({"c": d.constructs[c], "syntax": d.construct_syntax(c), "used_by": used_by})
    def layouts(v):
        """The memory layouts of a variable type: [{"name": ..., "fields": [...]}], in order."""
        out = []
        for f in d.q("SELECT * FROM variable_layout_field WHERE variable_kind_id = ? ORDER BY layout, position", v):
            if not out or out[-1]["layout"] != f["layout"]:
                out.append({"layout": f["layout"], "name": f["layout_name"], "fields": []})
            out[-1]["fields"].append(f)
        return out
    variable_kinds = [{"v": d.variable_kinds[v], "type": d.data_types[d.variable_kinds[v]["data_type_id"]],
                       "layouts": layouts(v)}
                      for v in sorted(d.active("v_dialect_variable_kind", "variable_kind_id", did))]
    try:
        memory_areas = {r["area"]: r for r in d.q(
            "SELECT m.* FROM v_dialect_memory_area x JOIN memory_area m ON m.id = x.memory_area_id "
            "WHERE x.dialect_id = ?", did)}
    except sqlite3.OperationalError:          # database without the memory_area table
        memory_areas = {}
    # memory pointers and boundaries (area PROGRAM / VARIABLES / OTHER)
    pointers = {"PROGRAM": [], "VARIABLES": [], "OTHER": []}
    for r in sorted(d.layered("memory_pointer", ("area", "name"), did), key=lambda r: r["id"]):
        pointers[r["area"]].append(dict(r, variable_kind=d.variable_kinds.get(r["variable_kind_id"]),
                                        layer=d.layers.get(r["layer_id"])))
    memory_map = build_memory_map(pointers, memory_areas)
    # loops and subroutines in memory
    control_kinds = {r["id"]: r for r in d.q("SELECT * FROM control_structure_kind")} if d.table_exists("control_structure_kind") else {}
    control_structures = []
    for r in sorted(d.layered("control_structure", ("kind_id",), did),
                    key=lambda r: (control_kinds[r["kind_id"]]["position"], r["id"])):
        control_structures.append({
            "c": r, "kind": control_kinds[r["kind_id"]], "layer": d.layers.get(r["layer_id"]),
            "variable_kind": d.variable_kinds.get(r["variable_kind_id"]),
            "overflow": d.error_label(r["overflow_error"]), "underflow": d.error_label(r["underflow_error"]),
            "fields": d.q("SELECT * FROM control_structure_field WHERE control_structure_id = ? ORDER BY position", r["id"])})
    # punched-card codes (only if the database has them)
    try:
        card_codes = [dict(r, machine=d.machines.get(r["machine_id"])) for r in d.q(
            "SELECT c.* FROM v_dialect_card_code x JOIN card_code c ON c.id = x.card_code_id "
            "WHERE x.dialect_id = ? ORDER BY c.machine_id, c.id", did)]
    except sqlite3.OperationalError:
        card_codes = []
    # card codes as a grid by value read (16 per row), one grid per machine; no value: listed apart
    card_grids = []
    for mid in dict.fromkeys(c["machine_id"] for c in card_codes):
        rows = [c for c in card_codes if c["machine_id"] == mid]
        placed = {}
        for c in rows:
            if c["value"] is not None:
                placed.setdefault(c["value"], []).append(c)
        def card_pop(v, it):          # popup of a cell (A59): one block for each character punched with this value
            return {"v": v, "items": [{k2: v2 for k2, v2 in {
                "ch": x["character"], "name": x.get("name"), "p": x.get("punches"), "cc": x.get("char_code"), "bc": x.get("bcd_code"), "n": x.get("notes"),
                "src": d.fact_marks([("card_code", x["id"])])}.items() if v2 not in (None, "", [])} for x in it]}
        cells = {v: {"value": v, "items": it, "cp": card_pop(v, it),
                     "marks": list(dict.fromkeys((x["evidence"], bool(x.get("verified"))) for x in it if x["evidence"]))}
                 for v, it in placed.items()}
        top = (max(placed) // 16 + 1) if placed else 0
        card_grids.append({"machine": d.machines.get(mid),
                           "rows": [{"base": r * 16, "cells": [cells.get(r * 16 + i) or {"value": r * 16 + i, "items": []}
                                                                for i in range(16)]} for r in range(top)],
                           "unplaced": [c for c in rows if c["value"] is None],
                           "notes": [c for c in rows if c["notes"]]})
    # tokens that exist but do nothing or are rejected (action SYS_NO_EFFECT), with what happens
    no_effect = []
    for r in d.dialect_entries[did]:
        e = d.entries[r["entry_id"]]
        for f in d.entry_forms[e["id"]]:
            for fa in d.form_actions[f["id"]]:
                if d.actions[fa["action_id"]]["code"] == "SYS_NO_EFFECT":
                    no_effect.append({"e": e, "f": f, "syntax": syntax_html(d.form_syntax(f["id"])[0]),
                                      "notes": d.action_note(did, fa), "multi": len(d.entry_forms[e["id"]]) > 1})
    no_effect.sort(key=lambda x: (x["e"]["name"].upper(), x["f"]["position"]))
    program_layout = d.q("SELECT p.* FROM v_dialect_program_layout x JOIN program_layout_field p ON p.id = x.field_id "
                         "WHERE x.dialect_id = ? ORDER BY p.position", did)
    try:          # as v_dialect_key_code, but a key of each keyboard of a machine is its own (the view does not tell the keyboards apart)
        key_codes = d.q("SELECT k.*, kw.text AS keyword_text FROM (SELECT c.id AS key_code_id, c.operation, ROW_NUMBER() OVER ("
                        "PARTITION BY c.key, c.key_instance, c.modifier, c.plane_state, c.machine_id, c.keyboard_id ORDER BY dl.position DESC) AS rn "
                        "FROM dialect_layer dl JOIN key_code c ON c.layer_id = dl.layer_id WHERE dl.dialect_id = ?) x "
                        "JOIN key_code k ON k.id = x.key_code_id LEFT JOIN keyword kw ON kw.id = k.keyword_id "
                        "WHERE x.rn = 1 AND x.operation <> 'REMOVE' ORDER BY k.id", did)
    except sqlite3.OperationalError:          # database before the keyboards
        key_codes = d.q("SELECT k.*, kw.text AS keyword_text FROM v_dialect_key_code x JOIN key_code k ON k.id = x.key_code_id "
                        "LEFT JOIN keyword kw ON kw.id = k.keyword_id WHERE x.dialect_id = ? ORDER BY k.id", did)
    # the ways a program reads a key (key_code_read -> key_read_method.text); read_with stays as a fallback until the data are migrated
    try:
        ways = defaultdict(list)
        for r in d.q("SELECT c.key_code_id, m.text FROM key_code_read c JOIN key_read_method m ON m.id = c.method_id ORDER BY c.id"):
            if r["text"] and r["text"] not in ways[r["key_code_id"]]:
                ways[r["key_code_id"]].append(r["text"])
        key_codes = [dict(k, read_with=", ".join(ways[k["id"]])) if ways.get(k["id"]) else k for k in key_codes]
    except sqlite3.OperationalError:          # database before key_code_read
        pass
    musical_notes = note_groups(d, did)
    parameter_kinds = [{"p": d.parameter_kinds[p],
                        "type_class": d.type_classes.get(d.parameter_kinds[p]["type_class_id"]),
                        "variable_kind": d.variable_kinds.get(d.parameter_kinds[p]["variable_kind_id"])}
                       for p in sorted(d.active("v_dialect_parameter_kind", "parameter_kind_id", did))]
    # limits of the parameters that take each parameter type (line numbers): the widest range recorded
    kind_limits = {}
    for r in d.q("SELECT parameter_id, minimum, maximum FROM parameter_limit WHERE machine_id IS NULL"):
        for kid in d.parameter_node_kinds.get(r["parameter_id"], []):
            lo, hi = kind_limits.get(kid, (None, None))
            mn, mx = r["minimum"], r["maximum"]
            kind_limits[kid] = (mn if lo is None or (mn is not None and mn < lo) else lo,
                                mx if hi is None or (mx is not None and mx > hi) else hi)
    kind_limits = {k: range_text(*v) for k, v in kind_limits.items() if v != (None, None)}
    parameter_groups_ = parameter_groups(d, parameter_kinds, kind_limits)
    variable_groups_ = variable_groups(d, variable_kinds)
    variable_notes = variable_use_notes(d, [d.data_types[t] for t in d.active("v_dialect_data_type", "data_type_id", did)])

    # operator precedence (rule A35): one row for each precedence, class and associativity, highest first
    operators = operator_rows(d, entries)

    # character sets of the machines that host the dialect, with the effective glyphs
    cs_attr, cs_legend = d.charset_colors()
    cs_cut = d.charset_cuts()
    cs_std = d.charset_standards()
    cs_size = {}          # pixels of a cell when it is not width x height (row_bits: only the dot bits are pixels)
    for sid, lg in cs_legend.items():
        if lg["mode"] == "row_bits":
            c0 = d.q("SELECT * FROM charset WHERE id = ?", sid)[0]
            hi, _, lo = c0["dot_bits"].partition("-")
            cs_size[sid] = (int(hi) - int(lo or hi) + 1, c0["height"])
    charsets = []
    try:
        # the character codes of the dialect and those of the firmware of its machines (Apple-1, ASR-33, Altair: the
        # printable codes belong to the firmware), each with the glyph of the sets of the machine
        rows = d.q("SELECT mc.machine_id, ? AS dialect_id, s.id AS charset_id, s.code AS charset_code, s.language, "
                   "c.id AS cc_id, sc.id AS sc_row_id, (SELECT gl.id FROM glyph gl WHERE gl.charset_id = g.source_charset_id AND gl.code = g.code) AS glyph_row_id, "
                   "c.code, c.mode, c.evidence AS row_evidence, c.kind, c.is_token, c.screen_code, c.action, c.name AS code_name, c.full_name AS code_full_name, c.verified, c.notes AS code_notes, sc.glyph_code, sc.inverse, "
                   "g.bitmap, g.unicode, g.unicode_name, g.name, g.inverse_of, g.color_id, g.source_charset_id, g.no_unicode, g.unicode_pua, g.pua_name, "
                   "CASE WHEN c.kind = 'TOKEN' OR c.is_token = 1 THEN (SELECT t.text FROM v_machine_token t WHERE t.machine_id = mc.machine_id "
                   "AND t.dialect_id = ? AND t.hex_value = printf('%02X', c.code)) END AS token_text "
                   "FROM v_machine_character_code mc JOIN character_code c ON c.id = mc.character_code_id "
                   "JOIN machine_dialect md ON md.machine_id = mc.machine_id AND md.dialect_id = ? "
                   "JOIN v_machine_charset ms ON ms.machine_id = mc.machine_id JOIN charset s ON s.id = ms.charset_id "
                   "LEFT JOIN v_machine_screen_code vs ON vs.machine_id = mc.machine_id AND vs.code = c.screen_code "
                   "LEFT JOIN screen_code sc ON sc.id = vs.screen_code_id "
                   "LEFT JOIN v_effective_glyph g ON g.charset_id = s.id AND g.code = sc.glyph_code "
                   "WHERE mc.source = 'FIRMWARE' OR mc.dialect_id = ? ORDER BY s.id, c.code", did, did, did, did)
    except sqlite3.OperationalError:          # database without the glyph tables or the view
        try:
            rows = d.q("SELECT * FROM v_character WHERE dialect_id = ? ORDER BY charset_id, code", did)
        except sqlite3.OperationalError:
            rows = []
    # evidence of each character code of the dialect (by code and mode)
    code_evidence = {}
    try:
        for r in d.q("SELECT c.code, c.mode, c.evidence FROM v_dialect_character_code x "
                     "JOIN character_code c ON c.id = x.character_code_id WHERE x.dialect_id = ?", did):
            code_evidence[(r["code"], r["mode"])] = r["evidence"]
    except sqlite3.OperationalError:          # database without the evidence column
        pass
    # keyboard in hardware terms (columns hw_code, hw_x, hw_y, is_modifier of key_code): for each plane of the
    # keyboard (unmodified, SHIFT, CTRL, SHIFT + CTRL...: the modifier of the rows) a grid by hardware code
    # (PEEK(197) on the C64) or by matrix position X/Y (Apple-1 encoder); the cell has the key and its software code
    for k in key_codes:          # standard name of the software code (a key of every machine: the first that has one)
        mids = [k["machine_id"]] if k["machine_id"] is not None else [m["m"]["id"] for m in machines]
        k["ascii"] = next((a for a in (d.ascii_name(i, k["code"]) for i in mids) if a), None)
    def key_cell_of(rows_k, variant):
        return {"labels": list(dict.fromkeys(k["key"] for k in rows_k)),
                "modifier": any(k.get("is_modifier") for k in rows_k),
                "variants": [variant(k) for k in rows_k]}
    key_grids = []
    try:
        no_key_rows = {r["keyboard_id"]: r for r in d.q("SELECT * FROM keyboard_no_key")}
    except sqlite3.OperationalError:          # database before the table
        no_key_rows = {}
    if key_codes and "layout_x" in key_codes[0]:
        # the keyboard is drawn from the scheme (layout_x, layout_y, layout_width: units of one key); the matrix
        # (hw_x, hw_y, hw_code) is data of the hardware and goes in the popup of the key (rule A42)
        try:          # the states that change the plane are a closed list per machine (user decision 2026-12-27): the site shows the text of the code
            plane_texts = {(r["machine_id"], r["code"]): r["text"] for r in d.q("SELECT machine_id, code, text FROM key_plane_state")}
        except sqlite3.OperationalError:          # database before the list
            plane_texts = {}
        for k in key_codes:
            if k.get("plane_state"):
                k["plane_state"] = plane_texts.get((k["machine_id"], k["plane_state"]), k["plane_state"])
        def plane_of(k):          # a plane = the mode of the keyboard (plane_state) plus the modifier held
            return (k.get("plane_state") or None, k.get("modifier") or None)
        def plane_name(p):
            return ", ".join(x for x in p if x) or "Unmodified"
        def plane_order(p):       # modes first, then the modifiers (fewer first)
            state, mod = p
            parts = [x for x in re.split(r"\s*\+\s*", mod) if x] if mod else []
            known = {"SHIFT": 0, "CTRL": 1, "CNTL": 1, "CONTROL": 1, "ALT": 2}
            return (0 if state else 1, state or "", len(parts), known.get(parts[0].upper(), 9) if parts else 0, mod or "")
        def key_label(k):         # the legend of the keycap; the instance tells apart keys with the same legend
            return k["key"] + (" (%s)" % k["key_instance"].lower() if k.get("key_instance") else "")
        empty = {"labels": [], "modifier": False, "variants": []}
        key_by_id = {k["id"]: k for k in key_codes}
        place_of = {}          # place on the scheme of a key, by machine, legend and instance: a variant keyboard takes it from the base
        for k in key_codes:
            if k.get("layout_x") is not None:
                place_of.setdefault((k["machine_id"], k["key"], k.get("key_instance")), (k["layout_x"], k["layout_y"], k.get("layout_width")))
        units = []          # (machine, keyboard or None): a machine with no row in the table keyboard has one unit
        for m in machines:
            kbs = d.keyboards.get(m["m"]["id"]) or [None]
            units.extend((m, kb) for kb in kbs)
        for m, kb in units:
            # what the code shows on the screen: the glyph of the first character set of the machine
            shown, first_set = {}, None
            for r in rows:
                if r["machine_id"] == m["m"]["id"]:
                    first_set = first_set or r["charset_id"]
                    if r["charset_id"] == first_set:
                        shown.setdefault(r["code"], r)
            cset = d.q("SELECT * FROM charset WHERE id = ?", first_set)[0] if first_set else None
            def variant(k):
                return {"modifier": k.get("modifier"), "code": k["code"], "read_with": k.get("read_with"),
                        "keyword": k.get("keyword_text"), "notes": k.get("notes"),
                        "char": shown.get(k["code"]), "ascii": k.get("ascii")}
            diff_ids = set()
            if kb is None:
                drawn = [k for k in key_codes if k["machine_id"] in (None, m["m"]["id"]) and k.get("layout_x") is not None]
            else:          # the effective keys of the keyboard: its own rows over those of the base keyboard
                drawn = []
                for kid, src in d.eff_keys.get(kb["id"], {}).items():
                    k = key_by_id.get(kid)
                    if k is None:
                        continue
                    if k.get("layout_x") is None and kb.get("base_keyboard_id"):          # a variant takes the place of a key from its base
                        pl = place_of.get((k["machine_id"], k["key"], k.get("key_instance")))
                        if pl is None:
                            continue
                        k = dict(k, layout_x=pl[0], layout_y=pl[1], layout_width=pl[2])
                    if k.get("layout_x") is None:          # a keyboard with no scheme: its keys are in the table below
                        continue
                    drawn.append(k)
                    if kb.get("base_keyboard_id") and src == kb["id"]:
                        diff_ids.add(kid)
            if not drawn:
                continue
            by_key = defaultdict(list)                     # a physical key: legend + instance + place on the scheme
            for k in drawn:
                by_key[(k["key"], k.get("key_instance"), k["layout_x"], k["layout_y"], k.get("layout_width") or 1)].append(k)
            planes = sorted({plane_of(k) for k in drawn}, key=plane_order)
            if any(p[0] for p in planes):                  # modes replace the unmodified plane
                planes = [p for p in planes if p != (None, None)]
            # main plane: the one with most rows flagged is_keycap (the legend printed on the keycap); otherwise the first
            counts = [sum(1 for k in drawn if plane_of(k) == p and k.get("is_keycap")) for p in planes]
            main = counts.index(max(counts)) if max(counts) else 0
            def plane_rows(rows_k, plane):                     # the rows of a key in a plane
                own = [k for k in rows_k if plane_of(k) == plane]
                if not own:                                 # keys the same in every mode, and modifier keys, are in every plane
                    plain = [k for k in rows_k if plane_of(k) == (None, None)]
                    if plane != (None, None) and plain and (plane[0] or any(k.get("is_modifier") for k in plain)):
                        own = plain
                return own
            def hw_code_text(k):          # the format of the documentation of the keyboard (hw_code_format: HEX, DEC; NULL = hexadecimal)
                return "%d" % k["hw_code"] if kb and kb.get("hw_code_format") == "DEC" else "$%02X" % k["hw_code"]
            DECODED = {"HARDWARE": "the hardware", "ROM": "the ROM (software)", "SOFTWARE": "software"}
            def hw_lines(rows_k):     # what the keyboard controller or the matrix gives for a key, the same in every plane (rule A63)
                out, seen = [], set()
                for k in rows_k:
                    ev, vf = (k.get("evidence") or "")[:1] or None, 1 if k.get("verified") else None
                    src = d.fact_marks([("key_code", k.get("id"))])
                    items = []
                    if k.get("hw_code") is not None:
                        label = "Scan code" if kb and kb.get("hw_encoding") == "PS2_SET2" else "Hardware code"
                        items.append((label, "%s (%s)" % (hw_code_text(k), "PS/2 set 2" if label == "Scan code" else ("hexadecimal $%02X" if kb and kb.get("hw_code_format") == "DEC" else "decimal %d") % k["hw_code"])))
                    if k.get("hw_x") is not None:
                        items.append(("Matrix", "X %d, Y %d (%s)" % (k["hw_x"], k["hw_y"], (kb or {}).get("hw_xy_notes") or "X column, Y row")))
                    for t, v in items:
                        if (t, v) in seen:
                            continue
                        seen.add((t, v))
                        out.append({a: b for a, b in {"t": t, "v": v, "e": ev, "f": vf, "src": src}.items() if b})
                    if items and k.get("decoded_by") and ("Decoded by", k["decoded_by"]) not in seen:
                        seen.add(("Decoded by", k["decoded_by"]))
                        out.append({"t": "Decoded by", "v": DECODED.get(k["decoded_by"], k["decoded_by"].lower())})
                return out
            def hw_cell(rows_k):      # the cell of the hardware view: the code large, the position in the matrix small
                for k in rows_k:
                    if k.get("hw_code") is not None:
                        return {"main": hw_code_text(k), "small": ("%d,%d" % (k["hw_x"], k["hw_y"])) if k.get("hw_x") is not None else "",
                                "ev": [((k.get("evidence") or "")[:1], 1 if k.get("verified") else 0)]}
                    if k.get("hw_x") is not None:
                        return {"main": "%d,%d" % (k["hw_x"], k["hw_y"]), "small": "X,Y", "ev": [((k.get("evidence") or "")[:1], 1 if k.get("verified") else 0)]}
                return {"main": "no code", "small": "", "none": 1, "ev": []}
            hw_here = any(k.get("hw_code") is not None or k.get("hw_x") is not None for k in drawn)
            pops = {}
            for ident, rows_k in by_key.items():
                pl = []
                for p in planes:
                    own = plane_rows(rows_k, p)
                    if own:
                        vs = []
                        for x in own:
                            ch = shown.get(x["code"]) or {}
                            v = {"c": x["code"], "h": "%02X" % x["code"] if x["code"] is not None else None,
                                 "a": (x.get("ascii") or {}).get("abbreviation"), "kw": x.get("keyword_text"),
                                 "rw": x.get("read_with"), "n": x.get("notes"), "src": d.fact_marks([("key_code", x.get("id"))]), "g": ch.get("bitmap"),
                                 "gc": ch.get("color_rgb"), "gi": 1 if ch.get("inverse") else None,
                                 "e": (x.get("evidence") or "")[:1] or None, "f": 1 if x.get("verified") else None}
                            vs.append({a2: b2 for a2, b2 in v.items() if b2 is not None})
                        pl.append({"p": plane_name(p), "v": vs})
                hwl = hw_lines(rows_k)
                if hw_here and not hwl and any(x.get("is_modifier") or x.get("decoded_by") for x in rows_k):
                    hwl = [{"t": "Hardware code", "v": "no code"}]
                pops[ident] = {"k": key_label(rows_k[0]), "pl": pl}
                if hwl:
                    pops[ident]["hw"] = hwl
                if any(x["id"] in diff_ids for x in rows_k):
                    pops[ident]["d"] = 1
            xs_max = max(ident[2] + ident[4] for ident in by_key)
            ys_max = max(ident[3] for ident in by_key) + 1
            grid_planes = []
            for pi, p in enumerate(planes):
                cells, n = [], 0
                for ident, rows_k in by_key.items():
                    own = plane_rows(rows_k, p)
                    c = dict(key_cell_of(own, variant) if own else empty)
                    c.update(x=ident[2], y=ident[3], w=ident[4], label=key_label(rows_k[0]), diff=bool(own and any(x["id"] in diff_ids for x in own)),
                             corner="" if pi == main or not own else key_label(rows_k[0]), kp=pops[ident],
                             ev=sorted({((x.get("evidence") or "")[:1], 1 if x.get("verified") else 0) for x in own if x.get("evidence")}))
                    if own:
                        n += 1
                    cells.append(c)
                grid_planes.append({"name": plane_name(p), "n": n, "cells": cells})
            ndiff = len({(ident) for ident, rows_k in by_key.items() if any(x["id"] in diff_ids for x in rows_k)})
            keycap_at = main if max(counts) > 0 else None
            default_at = main
            if hw_here:          # the first view is the hardware one (rule A63): what the controller or the matrix gives
                hcells, hn = [], 0
                for ident, rows_k in by_key.items():
                    hc = hw_cell(rows_k)
                    hn += 0 if hc.get("none") else 1
                    hcells.append(dict(empty, x=ident[2], y=ident[3], w=ident[4], label=key_label(rows_k[0]), diff=bool(any(x["id"] in diff_ids for x in rows_k)),
                                       corner="", kp=pops[ident], hw=hc, labels=[key_label(rows_k[0])], ev=sorted(set(hc["ev"])),
                                       modifier=any(x.get("is_modifier") for x in rows_k)))
                grid_planes.insert(0, {"name": "Hardware code", "n": hn, "cells": hcells, "hw": 1})
                keycap_at = None if keycap_at is None else keycap_at + 1
                default_at = 0
            nokey = None
            nk = no_key_rows.get(kb["id"]) if kb else None          # what the hardware gives when no key is pressed (table keyboard_no_key: VALUE, SILENT)
            if nk:
                nokey = {"kind": nk["kind"], "value": nk.get("value"), "notes": nk.get("notes"),
                         "ev": nk.get("evidence"), "vf": nk.get("verified"), "src": d.fact_marks([("keyboard_no_key", nk["id"])])}
            key_grids.append({"kb": kb, "ndiff": ndiff, "machine": m["m"], "planes": grid_planes, "main": default_at, "keycap": keycap_at, "has_keycap": max(counts) > 0,
                              "cs": cset, "w": xs_max, "h": ys_max, "nokey": nokey})

    key_groups = []          # the grids of one machine together (a selector when it has several keyboards)
    for g in key_grids:
        if not key_groups or key_groups[-1]["machine"]["id"] != g["machine"]["id"]:
            key_groups.append({"machine": g["machine"], "grids": []})
        key_groups[-1]["grids"].append(g)
    # the keys without a place on a scheme stay in the table
    variant_kbs = {x["id"] for lst in d.keyboards.values() for x in lst if x["base_keyboard_id"]}
    key_list = [k for k in key_codes if k.get("layout_x") is None and k.get("keyboard_id") not in variant_kbs]

    # the table groups the rows by key (the first row of a key prints it, the next ones are dashed under it)
    kb_names = {x["id"]: x["name"] for lst in d.keyboards.values() for x in lst}
    order = {}
    for k in key_list:
        k["keyboard_name"] = kb_names.get(k.get("keyboard_id"))
        order.setdefault((k["machine_id"], k.get("keyboard_id"), k["key"]), len(order))
    key_list = sorted(key_list, key=lambda k: order[(k["machine_id"], k.get("keyboard_id"), k["key"])])
    seen_keys = set()
    for k in key_list:
        ident = (k["machine_id"], k.get("keyboard_id"), k["key"])
        k["hw_text"] = ("$%02X" % k["hw_code"]) if k.get("hw_code") is not None else (("X %d, Y %d" % (k["hw_x"], k["hw_y"])) if k.get("hw_x") is not None else "")
        k["grp_first"] = ident not in seen_keys
        seen_keys.add(ident)

    # how to type each code: the keys of the keyboard codes that give it (or, for a token, enter its keyword)
    def key_label(k):
        mod = (k.get("modifier") or "").strip()
        if not mod:
            return k["key"]
        return f"{mod} + {k['key']}" if mod.upper().replace("+", " ").split()[0] in ("SHIFT", "CTRL", "CNTL", "CONTROL", "ALT") \
            else f"{k['key']} ({mod})"
    typed_by_code, typed_by_keyword, via_token = defaultdict(list), defaultdict(list), defaultdict(list)
    for k in key_codes:
        label = key_label(k)
        if k["code"] is not None:
            typed_by_code[(k["machine_id"], k["code"])].append(label)
        if k.get("keyword_text"):
            typed_by_keyword[(k["machine_id"], k["keyword_text"])].append(label)
            if k["code"] is not None and len(k["keyword_text"]) == 1:      # a symbol typed as a token (A46)
                via_token[(k["machine_id"], k["keyword_text"])].append([label, "$%02X" % k["code"]])
    attr_maps = code_attribute_maps(d)
    char_attrs = {}
    for cc in d.layered("character_code", ("code", "mode_id"), did):
        if attr_maps["C"].get(cc["id"]):
            char_attrs[cc["code"]] = attr_maps["C"][cc["id"]]
    by_set = defaultdict(list)
    set_machines = defaultdict(list)       # machines of the dialect that show each set (its own, or through a module)
    try:
        for r in d.q("SELECT machine_id, charset_id FROM v_machine_charset WHERE machine_id IN (%s) ORDER BY machine_id" % ",".join(
                str(m["m"]["id"]) for m in machines) if machines else "SELECT 0 AS machine_id, 0 AS charset_id WHERE 0"):
            set_machines[r["charset_id"]].append(r["machine_id"])
    except sqlite3.OperationalError:          # database before the sets of the modules
        for r in d.q("SELECT id, machine_id FROM charset WHERE machine_id IS NOT NULL"):
            set_machines[r["id"]].append(r["machine_id"])
    sc_primary, sc_codes = {}, defaultdict(set)          # A62: the primary character code of a screen code, and the codes that print it
    try:
        for x in d.q("SELECT machine_id, code, primary_character_code FROM screen_code WHERE primary_character_code IS NOT NULL"):
            sc_primary[(x["machine_id"], x["code"])] = x["primary_character_code"]
    except sqlite3.OperationalError:
        pass
    for r in rows:
        if r.get("screen_code") is not None and r["kind"] in ("PRINTABLE", "UNUSED", "CONTROL"):
            sc_codes[(r["machine_id"], r["screen_code"])].add(r["code"])
    key_mods = defaultdict(dict)          # machine -> character code -> fewest modifiers of a key that gives it
    for k in key_codes:
        if k["code"] is not None:
            n = modifier_count(k.get("modifier"))
            key_mods[k["machine_id"]][k["code"]] = min(n, key_mods[k["machine_id"]].get(k["code"], 99))
    eff_primary = {}          # (machine, screen code) -> primary: the one chosen by the owner, else the one the rule gives
    for pk, cs in sc_codes.items():
        mods = {**key_mods.get(None, {}), **key_mods.get(pk[0], {})}
        eff_primary[pk] = sc_primary.get(pk) if sc_primary.get(pk) is not None else pick_primary(cs, mods)
    seen_rows = set()
    for r in rows:
        if (r["charset_id"], r["code"], r.get("mode")) in seen_rows:     # a set shared by several machines: one cell
            continue
        seen_rows.add((r["charset_id"], r["code"], r.get("mode")))
        if r.get("is_token"):          # a keyword token is PRINTABLE + is_token = 1 (kind TOKEN is the old value)
            r["kind"] = "TOKEN"
        r["attrs"] = char_attrs.get(r["code"], [])
        pk = (r["machine_id"], r.get("screen_code"))
        r["role"], r["prim"] = "", eff_primary.get(pk)          # tag only when several codes print the screen code
        if r["prim"] is not None and len(sc_codes.get(pk, ())) > 1 and r["code"] in sc_codes[pk]:
            r["role"] = "primary" if r["code"] == r["prim"] else "secondary"
        r["evidence"] = code_evidence.get((r["code"], r.get("mode"))) or r.get("row_evidence")
        found = typed_by_code[(None, r["code"])] + typed_by_code[(r["machine_id"], r["code"])]
        if r.get("token_text"):
            found += typed_by_keyword[(None, r["token_text"])] + typed_by_keyword[(r["machine_id"], r["token_text"])]
        r["typed"] = list(dict.fromkeys(found))
        r["via_token"] = []          # A46: not typed as this code, but its symbol is typed as a token (ZX80: SHIFT + I gives $DA, "(")
        if not r["typed"] and r["kind"] == "PRINTABLE" and r.get("unicode") and len(r["unicode"]) == 1:
            r["via_token"] = via_token[(None, r["unicode"])] + via_token[(r["machine_id"], r["unicode"])]
        r["ascii"] = d.ascii_name(r["machine_id"], r["code"])
        r["src"] = d.fact_marks([("character_code", r.get("cc_id")), ("screen_code", r.get("sc_row_id")), ("glyph", r.get("glyph_row_id"))])
        r["fb_name"], r["fb_how"] = control_fallback(d, did, [r["machine_id"]], r["code"]) if r["kind"] == "CONTROL" and not (r.get("code_name") or r.get("name")) else (None, None)
        r["color_rgb"] = d.color_rgb(r.get("color_id")) if cs_legend.get(r["charset_id"], {}).get("mode") == "glyph" else None
        r["color_name"] = d.color_name(r.get("color_id")) if r["color_rgb"] else None
        d.mark_no_unicode(r, r["charset_id"], r.get("glyph_code"))
        by_set[r["charset_id"]].append(r)
    # character sets of the machines that have no character codes in this dialect: the table is drawn from the
    # effective glyphs (the glyph number is the code), inherited glyphs included
    try:
        for cs0 in d.q("SELECT * FROM charset WHERE id IN (%s) ORDER BY id" % ",".join(
                str(i) for i in set_machines) if set_machines else "SELECT * FROM charset WHERE 0"):
            if cs0["id"] in by_set:
                continue
            eff = {g["code"]: g for g in d.q("SELECT * FROM v_effective_glyph WHERE charset_id = ?", cs0["id"])}
            if not eff:
                continue
            glyph_mode = cs_legend.get(cs0["id"], {}).get("mode") == "glyph"
            cells = []
            for code in range(0, (max(eff) // 16 + 1) * 16):
                g = eff.get(code)
                cells.append(dict(d.mark_no_unicode(dict(g), cs0["id"], code) if g else {}, code=code, machine_id=set_machines[cs0["id"]][0], charset_id=cs0["id"],
                                  kind="PRINTABLE" if g else "UNUSED", code_name=None, code_notes=None, mode=None,
                                  evidence=None, typed=[], ascii=None, token_text=None, inverse=None, screen_code=None,
                                  bitmap=g["bitmap"] if g else None, name=g["name"] if g else None,
                                  color_rgb=d.color_rgb(g.get("color_id")) if g and glyph_mode else None))
            by_set[cs0["id"]] = cells
    except sqlite3.OperationalError:          # database without the glyph tables
        pass
    def set_order(item):          # the default set of a machine first, then by id
        r = d.q("SELECT is_default FROM charset WHERE id = ?", item[0])
        return (not (r and r[0]["is_default"]), item[0])
    for sid, glyphs in sorted(by_set.items(), key=set_order):
        cs = d.q("SELECT * FROM charset WHERE id = ?", sid)[0]
        try:                      # a set tied to dialects is shown only on their pages (no row = every dialect of the machine)
            tied = [r["dialect_id"] for r in d.q("SELECT dialect_id FROM charset_dialect WHERE charset_id = ?", sid)]
        except sqlite3.OperationalError:
            tied = []
        if tied and did not in tied:
            continue
        base = d.q("SELECT * FROM charset WHERE id = ?", cs["base_charset_id"])[0] if cs["base_charset_id"] else None
        for r in glyphs:          # glyph of the set itself (not inherited) when the set has a base
            r["own"] = bool(base) and r.get("source_charset_id") == cs["id"]
        mids_of_set = set_machines.get(sid) or [cs["machine_id"]]
        charsets.append({"s": cs, "machine": d.machines[mids_of_set[0]], "machine_ids": mids_of_set, "glyphs": glyphs, "base": base,
                         "n_own": d.q("SELECT COUNT(*) AS n FROM glyph WHERE charset_id = ?", sid)[0]["n"] if base else None,
                         "size": cs_size.get(sid) or (cs["width"], cs["height"]),
                         "rows": [glyphs[i:i + 16] for i in range(0, len(glyphs), 16)]})
    # revisions of one character set (same root base): the codes whose glyph differs, side by side
    parent = {c["s"]["id"]: c["s"]["base_charset_id"] for c in charsets}
    allsets = {r["id"]: r for r in d.q("SELECT * FROM charset")}
    def root(i):
        while allsets[i]["base_charset_id"]:
            i = allsets[i]["base_charset_id"]
        return i
    compare = []          # the side-by-side table of the differences was removed (user decision 2026-12-24)

    # alternative character sets of one machine (rule A43): the sets are chosen with a drop-down, and the popup of a
    # glyph lists the glyph in the other sets when it differs
    char_groups, set_alts = [], {}
    for c in charsets:
        grp = next((x for x in char_groups if x["machine"]["id"] == c["machine"]["id"]), None)
        if grp is None:
            grp = {"machine": c["machine"], "sets": []}
            char_groups.append(grp)
        grp["sets"].append(c)
    for grp in char_groups:
        if len(grp["sets"]) < 2:
            continue
        # only sets that are drawn the same way (same cell size and colour coding) can be shown side by side
        kinds = defaultdict(list)
        for c in grp["sets"]:
            kinds[(tuple(c["size"]), str(cs_attr.get(c["s"]["id"], "")))].append(c)
        alts = {}
        for members in kinds.values():
            if len(members) < 2:
                continue
            per = [{r["code"]: r for r in c["glyphs"]} for c in members]
            # the first set of the machine drawn this way is the base of the others (user rule 2026-12-24): a glyph is "own"
            # when it differs from the base's glyph of the same code; the base itself has no such mark
            def gkey(v):
                return (v["bitmap"], v.get("color_rgb"), bool(v.get("inverse"))) if v and v.get("bitmap") else None
            for c in members:
                c["base"], c["n_own"] = None, None
                for r in c["glyphs"]:
                    r["own"] = False
            for c, bmap in zip(members[1:], per[1:]):
                for r in c["glyphs"]:
                    r["own"] = gkey(r) != gkey(per[0].get(r["code"]))
                c["base"] = members[0]["s"]
                c["n_own"] = sum(1 for r in c["glyphs"] if r["own"])
                c["disp_base"] = True
            same = {}
            for code in sorted(set().union(*[set(b) for b in per])):
                vals = [(c["s"], b.get(code)) for c, b in zip(members, per)]
                if len({(v["bitmap"] if v else None) for _s, v in vals}) < 2:
                    continue
                same[code] = [{"s": sx["id"], "n": sx["name"], "b": v["bitmap"], "c": v.get("color_rgb"), "i": 1 if v.get("inverse") else None}
                              for sx, v in vals if v and v.get("bitmap")]
            for c in members:
                alts[c["s"]["id"]] = same
        set_alts[grp["machine"]["id"]] = alts

    shown_sets = {c["s"]["id"] for c in charsets}
    for c in charsets:            # a base set that is not on the page cannot be compared with: no "only the differences"
        if c.get("base") and not c.get("disp_base") and c["base"]["id"] not in shown_sets:
            c["base"], c["n_own"] = None, None
            for r in c["glyphs"]:
                r["own"] = False
    control_codes = control_code_rows(d, did, machines, typed_by_code)

    # procedures of the dialect (its own and those of the machines that host it)
    procedures = []
    try:
        proc_rows = d.q("SELECT * FROM v_dialect_procedure WHERE dialect_id = ?", did)
    except sqlite3.OperationalError:          # database without procedures
        proc_rows = []
    for r in proc_rows:
        p = d.procedures[r["procedure_id"]]
        procedures.append({"p": p, "steps": d.steps[p["id"]], "machine": d.machines.get(r["machine_id"]),
                           "step_rows": procedure_steps(d, p, dia, d.machines.get(r["machine_id"])),
                           "own_ref": bool(re.search(r"\[\d+\]", p["description"] or "")),
                           "source": d.sources.get(p["source_id"]),
                           "actions": [(d.actions[x["action_id"]], x) for x in d.procedure_actions[p["id"]]],
                           "tables": procedure_tables(d, p, dia, d.machines.get(r["machine_id"]))})
    procedures.sort(key=lambda x: (x["p"]["name"].upper(), x["p"]["id"]))
    editing = editing_data(d, dia)
    # screen codes: for each machine that hosts the dialect, the glyph shown by each code of video memory
    # (one grid per character set of the machine; without glyphs, only the glyph number)
    screen_grids = []
    printed_by = defaultdict(set)          # (machine id, screen code) -> character codes that print it
    for r in rows:
        if r.get("screen_code") is not None and r["kind"] in ("PRINTABLE", "UNUSED", "CONTROL"):
            printed_by[(r["machine_id"], r["screen_code"])].add(r["code"])
    kind_id = next((k["id"] for k in d.table_kinds_ordered if k["code"] == "SCREEN_CODES"), None)
    try:          # the reliability of the glyph image (not in v_effective_glyph); glyph.verified from the rebuild of 2026-12-29
        try:
            glyph_ev = {(x["charset_id"], x["code"]): (x["evidence"], x["verified"]) for x in d.q("SELECT charset_id, code, evidence, verified FROM glyph")}
        except sqlite3.OperationalError:
            glyph_ev = {(x["charset_id"], x["code"]): (x["evidence"], 0) for x in d.q("SELECT charset_id, code, evidence FROM glyph")}
    except sqlite3.OperationalError:
        glyph_ev = {}
    for m in machines:
        mid = m["m"]["id"]
        try:
            try:
                codes = {r["code"]: r for r in d.q("SELECT sc.* FROM v_machine_screen_code v JOIN screen_code sc ON sc.id = v.screen_code_id "
                                                   "WHERE v.machine_id = ?", mid)}
            except sqlite3.OperationalError:          # database before the sets of the modules
                codes = {r["code"]: r for r in d.q("SELECT * FROM screen_code WHERE machine_id = ?", mid)}
        except sqlite3.OperationalError:          # database without the table
            codes = {}
        if not codes:
            continue
        sets = [c for c in charsets if mid in c["machine_ids"]] or [None]
        special = special_screen_rows(d, mid, attr_maps, printed_by, {k: v for k, v in eff_primary.items() if v is not None and k[0] == mid})
        for si, cs in enumerate(sets):
            glyphs = {}
            if cs:
                glyphs = {g["code"]: d.mark_no_unicode(dict(g, color_rgb=d.color_rgb(g.get("color_id"))
                                          if cs_legend.get(cs["s"]["id"], {}).get("mode") == "glyph" else None,
                                          color_name=d.color_name(g.get("color_id"))), cs["s"]["id"], g["code"])
                          for g in d.q("SELECT * FROM v_effective_glyph WHERE charset_id = ?", cs["s"]["id"])}
            def is_inv(x):
                return bool(x["inverse"] or any(a["inverse"] for a in attr_maps["S"].get(x["id"], [])))
            same = defaultdict(list)          # A61: the screen codes that draw the same glyph (same number, same inversion)
            for code0, x in codes.items():
                if x["glyph_code"] is not None and not x["hw_interpreted"]:
                    same[(x["glyph_code"], is_inv(x))].append(code0)
            rows = []
            for high in sorted({c // 16 for c in codes}):
                cells = []
                for code in range(high * 16, high * 16 + 16):
                    sc = codes.get(code)
                    attrs = attr_maps["S"].get(sc["id"], []) if sc else []
                    pb = sorted(printed_by.get((mid, code), ()))
                    prim = eff_primary.get((mid, code)) if sc else None          # A62
                    gl = glyphs.get(sc["glyph_code"]) if sc else None
                    tags = [(CELL_ATTR_TAGS[a["kcode"]], a["label"]) for a in attrs if a["kcode"] in CELL_ATTR_TAGS and a["on"] and not a["following"]]
                    fx = " ".join("fx-" + a["kcode"].lower() for a in attrs if a["kcode"] in ("BRIGHT", "UNDERLINE", "CONCEAL") and a["on"] and not a["following"])
                    sm = [x for x in same.get((sc["glyph_code"], is_inv(sc)), []) if x != code] if sc and sc["glyph_code"] is not None and not sc["hw_interpreted"] else []
                    cells.append({"code": code, "sc": sc, "glyph": gl, "attrs": attrs, "tags": tags, "fx": fx,
                                  "flash": any(a["kcode"] == "FLASH" and a["on"] and not a["following"] for a in attrs),
                                  "gev": (glyph_ev.get((gl["source_charset_id"], gl["code"])) or (None, 0)) if gl and gl.get("source_charset_id") is not None else (None, 0),
                                  "attr_rgb": next((a["rgb"] for a in attrs if a["kcode"] == "COLOR" and a["rgb"] and not a["following"]), None),
                                  "same": ranges_text(sm),
                                  "inv": is_inv(sc) if sc else False,
                                  "pb": ({"first": [prim], "more": [x for x in pb if x != prim]} if prim in pb else
                                         {"first": [], "more": pb}) if sc else None})
                rows.append({"high": high, "cells": cells})
            screen_grids.append({"machine": m["m"], "s": cs["s"] if cs else None, "rows": rows, "n": len(codes),
                                 "special": special if si == 0 else [],
                                 "state": d.table_status.get((kind_id, "M", mid))})
    with_examples = sum(1 for x in entries if d.examples[x["id"]])
    examples_to_verify = sum(1 for x in entries for y in d.examples[x["id"]] if not y["verified"])
    layer_ids = [s["layer_id"] for s in d.stacks[did]]
    machine_ids = [m["m"]["id"] for m in machines]
    tables = d.table_states(layer_ids, machine_ids)
    errors_notes = [st["notes"] for t in tables if t["k"]["code"] == "ERRORS"
                    for _, st in t["owners"] if st and st["notes"]]
    # colours and palettes of the machines of the dialect (panel Color codes): the same data as the machine page
    machine_colours = []
    for x in machines:
        cc, pp = color_context(d, x["m"]), palette_context(d, x["m"])
        if cc["tables"] or cc["large"] or pp["paired"] or pp["singles"]:
            machine_colours.append({"m": x["m"], "colors": cc, "palettes": pp})
    # state of the tables of the kinds shown in the bar: "na" when every owner says it does not exist
    kind_na = {t["k"]["code"]: bool(t["owners"]) and all(st and st["status"] == "NOT_APPLICABLE" for _, st in t["owners"]) for t in tables}

    # year of the dialect; when the data has none, the year of the hardware it runs on (rule A25, the earliest machine with a year)
    year_shown = {"year": dia["year"], "from_machine": None}
    if not dia["year"]:
        main = [x for x in machines if x["r"]["is_default"]] or machines          # the machine of the dialect; never another one
        dated = sorted((x["m"]["year"], x["m"]["name"]) for x in main if x["m"]["year"])
        if dated:
            year_shown = {"year": dated[0][0], "from_machine": dated[0][1]}
    keys_as_abbr = keyword_columns(d, keywords, machines, key_codes)
    keyword_popups(d, keywords, machines, dia)
    return {"dia_parties": d.parties("SELECT party_id, party_name, role FROM v_dialect_party WHERE dialect_id = ? ORDER BY position", did),
            "year_shown": year_shown, "dia": dia, "stack": stack, "charsets": charsets, "machines": machines, "by_category": by_category,
            "tables": tables, "machine_colours": machine_colours, "kind_na": kind_na, "editing": editing, "layer_rows": layer_rows(d, dia), "program_layout": program_layout, "memory_areas": memory_areas,
            "pointers": pointers, "memory_map": memory_map, "control_structures": control_structures,
            "procedures": procedures, "base_constants": base_constants, "token_grids": token_grids, "screen_grids": screen_grids, "key_groups": key_groups, "key_grids": key_grids, "key_list": key_list,
            "with_examples": with_examples, "examples_to_verify": examples_to_verify,
            "key_codes": key_codes, "card_codes": card_codes, "card_grids": card_grids, "cs_attr": cs_attr, "cs_legend": cs_legend, "control_codes": control_codes, "cs_cut": cs_cut, "cs_std": cs_std, "char_groups": char_groups, "set_alts": set_alts, "fmt2_machines": FMT2_MACHINES, "control_by_code": {g["code"]: list({(r["mode"] or "", r["action"] or ""): {"m": r["mode"] or "", "a": r["action"] or ""} for r in g["rows"]}.values()) for g in control_codes},
            "colour_note": {sid: ("Colour: index in the row bits" if lg["mode"] == "row_bits" else "") for sid, lg in cs_legend.items()}, "compare": compare, "no_effect": no_effect, "musical_notes": musical_notes,
            "n_entries": len(entries), "keywords": keywords, "operators_ev": ev_summary((f.get("evidence"), f.get("verified")) for r in operators for i in r["items"] for f in i.get("forms", [])), "keywords_ev": ev_summary((k["k"].get("evidence"), k["k"].get("verified")) for k in keywords), "keys_as_abbr": keys_as_abbr, "keywords_no_token": sum(1 for k in keywords if not any(k["tokens"])), "types": types, "types_ev": ev_summary((x["t"].get("evidence"), x["t"].get("verified")) for x in types), "errors": errors, "errors_ev": ev_summary((e.get("evidence"), e.get("verified")) for e in errors),
            "features": features, "features_missing": features_missing, "features_total": sum(x["total"] for x in features),
            "features_to_verify": features_to_verify, "features_ev": ev_summary((f["evidence"], f["verified"]) for s in features for f in s["items"] if f["feature_id"] is not None), "errors_notes": errors_notes, "constructs": constructs, "operators": operators,
            "variable_kinds": variable_kinds, "parameter_kinds": parameter_kinds,
            "variable_groups": variable_groups_, "variable_notes": variable_notes, "parameter_groups": parameter_groups_}


# ---------------------------------------------------------------------
# Diagnostics page: what is incomplete or not proven in a dialect
# ---------------------------------------------------------------------
EVIDENCE_ORDER = ["MANUAL", "INFERRED", "NULL", "TESTED"]      # order of the counts
EVIDENCE_RANK = {"INFERRED": 0, "MANUAL": 1, "NULL": 2}       # order of the rows to check


def _ph(ids):
    """Placeholders for an IN (...) list; 'NULL' when the list is empty."""
    return ",".join("?" * len(ids)) or "NULL"


def _code_ranges(codes):
    """[1, 2, 3, 7] -> '1-3, 7'"""
    out = []
    for c in sorted(set(codes)):
        if out and c == out[-1][1] + 1:
            out[-1][1] = c
        else:
            out.append([c, c])
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in out)


def _evidence_group(name, label, rows):
    """rows: dicts with 'ev' (evidence or None), 'text' and 'url'."""
    counts = {k: 0 for k in EVIDENCE_ORDER}
    for r in rows:
        counts[r["ev"] or "NULL"] += 1
    todo = sorted((r for r in rows if r["ev"] != "TESTED"), key=lambda r: EVIDENCE_RANK.get(r["ev"] or "NULL", 3))
    return {"name": name, "label": label, "counts": counts, "total": len(rows), "rows": todo}


def code_pair_checks(d, did, machine_ids):
    """A62 (refined by Organizzazione, 2026-12-29): the screen codes of the machines of a dialect that SEVERAL character codes print, against the
    keys (key_code) and the primary chosen by the owner (screen_code.primary_character_code). A screen code printed by one code is never listed.
    Lists of {"machine", "screen", "codes"}: several (no primary chosen and several codes typed by a key alone, or tied on the fewest modifiers),
    primary_no_key (the primary is not typable while another code is), secondary_key (a secondary code that a key alone gives),
    no_key (information: no key gives any of the codes)."""
    out = {"several": [], "primary_no_key": [], "secondary_key": [], "no_key": []}
    try:
        by_m = defaultdict(lambda: defaultdict(set))          # machine -> screen code -> character codes that print it
        for r in d.q("SELECT mc.machine_id, c.code, c.screen_code FROM v_machine_character_code mc "
                     "JOIN character_code c ON c.id = mc.character_code_id "
                     "JOIN machine_dialect md ON md.machine_id = mc.machine_id AND md.dialect_id = ? "
                     "WHERE (mc.source = 'FIRMWARE' OR mc.dialect_id = ?) AND c.screen_code IS NOT NULL AND c.operation <> 'REMOVE' "
                     "AND c.kind IN ('PRINTABLE', 'UNUSED', 'CONTROL') AND COALESCE(c.is_token, 0) = 0", did, did):
            by_m[r["machine_id"]][r["screen_code"]].add(r["code"])
        for mid in machine_ids:
            by = by_m[mid]
            mods = {}
            for k in d.q("SELECT code, modifier FROM key_code WHERE machine_id = ? AND code IS NOT NULL", mid):
                mods[k["code"]] = min(modifier_count(k["modifier"]), mods.get(k["code"], 99))
            for sc in d.q("SELECT code, primary_character_code FROM screen_code WHERE machine_id = ? ORDER BY code", mid):
                cs = by.get(sc["code"], set())
                if len(cs) < 2:
                    continue
                item = {"machine": d.machines[mid], "screen": sc["code"], "codes": sorted(cs)}
                p = sc["primary_character_code"]
                typable = [c for c in cs if c in mods]
                if p is None:
                    if not typable:
                        out["no_key"].append(item)
                    elif pick_primary(cs, mods) is None:
                        out["several"].append(item)
                else:
                    if p not in mods and typable:
                        out["primary_no_key"].append(item)
                    if mods.get(p) != 0 and any(c != p and mods.get(c) == 0 for c in cs):          # a tie between codes typed alone, settled by the owner, is not a problem
                        out["secondary_key"].append(item)
    except sqlite3.OperationalError:
        pass
    return out


def diagnostics_context(d, dia):
    did = dia["id"]
    dia_url = dialect_url(dia)
    layer_ids = [s["layer_id"] for s in d.stacks[did]]
    machine_ids = [r["machine_id"] for r in d.dialect_machines(did)]
    entries = sorted((d.entries[r["entry_id"]] for r in d.dialect_entries[did]),
                     key=lambda e: (e["category_id"], e["name"].upper()))
    forms = [f for e in entries for f in d.entry_forms[e["id"]]]
    params = [p for f in forms for p in d.form_parameters[f["id"]]]

    def at_form(f):
        e = d.entries[f["entry_id"]]
        return {"entry": e, "form": f, "titled": len(d.entry_forms[e["id"]]) > 1}

    def form_text(f):
        e = d.entries[f["entry_id"]]
        many = len(d.entry_forms[e["id"]]) > 1
        return e["name"] + (f" ({f['title'] or 'form ' + str(f['position'])})" if many else "")

    def safe(sql, *args):
        try:
            return d.q(sql, *args)
        except sqlite3.OperationalError:      # older database without that table or column
            return []

    # 1. open questions
    open_questions = [{"q": r, "owner": d.layers.get(r["layer_id"]) or d.machines.get(r["machine_id"])}
                      for r in safe(f"SELECT * FROM open_question WHERE resolved = 0 AND (layer_id IN ({_ph(layer_ids)}) "
                                    f"OR machine_id IN ({_ph(machine_ids)})) ORDER BY position, id",
                                    *layer_ids, *machine_ids)]

    # 2. examples
    examples_todo = [{"entry": e, "x": x, "form": d.forms.get(x["form_id"])}
                     for e in entries for x in d.examples[e["id"]] if not x["verified"]]
    no_examples = [e for e in entries if not d.examples[e["id"]]]

    # 3. errors
    errors_todo = []
    by_entry = {}
    for r in safe("SELECT * FROM v_entry_error WHERE dialect_id = ? AND verified = 0 ORDER BY position, number", did):
        r = dict(r, form=d.forms.get(r["form_id"]), parameter=d.parameters.get(r["parameter_id"]))
        if r["entry_id"] not in by_entry:
            by_entry[r["entry_id"]] = {"entry": d.entries[r["entry_id"]], "rows": []}
        by_entry[r["entry_id"]]["rows"].append(r)
    for e in entries:
        if e["id"] in by_entry:
            errors_todo.append(by_entry[e["id"]])
    unused_errors = safe("SELECT e.* FROM v_dialect_error x JOIN error e ON e.id = x.error_id "
                         "WHERE x.dialect_id = ? AND x.error_id NOT IN "
                         "(SELECT error_id FROM v_entry_error WHERE dialect_id = ? AND error_id IS NOT NULL) "
                         "ORDER BY e.number, e.code", did, did)

    # 4. syntax
    syntax_differs, no_original = [], []
    for f in forms:
        raw, _, _ = d.form_syntax(f["id"])
        if not f["original_syntax"]:
            no_original.append(dict(at_form(f), rebuilt=syntax_html(raw)))
        elif same_syntax(raw, f["original_syntax"]) is False:
            syntax_differs.append(dict(at_form(f), rebuilt=syntax_html(raw), original=f["original_syntax"], why=syntax_why(d, f["id"])))

    # 5. evidence
    evidence = []
    if params and "evidence" in params[0]:
        evidence.append(_evidence_group("parameter", "Parameters", [
            {"ev": p["evidence"], "text": f"{form_text(d.forms[p['form_id']])} · {p['name']}",
             "url": entry_url(d.entries[d.forms[p["form_id"]]["entry_id"]])} for p in params]))
        evidence.append(_evidence_group("parameter_limit", "Parameter limits", [
            {"ev": l.get("evidence"), "text": f"{form_text(d.forms[p['form_id']])} · {p['name']} "
                                              f"{interval(l['minimum'], l['maximum'], l['min_inclusive'], l['max_inclusive']) or ''}"
                                              + (f" ({d.machines[l['machine_id']]['name']})" if l["machine_id"] else ""),
             "url": entry_url(d.entries[d.forms[p["form_id"]]["entry_id"]])}
            for p in params for l in d.limits[p["id"]]]))
        evidence.append(_evidence_group("allowed_value", "Allowed values", [
            {"ev": v.get("evidence"), "text": f"{form_text(d.forms[p['form_id']])} · {p['name']} = {v['value']}",
             "url": entry_url(d.entries[d.forms[p["form_id"]]["entry_id"]])}
            for p in params for v in d.allowed_values[p["id"]]]))
    if forms and "evidence" in forms[0]:
        evidence.append(_evidence_group("syntax_form", "Syntax forms (returned range and description)", [
            {"ev": f["evidence"], "text": form_text(f) + (f" → {interval(f['return_min'], f['return_max'], f['return_min_inclusive'], f['return_max_inclusive'])}"
                                                           if f["return_min"] is not None or f["return_max"] is not None else ""),
             "url": entry_url(d.entries[f["entry_id"]])} for f in forms]))
    codes = safe("SELECT c.code, c.mode, c.evidence FROM v_dialect_character_code x "
                 "JOIN character_code c ON c.id = x.character_code_id WHERE x.dialect_id = ? ORDER BY c.mode, c.code", did)
    if codes:
        g = _evidence_group("character_code", "Character codes", [{"ev": c["evidence"], "text": "", "url": ""} for c in codes])
        by_ev = defaultdict(list)
        for c in codes:
            if c["evidence"] != "TESTED":
                by_ev[(c["evidence"] or "NULL", c["mode"])].append(c["code"])
        g["rows"] = [{"ev": None if ev == "NULL" else ev, "url": dia_url + "#characters",
                      "text": (f"mode {mode}: " if mode else "") + _code_ranges(cs)}
                     for (ev, mode), cs in sorted(by_ev.items(), key=lambda kv: (EVIDENCE_RANK.get(kv[0][0], 3), kv[0][1] or ""))]
        evidence.append(g)
    kinds = safe("SELECT v.* FROM v_dialect_variable_kind x JOIN variable_kind v ON v.id = x.variable_kind_id "
                 "WHERE x.dialect_id = ? ORDER BY v.id", did)
    fields = []
    for v in kinds:
        for f in safe("SELECT * FROM variable_layout_field WHERE variable_kind_id = ? ORDER BY layout, position", v["id"]):
            fields.append({"ev": f.get("evidence"), "url": dia_url + "#variables",
                           "text": v["name"] + (f" ({f['layout_name']})" if f.get("layout_name") else "") + f" · {f['name']}"})
    if fields:
        evidence.append(_evidence_group("variable_layout_field", "Variables in memory", fields))
    program = safe("SELECT p.* FROM v_dialect_program_layout x JOIN program_layout_field p ON p.id = x.field_id "
                   "WHERE x.dialect_id = ? ORDER BY p.position", did)
    if program:
        evidence.append(_evidence_group("program_layout_field", "Program in memory", [
            {"ev": f.get("evidence"), "url": dia_url + "#program", "text": f["name"]} for f in program]))
    areas = safe("SELECT m.* FROM v_dialect_memory_area x JOIN memory_area m ON m.id = x.memory_area_id "
                 "WHERE x.dialect_id = ? ORDER BY m.area", did)
    if areas:
        evidence.append(_evidence_group("memory_area", "Memory areas (before and after)", [
            {"ev": a.get("evidence"), "url": dia_url + ("#program" if a["area"] == "PROGRAM" else "#variables"),
             "text": a["area"].lower()} for a in areas]))

    for table, label, panel in (("memory_pointer", "Memory pointers", "#program"),
                                ("control_structure", "Loops and subroutines in memory", "#control")):
        rows = d.layered(table, ("area", "name") if table == "memory_pointer" else ("kind_id",), did)
        if rows:
            evidence.append(_evidence_group(table, label, [
                {"ev": r.get("evidence"), "url": dia_url + panel,
                 "text": r["name"] if table == "memory_pointer" else
                         next((k["name"] for k in d.q("SELECT name FROM control_structure_kind WHERE id = ?", r["kind_id"])), "")}
                for r in rows]))

    cards = safe("SELECT c.* FROM v_dialect_card_code x JOIN card_code c ON c.id = x.card_code_id "
                 "WHERE x.dialect_id = ? ORDER BY c.id", did)
    if cards:
        evidence.append(_evidence_group("card_code", "Card codes", [
            {"ev": c.get("evidence"), "url": dia_url + "#cards",
             "text": c["name"] or c["character"]} for c in cards]))

    # 6. features
    feature_rows = safe("SELECT * FROM v_dialect_feature_all WHERE dialect_id = ? ORDER BY section_position, position", did)
    features_missing = [r for r in feature_rows if r["feature_id"] is None]
    features_todo = [r for r in feature_rows if r["feature_id"] is not None and not r["verified"]]

    # 7. tables
    tables_todo, tables_no_status = [], []
    tables_pairs = tables_done = 0                   # A76: (table kind, owner) pairs of the dialect and those complete
    for t in d.table_states(layer_ids, machine_ids):
        if not t["owners"]:
            continue
        for owner, st in t["owners"]:
            if st and st["status"] != "NOT_APPLICABLE":
                tables_pairs += 1
                tables_done += 1 if st["status"] == "COMPLETE" else 0
        for owner, st in t["owners"]:
            if st and st["status"] in ("TO_DO", "PARTIAL"):
                tables_todo.append({"k": t["k"], "owner": owner, "st": st})
        if all(st is None for _, st in t["owners"]) and not t["k"].get("is_optional"):
            # optional kinds (table_kind.is_optional: Device codes, Color codes, Musical notes) are not a gap without a status
            tables_no_status.append(t["k"])

    # 8. gaps
    params_no_description = [dict(at_form(d.forms[p["form_id"]]), p=p) for p in params
                             if not (p["description"] or "").strip()]
    forms_no_action = [at_form(f) for f in forms if not d.form_actions[f["id"]]]
    keywords_no_token = sorted((d.keywords[k] for k in d.dialect_keywords[did]
                                if not any(t["machine_id"] is None or t["machine_id"] in machine_ids
                                           for t in d.tokens[k])), key=lambda k: k["text"].upper())
    kinds_no_length = [{"v": v, "missing": [c for c in ("max_name_length", "significant_chars") if v.get(c) is None]}
                       for v in kinds if v.get("max_name_length") is None or v.get("significant_chars") is None]
    # entries whose usage_mode is not known (NULL), grouped by category
    no_usage = []
    if entries and "usage_mode" in entries[0]:
        for c in d.categories.values():
            items = [e for e in entries if e["category_id"] == c["id"] and e["usage_mode"] is None]
            if items:
                no_usage.append((c, items))
    # procedures not yet verified, and commands of the firmware of the machines without evidence
    try:
        proc_ids = {r["procedure_id"] for r in d.q("SELECT procedure_id FROM v_dialect_procedure WHERE dialect_id = ?", did)}
    except sqlite3.OperationalError:          # database without procedures
        proc_ids = set()
    procedures_todo = sorted((d.procedures[i] for i in proc_ids if not d.procedures[i]["verified"]),
                             key=lambda p: p["name"].upper())
    commands_no_evidence = [{"c": c, "firmware": d.firmwares[c["firmware_id"]],
                             "machine": d.machines[d.firmwares[c["firmware_id"]]["machine_id"]]}
                            for c in d.firmware_commands.values()
                            if c["evidence"] is None and d.firmwares[c["firmware_id"]]["machine_id"] in machine_ids]
    # firmware: only if the database has the new data
    fw_gaps = None
    if d.has_command_trees:
        fws = [f for f in d.firmwares.values() if f["machine_id"] in machine_ids]
        fw_gaps = {
            "no_tree": [{"c": c, "firmware": f, "machine": d.machines[f["machine_id"]]} for f in fws
                        for c in d.firmware_commands.values()
                        if c["firmware_id"] == f["id"] and c["id"] not in d.renderer.command_root],
            "kinds": [{"k": k, "firmware": f, "machine": d.machines[f["machine_id"]]} for f in fws
                      for k in d.fw_kinds[f["id"]] if not k["notes"]],
            "states": [{"s": s, "firmware": f, "machine": d.machines[f["machine_id"]]} for f in fws
                       for s in d.fw_states[f["id"]] if s.get("lifetime") is None],
            "no_mode": [{"firmware": f, "machine": d.machines[f["machine_id"]]} for f in fws
                        if f.get("parse_mode") is None],
        }
        fw_gaps["total"] = sum(len(v) for v in fw_gaps.values())
    areas_missing = [{"a": a, "missing": [c for c in ("prologue", "epilogue") if a.get(c) is None]}
                     for a in areas if a.get("prologue") is None or a.get("epilogue") is None]

    evidence_todo = sum(len(g["rows"]) if g["name"] != "character_code"
                        else g["total"] - g["counts"]["TESTED"] for g in evidence)
    bsd = block_structures(d)
    mine = set(bsd["by_dialect"].get(did, []))
    bs_problems = [p for p in bsd["problems"] if p["block_structure_id"] in mine]
    code_checks = code_pair_checks(d, did, machine_ids)
    sections = [
        ("open-questions", "Open questions", len(open_questions)),
        ("examples", "Examples", len(examples_todo) + len(no_examples)),
        ("errors", "Errors", sum(len(x["rows"]) for x in errors_todo) + len(unused_errors)),
        ("syntax", "Syntax", len(syntax_differs) + len(no_original)),
        ("features", "Features", len(features_missing) + len(features_todo)),
        ("tables", "Tables", len(tables_todo) + len(tables_no_status)),
        ("gaps", "Gaps", len(params_no_description) + len(forms_no_action) + len(keywords_no_token)
                         + len(kinds_no_length) + len(areas_missing)
                         + sum(len(items) for _, items in no_usage)
                         + len(procedures_todo) + len(commands_no_evidence) + (fw_gaps["total"] if fw_gaps else 0)
                         + len(bs_problems) + len(code_checks["primary_no_key"]) + len(code_checks["secondary_key"]) + len(code_checks["several"])),
    ]
    ready = ready_lists(d, "D", dia["code"], dialect_url(dia))
    above = above_lists(d, "D", dia["code"], dialect_url(dia))
    return {"above": above, "above_n": sum(a["n"] for a in above), "ready": ready, "ready_n": sum(a["n"] for a in ready), "dia": dia, "code_checks": code_checks, "machine_diag": [machine_diagnostics(d, d.machines[i]) for i in machine_ids],
            "sections": sections, "total": sum(n for _, _, n in sections),
            "open_questions": open_questions, "examples_todo": examples_todo, "no_examples": no_examples,
            "errors_todo": errors_todo, "unused_errors": unused_errors,
            "syntax_differs": syntax_differs, "no_original": no_original,
            "evidence": evidence, "evidence_order": EVIDENCE_ORDER,
            "features_missing": features_missing, "features_todo": features_todo,
            "tables_todo": tables_todo, "tables_no_status": tables_no_status, "tables_pairs": tables_pairs, "tables_done": tables_done,
            "params_no_description": params_no_description, "forms_no_action": forms_no_action,
            "keywords_no_token": keywords_no_token, "kinds_no_length": kinds_no_length, "bs_problems": bs_problems,
            "areas_missing": areas_missing, "no_usage": no_usage,
            "procedures_todo": procedures_todo, "commands_no_evidence": commands_no_evidence,
            "fw_gaps": fw_gaps}


PARSE_MODES = {"IMMEDIATE": "immediate: each command is executed as soon as it is recognized, without checking the rest "
                            "of the line (an error at the end leaves what came before already executed)",
               "WHOLE_LINE": "whole line: the line is analyzed completely before anything is executed"}


def code_label(d, machine_id, code):
    """A 7-bit code as the site shows it: hex value, and the standard name (control code) or the character."""
    a = d.ascii_name(machine_id, code)
    if a:
        return {"hex": "$%02X" % code, "text": a["abbreviation"], "title": a["title"]}
    c = code & 0x7F
    if c == 0x20:
        return {"hex": "$%02X" % code, "text": "SPACE", "title": "space bar"}
    return {"hex": "$%02X" % code, "text": chr(c) if 0x20 < c < 0x7F else "", "title": None}


def key_label_of(d, mid, code):
    """The labels of a key of the line editor, the first being its name and the others its aliases (the same code from
    another key: ← and SHIFT + O). Names are those of the machine's keyboard (key_code: key and modifier, for the machine or
    for all machines; a key without modifier first). Only a key that the keyboard table does not have takes the standard
    name of its ASCII code (CR, ESC), and a printable character is shown as it is. Returns {"hex", "text", "title", "names"}."""
    label = code_label(d, mid, code & 0x7F)
    c = code & 0x7F
    try:
        rows = d.q("SELECT key, modifier, machine_id FROM key_code WHERE machine_id = ? AND code = ? ORDER BY modifier IS NOT NULL, id",
                   mid, code)
        if not rows:          # no key of the machine: the key of the keyboard of every machine with that code
            rows = d.q("SELECT key, modifier, machine_id FROM key_code WHERE machine_id IS NULL AND code IN (?, ?) "
                       "ORDER BY modifier IS NOT NULL, id", code, c)[:1]
        else:                 # the keys of every machine that give exactly that code are aliases
            rows = list(rows) + list(d.q("SELECT key, modifier, machine_id FROM key_code WHERE machine_id IS NULL AND code = ? "
                                         "ORDER BY modifier IS NOT NULL, id", code))
    except sqlite3.OperationalError:
        rows = []
    names, seen = [], set()
    for k in rows:
        mod = re.sub(r"\b(CNTL|CONTROL)\b", "CTRL", (k["modifier"] or "").strip().upper())
        name = ("%s + %s" % ((k["modifier"] or "").strip(), k["key"])) if mod else k["key"]
        norm = ("%s + %s" % (mod, k["key"].upper())) if mod else k["key"].upper()
        if norm not in seen:
            seen.add(norm)
            names.append(name)
    if 0x20 <= c < 0x7F:                       # a printable character is its own name unless the machine has a named key
        own = [k["key"] for k in rows if k["machine_id"] == mid and not k["modifier"]]
        if c == 0x20 or not own:
            shown = label["text"].upper() if "a" <= label["text"] <= "z" and len(label["text"]) == 1 else label["text"]    # G8: the key as on the key cap
            names = [shown] + [x for x in names if x.lower() != label["text"].lower()]
        else:
            names = own[:1] + [x for x in names if x != own[0]]
    elif not names:
        names = [label["text"] or label["hex"]]
    return {"hex": "$%02X" % code, "text": names[0], "title": label["title"] if names[0] == label["text"] else None, "names": names}


def strip_key_name(effect, names):
    """The effect of a key without the name of the key that opens it ("RETURN: ..." under RETURN): the Key column has it."""
    norm = lambda t: "".join(sorted(re.sub(r"[^A-Za-z0-9\u2190]", "", re.sub(r"\[\[|\]\]", "", t or "")).upper()))
    mt = re.match(r"^([^:]{1,70}?):\s+(\S.*)$", effect or "", re.S)
    if not mt:
        return effect
    head = mt.group(1)
    outer = re.sub(r"\s*\([^)]*\)", "", head)
    inner = re.findall(r"\(([^)]*)\)", head)
    known = {norm(n) for n in names}
    if norm(outer) in known and all(norm(i) in known for i in inner if not i.lower().startswith("code ")):
        rest = mt.group(2)
        note = [i for i in inner if i.lower().startswith("code ")]
        if note:
            rest = rest.rstrip(".") + " (" + note[0] + ")."
        return rest[:1].upper() + rest[1:]
    return effect


def mark_text(d, k, mark):
    """A base mark of a parameter type as the site shows it (prefix/suffix, closing mark, digits, bits, token...)."""
    side = "prefix" if mark["side"] == "PREFIX" else "suffix"
    base = {2: "binary", 8: "octal", 10: "decimal", 16: "hexadecimal"}[mark["radix"]]
    lo, hi = mark.get("min_digits"), mark.get("max_digits")
    if lo is not None and lo == hi:
        digits = str(lo)
    elif lo is not None and hi is not None:
        digits = "%d–%d" % (lo, hi)
    elif hi is not None:
        digits = "up to %d" % hi
    elif lo is not None:
        digits = "at least %d" % lo
    else:
        digits = None
    token = d.internal_token_by_id.get(mark.get("internal_token_id"))
    return {"mark": mark["mark"], "end": mark.get("end_mark"), "side": side, "base": base, "notes": mark["notes"],
            "optional": k["radix"] is not None, "digits": digits, "bits": mark.get("value_bits"),
            "token": token, "error": d.error_label(mark.get("error_code")), "evidence": mark.get("evidence")}


NUMBER_WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
RADIX_FORM = {2: "binary digits 0-1", 8: "octal digits 0-7", 10: "decimal digits 0-9", 16: "hexadecimal digits 0-9, A-F"}


def language_commands(d, f):
    """The commands of the pseudo-language of a firmware (the Text and Graphics commands of a plotter), by group, as the
    General syntax shows them; [] for a database without the table or a firmware without such commands."""
    try:
        rows = d.q("SELECT * FROM firmware_language_command WHERE firmware_id = ? ORDER BY position", f["id"])
    except sqlite3.OperationalError:
        return []
    groups = []
    for r in rows:
        g = r["group_name"] or ""
        if not groups or groups[-1]["name"] != g:
            groups.append({"name": g, "rows": []})
        groups[-1]["rows"].append(r)
    return groups


def firmware_view(d, f, mid, commands, line, kinds, ignored, keys, states):
    """The firmware as the standard sub-sections show it: UI (a short paragraph, the keys, what happens on an error)
    and General syntax (what a line is, the values, the special characters, the state)."""
    ui_intro = []
    if f.get("prompt") or keys:
        ui_intro.append("Typed on the keyboard.")
    if f.get("prompt"):
        # the prompt is what the computer types (G10): the text before a comment in parentheses is an answer mark
        pr = f["prompt"].strip()
        mt = re.match(r"^([^({`]+?)\s*(\(.*)?$", pr)
        word, rest = (mt.group(1), mt.group(2)) if mt and "{{" not in pr else (None, None)
        pr = ("{{%s}}%s" % (word, " " + rest if rest else "")) if word else pr
        ui_intro.append("Prompt: %s%s" % (pr, "" if pr.endswith((".", ")", "}}")) else "."))
    if f.get("overflow_effect"):
        ui_intro.append(f["overflow_effect"])
    elif f.get("input_buffer_size"):
        ui_intro.append("A line holds up to %s characters." % f["input_buffer_size"])
    key_rows = [{"label": k["label"], "code": k["code"], "effect": k["effect"], "evidence": k.get("evidence"), "verified": k.get("verified")} for k in keys]
    # General syntax
    intro = (line["c"]["description"] if line and line["c"]["description"] else None) or PARSE_MODES.get(f.get("parse_mode"))
    values = []
    for k in kinds:
        radix = k["k"]["radix"]
        form = RADIX_FORM.get(radix) or (k["k"]["nature"] or "").lower().replace("_", " ")
        marks = ["%s%s %s" % ("optional " if mk.get("optional") else "", mk["side"].lower(), mk["mark"])
                 for mk in k["marks"] if mk.get("mark")]
        if marks:
            form += "; " + ", ".join(marks)
        n = k["k"]["digits_kept"]
        rule = "Only the last %s digit%s typed count%s" % (NUMBER_WORDS.get(n, n), "" if n == 1 else "s", "s" if n == 1 else "") if n else (k["k"]["notes"] or "")
        values.append({"name": re.sub(r"\s*\([^)]*\)\s*$", "", k["k"]["name"]) or k["k"]["name"], "form": form, "rule": rule})
    special = []
    if d.has_command_trees and f.get("parse_mode"):          # a firmware that reads a typed line
        seen = set()
        for c in commands:
            for r in d.q("SELECT text FROM syntax_node WHERE firmware_command_id = ? AND kind = 'LITERAL' ORDER BY id", c["c"]["id"]):
                t = (r["text"] or "").strip()
                if len(t) == 1 and t not in seen:
                    seen.add(t)
                    special.append({"chars": [t], "role": "Reserved: " + c["c"]["name"][:1].lower() + c["c"]["name"][1:]})
    for r in ignored:
        lo, hi = r["first"], r["last"]
        sentences = [x.strip() for x in re.split(r"(?<=[.!?])\s+", (r["notes"] or "").strip()) if x.strip()]
        role = "Ignored" + (": " + sentences[-1] if sentences else "")
        a, b = int(lo["hex"][1:], 16), int(hi["hex"][1:], 16)
        if b - a < 16:
            chars = [code_label(d, mid, x)["text"] or "$%02X" % x for x in range(a, b + 1)]
        else:
            chars = ["%s – %s" % (lo["hex"], hi["hex"])]
        special.append({"chars": chars, "role": role, "evidence": r.get("evidence"), "verified": r.get("verified")})
    # What the firmware remembers: a paragraph that says what it is for (firmware.state_description) and a table of what is
    # kept between commands (not what lives within one line), with the commands that set and use it. Without the paragraph
    # neither is shown (a marker comment tells the checks).
    weakest = {"INFERRED": 0, "MANUAL": 1, "TESTED": 2}
    state_rows = []
    for s in states:
        if s["lifetime"] == "LINE":
            continue
        sets, uses, evs = [], [], []
        for c in commands:
            cell = d.fw_command_states.get(c["c"]["id"], {}).get(s["id"])
            if not cell:
                continue
            if cell["access"] in ("WRITES", "READS_WRITES"):
                sets.append(c["c"]["name"])
            if cell["access"] in ("READS", "READS_WRITES"):
                uses.append(c["c"]["name"])
            evs.append(cell["evidence"])
        known = [e for e in evs if e]
        state_rows.append({"name": s["name"], "kept": (s["description"] or "").strip(), "set_by": ", ".join(sets),
                           "used_by": ", ".join(uses), "initial": initial_text(s),
                           "evidence": min(known, key=lambda e: weakest[e]) if known else None})
    state_text = (f.get("state_description") or "").strip() or None
    state_missing = f["code"] if state_rows and not state_text else None
    if not state_text:
        state_rows = []
    return {"ui_intro": ui_intro, "edit_keys": key_rows, "error": f.get("error_effect"),
            "intro": intro, "value_types": values, "special": special, "states": state_rows,
            "state_text": state_text, "state_missing": state_missing, "language": language_commands(d, f)}


def firmware_context(d, f, m):
    """A firmware as the machine page shows it: header, commands with their trees, value types, tables."""
    mid = m["id"]
    commands = []
    for c in d.firmware_commands.values():
        if c["firmware_id"] != f["id"]:
            continue
        tree = d.command_syntax(c["id"]) if d.has_command_trees else None
        commands.append({"c": c, "source": d.sources.get(c["source_id"]),
                         "actions": [(d.actions[x["action_id"]], x) for x in d.command_actions[c["id"]]],
                         "tree": syntax_html(tree[0]) if tree else None,
                         "notes": tree[1] if tree else [],
                         "is_line": bool(tree and tree[2]),
                         "matches": (None if tree[2] else same_syntax(tree[0].replace("<", "").replace(">", ""),
                                                                      c["syntax"].replace("<", "").replace(">", ""))) if tree else None})
    line = [x for x in commands if x["is_line"]]
    commands = [x for x in commands if not x["is_line"]] + []
    kinds = []
    for k in d.fw_kinds[f["id"]]:
        kinds.append({"k": k, "marks": [mark_text(d, k, x) for x in d.kind_marks[k["id"]]],
                      "type_class": d.type_classes.get(k["type_class_id"])})
    ignored = [{"first": code_label(d, mid, r["first_code"]), "last": code_label(d, mid, r["last_code"]),
                "single": r["first_code"] == r["last_code"], "notes": r["notes"],
                "evidence": r.get("evidence"), "verified": r.get("verified")} for r in d.fw_ignored[f["id"]]]
    keys = []
    for r in d.fw_keys[f["id"]]:
        lab = key_label_of(d, mid, r["code"])
        keys.append({"code": r["code"], "label": lab, "effect": strip_key_name(r["effect"], lab["names"]),
                     "evidence": r.get("evidence"), "verified": r.get("verified")})
    states = d.fw_states[f["id"]]
    matrix = []
    if states:
        for x in commands + line:
            row = d.fw_command_states.get(x["c"]["id"])
            if row:
                matrix.append({"c": x["c"], "cells": [row.get(s["id"]) for s in states]})
    view = firmware_view(d, f, mid, commands, line[0] if line else None, kinds, ignored, keys, states)
    return {"view": view, "f": f, "commands": commands, "line": line[0] if line else None, "kinds": kinds,
            "ignored": ignored, "edit_keys": keys, "states": states, "matrix": matrix,
            "parse_mode": PARSE_MODES.get(f.get("parse_mode")),
            "has_header": any(f.get(k) is not None for k in ("parse_mode", "prompt", "input_buffer_size",
                                                               "overflow_effect", "error_effect"))}


def firmware_errors(d, f):
    """Errors and warnings printed by a firmware (rule M25, D-0321): rows of `error` with firmware_id, "Raised by" = the commands of
    firmware_error_command and the accesses that end in the error (firmware_access.error_id). Returns {"errors", "notrap", "warnings"}
    (lists of dict rows) or None when the firmware has none or the database has no such column."""
    try:
        rows = d.q("SELECT * FROM error WHERE firmware_id = ?", f["id"])
    except sqlite3.OperationalError:
        return None
    if not rows:
        return None
    raised = {}
    for q_ in ("SELECT error_id, firmware_command_id FROM firmware_error_command WHERE firmware_id = ?",
               "SELECT error_id, firmware_command_id FROM firmware_access WHERE firmware_id = ? AND error_id IS NOT NULL AND firmware_command_id IS NOT NULL"):
        try:
            for r in d.q(q_, f["id"]):
                raised.setdefault(r["error_id"], [])
                if r["firmware_command_id"] not in raised[r["error_id"]]:
                    raised[r["error_id"]].append(r["firmware_command_id"])
        except sqlite3.OperationalError:
            pass
    by_id = {r["id"]: dict(r) for r in rows}
    out = []
    for r in rows:
        r = dict(r)
        r["warning"] = (r.get("severity") or "ERROR") == "WARNING"
        r["trappable"] = r.get("trappable", 1) != 0
        r["commands"] = [d.firmware_commands[i] for i in raised.get(r["id"], []) if i in d.firmware_commands]
        r["commands"].sort(key=lambda c: c["position"] if c.get("position") is not None else 0)
        tid = r.get("escalates_to_error_id")
        r["escalates"] = by_id.get(tid) if r["warning"] and tid else None
        out.append(r)
    key = lambda r: (r["number"] is None, r["number"] if r["number"] is not None else 0, r["message"].upper())
    errs = sorted((r for r in out if not r["warning"]), key=key)
    return {"errors": [r for r in errs if r["trappable"]], "notrap": [r for r in errs if not r["trappable"]],
            "warnings": sorted((r for r in out if r["warning"]), key=lambda r: r["message"].upper()),
            "n_errors": len(errs), "n_warnings": sum(1 for r in out if r["warning"]),
            "numbered": any(r["number"] is not None for r in errs)}


NOTE_SHARE = 0.25      # a note valid for more than this share of the rows goes out of the table (a rough estimate, not a threshold)
NOTE_LONG = 90        # a note longer than this (characters) goes under the table (rule M23)
NOTE_MIN_ROWS = 5      # below this number of rows the notes always stay in the table
COLOR_TABLE_MAX = 256  # more colours than this: the rule that makes them is shown, not the table
LUMA = (0.299, 0.587, 0.114)       # period coefficients (NTSC/PAL luma)


def note_plan(notes, columns=None, long_notes=False):
    """Where the notes of a table go. notes: one text (or None) per row.
    Returns (cells, footnotes, header_refs, table_note):
    cells[i] = {"text": text or None, "refs": [numbers]}; footnotes = [(number, text)];
    header_refs = {column label: [numbers]}; table_note = the one text that every row has (or None).
    - a sentence that every row has goes to the header of a column (columns = {label: words that name it});
    - with fewer than NOTE_MIN_ROWS rows the notes stay in the table;
    - otherwise a note that more than NOTE_SHARE of the rows share goes out of the table and the rows quote its number."""
    n = len(notes)
    foot, header = [], {}

    def number(text):
        for k, t in foot:
            if t == text:
                return k
        foot.append((len(foot) + 1, text))
        return len(foot)

    texts = [x or None for x in notes]
    table_note = None
    if n >= 2 and all(texts) and len(set(texts)) == 1:
        table_note = texts[0]
        texts = [None] * n
    elif columns and n >= 2 and all(texts):
        parts = [re.split(r"(?<=[.;])\s+", t.strip()) for t in texts]
        common = [x for x in parts[0] if all(x in q for q in parts)]
        for x in common:
            label = next((l for l, words in columns.items() if any(w in x.lower() for w in words)), None) or list(columns)[0]
            header.setdefault(label, []).append(number(x))
        texts = [" ".join(x for x in q if x not in common) or None for q in parts]
    cells = [{"text": t, "refs": []} for t in texts]
    if n >= NOTE_MIN_ROWS:
        counts = Counter(t for t in texts if t)
        for text, cnt in counts.items():
            if cnt >= 2 and cnt > NOTE_SHARE * n:
                k = number(text)
                for c in cells:
                    if c["text"] == text:
                        c["text"], c["refs"] = None, [k]
    if long_notes and n >= 2:                   # a long note spoils the table: it goes under it and the row quotes its number
        for c in cells:
            if c["text"] and len(c["text"]) > NOTE_LONG:
                c["refs"] = c["refs"] + [number(c["text"])]
                c["text"] = None
    return cells, foot, header, table_note


def luminance(rgb):
    if not rgb or not re.match(r"^#[0-9A-Fa-f]{6}$", rgb):
        return None
    r, g, b = (int(rgb[i:i + 2], 16) for i in (1, 3, 5))
    return round(100 * (LUMA[0] * r + LUMA[1] * g + LUMA[2] * b) / 255)


def ev_summary(pairs):
    """Rule A68: the summary line of a large table: how many rows have each evidence (M, T, I) and how many are verified.
    pairs = (evidence, verified) of the rows that are entered; None when there is no row."""
    pairs = list(pairs)
    if not pairs:
        return None
    cnt = {k: sum(1 for e, v in pairs if (e or "")[:1] == k) for k in "MTI"}
    ver = sum(1 for e, v in pairs if v)
    return {"letters": [(k, cnt[k]) for k in "MTI" if cnt[k]], "verified": ver, "total": len(pairs), "pct": round(100 * ver / len(pairs))}


def clean_selector(sel):
    """The statement of a palette as shown: what comes before the first ';' (the video chip bits that follow are not shown)."""
    return (sel or "").split(";")[0].strip()


def tone_label(name):
    """Label of a cell of a colour or palette grid: the tone of 'White tone 100 %' is '100 %'; a hardware colour keeps its name."""
    return name.split(" tone ", 1)[1] if " tone " in name else name


def cell_popup(fields):
    """Data of the popup of a cell (rule A66): the fields with a value; 0 is a value (colour code 0, index 0)."""
    return {k: v for k, v in fields.items() if v is not None and v != "" and v != []}


def color_context(d, m):
    """Colour grids (one per group: 8 colours in a row, rule A66), the colour spaces and the rules for the large ones."""
    colors = d.colors[m["id"]]
    spaces = []
    try:
        spaces = d.q("SELECT * FROM color_space WHERE machine_id = ? ORDER BY id", m["id"])
    except sqlite3.OperationalError:          # database without colour spaces
        pass
    pal_colors = {}          # palette id -> [selector, colours that it uses]: the statement that selects a tone group
    try:
        for r in d.q("SELECT p.id, p.selector, e.color_id FROM palette p JOIN palette_entry e ON e.palette_id = p.id WHERE p.machine_id = ?", m["id"]):
            pal_colors.setdefault(r["id"], [r["selector"], set()])[1].add(r["color_id"])
    except sqlite3.OperationalError:          # database without palettes
        pass
    groups = {}
    for c in colors:
        groups.setdefault(c.get("group_name"), []).append(c)
    tables = []
    for name, rows in groups.items():
        if len(rows) > COLOR_TABLE_MAX:
            continue
        cells, foot, header, table_note = note_plan([r["notes"] for r in rows],
                                                    {"Colour": ("colour", "color", "hardware"), "RGB": ("rgb", "channel", "emulator")})
        tone = bool(name and " tones " in name)       # tone groups: the first column is the number of the tone in the group (1..n)
        ids = {r["id"] for r in rows}
        sels = {clean_selector(sel) for sel, used in pal_colors.values() if used and used <= ids}
        cond = sels.pop() if tone and len(sels) == 1 else None
        grid = []
        for r in rows:
            ev = (r.get("evidence") or "")[:1] or None
            grid.append({"c": r, "label": tone_label(r["name"]),
                         "cp": cell_popup({"n": r["name"], "c": r["code"], "rgb": r["rgb"], "dv": 1 if r["rgb_source"] == "DERIVED" else None,
                                           "l": luminance(r["rgb"]), "g": name, "cd": cond, "nt": r["notes"], "e": ev,
                                           "f": 1 if r.get("verified") else None, "src": d.fact_marks([("color", r["id"])])})})
        tables.append({"name": name, "tone": tone, "cond": cond, "grid": grid,
                       "rows": [{"c": r, "lum": luminance(r["rgb"]), "note": cells[i], "no": i + 1} for i, r in enumerate(rows)],
                       "foot": foot, "header": header, "table_note": table_note,
                       "derived": any(r["rgb_source"] == "DERIVED" for r in rows)})
    large = [s for s in spaces if s["colors"] and s["colors"] > COLOR_TABLE_MAX]
    return {"tables": tables, "spaces": spaces, "large": large}


def palette_context(d, m):
    """Palettes (rule A66): the output and the keyboard-echo palettes of the same selector in one row of cells; other palettes one by one."""
    try:
        plist = [d.fs_over("palette", r) for r in d.q("SELECT * FROM palette WHERE machine_id = ? ORDER BY id", m["id"])]
    except sqlite3.OperationalError:          # database without palettes
        return {"paired": None, "singles": []}
    ents = {p["id"]: d.q("SELECT e.*, c.name AS color_name, c.rgb, c.code AS color_code FROM palette_entry e JOIN color c ON c.id = e.color_id "
                         "WHERE e.palette_id = ? ORDER BY e.idx", p["id"]) for p in plist}
    # the table that lists the values of a statement's parameter (SCREEN: the background) belongs to that entry
    backgrounds = {p["background_color_id"] for p in plist if p["background_color_id"]}
    hidden = {p["id"] for p in plist if p["context"] is None and backgrounds
              and backgrounds <= {e["color_id"] for e in ents[p["id"]]} and p["background_color_id"] is None
              and p["base_palette_id"] is None}
    variants = defaultdict(list)
    for p in plist:
        if p["base_palette_id"]:
            variants[p["base_palette_id"]].append(p)
    attr = {a["id"]: a for a in d.attributes[m["id"]]}
    colour_name = {c["id"]: c["name"] for c in d.colors[m["id"]]}

    def cells_of(p, label, cond, half, lo=None, family=None):
        """The cells of one palette: a popup with the colour, the index, the statement and the evidence of the palette."""
        out = []
        srcs = d.fact_marks([("palette", p["id"])])
        for pos, e in enumerate(ents[p["id"]]):
            out.append({"idx": e["idx"], "label": tone_label(e["color_name"]),
                        "cp": cell_popup({"n": e["color_name"], "c": e["color_code"], "rgb": e["rgb"], "i": e["idx"], "h": half,
                                          "p": label, "cd": cond, "sel": ("%s %d" % (family, lo + pos)) if lo is not None else None,
                                          "rl": e["role"], "ae": e["attribute_effect"], "nt": e["notes"],
                                          "e": (e.get("evidence") or p.get("evidence") or "")[:1] or None,
                                          "f": 1 if (e.get("verified") if e.get("evidence") else p.get("verified")) else None, "src": srcs})})
        return out
    pairs = {}
    singles = []
    for p in plist:
        if p["id"] in hidden or p["base_palette_id"]:
            continue
        if p["context"] in ("OUTPUT", "KEYBOARD_ECHO"):
            pairs.setdefault((p["selector"], p["background_color_id"]), {})[p["context"]] = p
        else:
            vs = [{"attr": attr.get(v["attribute_id"]), "p": v, "e": {e["idx"]: e for e in ents[v["id"]]},
                   "cells": cells_of(v, v["name"], None, None)} for v in variants[p["id"]]]
            singles.append({"p": p, "entries": ents[p["id"]], "variants": vs, "cells": cells_of(p, clean_selector(p["selector"]) or p["name"], None, None),
                            "source": d.sources.get(p["source_id"]), "entry": d.entries.get(p["entry_id"])})
    rows = []
    for (selector, bg), pair in pairs.items():
        label = clean_selector(selector)
        first = min(x["id"] for x in pair.values())
        mt = re.match(r"^(\w+) \((\d+)-(\d+)\)", label)
        lo, family = (int(mt.group(2)), mt.group(1)) if mt else (None, None)
        cond = ("%s background" % colour_name[bg]) if bg in colour_name else None
        out = pair.get("OUTPUT")
        echo = pair.get("KEYBOARD_ECHO")
        rows.append({"first": first, "label": label or "?", "cond": cond, "range": bool(mt),
                     "out": cells_of(out, label, cond, "Computer output", lo, family) if out else [],
                     "echo": cells_of(echo, label, cond, "Keyboard echo", lo, family) if echo else [],
                     "notes": " ".join(dict.fromkeys(x["notes"] for x in pair.values() if x["notes"])) or None,
                     "evidence": [x["evidence"] for x in pair.values() if x["evidence"]]})
    order = {}
    for r in sorted(rows, key=lambda r: r["first"]):          # the families in the order of the data, inside a family by the numbers of the statement
        order.setdefault(r["label"].split(" ")[0], len(order))
    rows.sort(key=lambda r: (order[r["label"].split(" ")[0]], tuple(int(x) for x in re.findall(r"\d+", r["label"])), r["first"]))
    paired = None
    if rows:
        cells, foot, header, table_note = note_plan([r["notes"] for r in rows], long_notes=True)
        for r, c in zip(rows, cells):
            r["note"] = c
        paired = {"rows": rows, "foot": foot, "table_note": table_note,
                  "width": max(len(r["out"]) for r in rows) if any(r["out"] for r in rows) else 0,
                  "echo_width": max(len(r["echo"]) for r in rows) if any(r["echo"] for r in rows) else 0,
                  "ranges": any(r["range"] for r in rows)}
        first = max(rows, key=lambda r: len(r["out"]) + len(r["echo"]))
        paired["head_out"] = [c["idx"] for c in first["out"]]
        paired["head_echo"] = [c["idx"] for c in first["echo"]]
    return {"paired": paired, "singles": singles}


VIA_RANK = {"CARD": 0, "CALL_SELECT": 1, "CALL": 2}
CALL_ADDRESS = re.compile(r"@([0-9A-Fa-f]+)")


def access_key(a):
    """Order of the accesses to a firmware: CARD by number, then CALL with a select code by code, then CALL by address."""
    if a["via"] == "CALL":
        mt = CALL_ADDRESS.search(a["syntax"])
        return (VIA_RANK["CALL"], int(mt.group(1), 16) if mt else 0)
    return (VIA_RANK[a["via"]], a["parameter"] if a["parameter"] is not None else -1)


def order_by_access(commands, accesses):
    """Commands of a firmware that has access modes: the Syntax column lists every way to run the command (CARD, CALL with a
    select code, CALL by address); the commands go first the ones reached with CARD (by number), then the ones reached with a
    select code and not with CARD (by code), last the ones reached only with CALL by address (by address)."""
    runs = defaultdict(list)
    for a in accesses:
        if a["outcome"] == "RUNS":
            runs[a["firmware_command_id"]].append(a)
    if not runs:
        return commands
    keyed = []
    for pos, c in enumerate(commands):
        acc = sorted(runs.get(c["id"], []), key=access_key)
        if acc:
            c["syntaxes"] = [a["syntax"] for a in acc]
            keyed.append((VIA_RANK[acc[0]["via"]], access_key(acc[0])[1], pos, c))
        else:
            keyed.append((3, 0, pos, c))
    return [x[3] for x in sorted(keyed, key=lambda x: x[:3])]


def no_run_accesses(accesses):
    """Calls that run no command (error, no routine, unknown) as rows of the Commands table: the name is what happens
    (Not assigned, Error, Not known), the description says what the computer answers and why."""
    rows = []
    for a in sorted((x for x in accesses if x["outcome"] != "RUNS"), key=access_key):
        note = lead_rest(a["notes"])[0] if a["notes"] else ""
        if a["outcome"] == "ERROR":
            name = "Error"
            text = ("{{%s}}. " % a["message"] if a["message"] else "") + note
        elif a["outcome"] == "NOT_ASSIGNED":
            name, text = "Not assigned", note
        else:
            name, text = "Not known", note
        if text and not text.rstrip().endswith((".", "!", "?")):
            text = text.rstrip() + "."
        rows.append({"name": name, "syntaxes": [a["syntax"]], "lead": text.strip() or None})
    return rows


ROM_RANGE = re.compile(r"^(\$[0-9A-Fa-f]{2,6}\s*-\s*\$[0-9A-Fa-f]{2,6})(?:\s*\((.*)\))?$")


def rom_rows(text, name=None):
    """The ROM range of a firmware, which may be made of several blocks, as rows (range, content). The table is
    never empty and the content is never blank: a block without a stated content holds the firmware itself."""
    rows = []
    for part in [x.strip() for x in re.split(r",\s*(?![^()]*\))", text or "") if x.strip()]:
        mt = ROM_RANGE.match(part)
        rows.append((mt.group(1), mt.group(2) or "") if mt else (part, ""))
    if not rows:
        rows = [("not recorded", "")]
    return [(rng, what or name or "") for rng, what in rows]


# Block of the ids of the sources of a system: the column source_block of the machine or dialect row, else the block of its id.


def block_of(code, ident, row=None):
    """Block of the ids of the sources a system cites: the column source_block of its row (machine, dialect) when it is filled; else the
    block of its own id."""
    if row is not None and row.get("source_block") is not None:
        return row["source_block"]
    return ident // 100000 * 100000


def ref_base(d, ctx):
    """First id of the block of ids of the sources of the system that a page is about (see REFS); None when it is about none."""
    if isinstance(ctx.get("dia"), dict):                                      # dialect and diagnostics pages
        return block_of(ctx["dia"]["code"], ctx["dia"]["id"], ctx["dia"])
    if isinstance(ctx.get("m"), dict) and ctx.get("sections") is not None:     # machine page
        m = ctx["m"]
        if m.get("source_block") is not None:
            return block_of(m["code"], m["id"], m)
        ids = [x["d"] for x in ctx.get("dialects", []) if isinstance(x, dict) and "d" in x]
        return block_of(ids[0]["code"], ids[0]["id"], ids[0]) if ids else block_of(m["code"], m["id"], m)
    if isinstance(ctx.get("e"), dict) and "forms" in ctx:                     # entry page
        ids = d.entry_dialects.get(ctx["e"]["id"]) or []
        if ids:
            return block_of(d.dialects[ids[0]]["code"], ids[0], d.dialects[ids[0]])
        for did, stack in d.stacks.items():          # an entry that no dialect uses: the dialect of its layer
            if any(x["layer_id"] == ctx["e"]["layer_id"] for x in stack):
                return block_of(d.dialects[did]["code"], did, d.dialects[did])
    if isinstance(ctx.get("k"), dict) and ctx["k"].get("layer_id") is not None:   # keyword page: the dialect of its layer
        for did, stack in d.stacks.items():
            if any(x["layer_id"] == ctx["k"]["layer_id"] for x in stack):
                return block_of(d.dialects[did]["code"], did, d.dialects[did])
    return None


def rom_from_layout(d, firmware):
    """Rows (range, content) of the ROM areas of a firmware (table firmware_rom_area, ordered by position); the file offsets, when
    the area has them, go with the content. A database without the table, or a firmware without areas, gives no rows."""
    if not firmware:
        return []
    try:
        areas = d.q("SELECT * FROM firmware_rom_area WHERE firmware_id = ? ORDER BY position", firmware["id"])
    except sqlite3.OperationalError:
        return []
    rows = []
    for a in areas:
        what = a["contents"] or ""
        if a["file_offsets"]:
            what += " (file offsets %s)" % a["file_offsets"]
        rows.append((a["cpu_address"], what))
    return rows


MODULE_ORDER = {"EXPANSION_UNIT": 0, "CARD": 1, "CARTRIDGE": 2, "ROM_REPLACEMENT": 3, "EXTERNAL_DEVICE": 4, "ROM": 5}
VIDEO_TEXT = {"NONE": "no video output", "TELEPRINTER": "printing terminal (teleprinter)",
              "TERMINAL_BW": "black-and-white screen", "TERMINAL_COLOR": "colour screen"}
PROVIDED_TEXT = {"NATIVE": "built in", "EXPANSION": "on an expansion card or a separate terminal"}
SOUND_TEXT = {"NONE": "none", "NATIVE": "built in", "EXPANSION": "on an expansion card"}
PERIPHERAL_TEXT = {"CASSETTE": "Cassette interface", "DISK": "Disk drive", "PRINTER": "Printer"}


def natural_key(text):
    """Order of names with numbers: versions go 1.0, 1.1, 2.0, 10.0 (site rule M14)."""
    return [(0, int(x), "") if x.isdigit() else (1, 0, x.lower()) for x in re.findall(r"\d+|\D+", text or "")]


def machine_sections(d, m, dialects):
    """The firmware sections of the machine page: the system firmware, then the modules (units and cards
    in slot order) with their firmware or the layer of their dialect. Returns the list of sections."""
    mid = m["id"]
    sections = []
    system_order = {"MONITOR": 0, "OPERATING_SYSTEM": 1, "LOADER": 2}
    rows = []
    try:
        rows = d.q("SELECT * FROM v_machine_module WHERE machine_id = ?", mid)
    except sqlite3.OperationalError:          # database without hardware modules
        pass
    # a module of kind ROM is the ROM that several machines carry unchanged (Apple-1 and Replica 1): its firmware is the
    # system firmware of each machine that has it, not a module section
    rom_modules = {r["hardware_module_id"] for r in rows if r["module_kind"] == "ROM"}
    for f in sorted(d.firmwares.values(), key=lambda f: (system_order.get(f["kind"], 3), natural_key(f["name"]), f["code"])):
        if (f["machine_id"] == mid and f.get("hardware_module_id") is None) or \
                (f.get("hardware_module_id") in rom_modules and f.get("machine_id") is None):
            sections.append(("system", f, None))
    rows = [r for r in rows if r["module_kind"] != "ROM"]
    mods = {}
    for r in rows:
        x = mods.setdefault(r["hardware_module_id"], dict(r))
        if x.get("layer_id") is None and r["layer_id"] is not None:
            x["layer_id"], x["layer_code"] = r["layer_id"], r["layer_code"]
        if x.get("firmware_id") is None and r["firmware_id"] is not None:
            x["firmware_id"], x["firmware_code"] = r["firmware_id"], r["firmware_code"]
        x.setdefault("firmware_ids", [])
        if r["firmware_id"] is not None and r["firmware_id"] not in x["firmware_ids"]:
            x["firmware_ids"].append(r["firmware_id"])
    hm = {}
    try:
        hm = {r["id"]: r for r in d.q("SELECT * FROM hardware_module")}
    except sqlite3.OperationalError:
        pass
    for r in sorted(mods.values(), key=lambda r: (MODULE_ORDER.get(r["module_kind"], 9), r["hardware_id"] is None,
                                                  r["hardware_id"] or 0, r["slot"] or "", r["module_name"])):
        if r["layer_id"] is None and r["firmware_id"] is None and r["module_kind"] not in ("EXPANSION_UNIT", "CARD", "CARTRIDGE", "ROM_REPLACEMENT"):
            continue
        # a module may have several firmware (the printer card: parallel, serial, F&M): one section for each, the first one
        # carries the module's description and layer
        for n, fid in enumerate(sorted(r["firmware_ids"], key=lambda i: (natural_key(d.firmwares[i]["name"]), i)) or [None]):
            sections.append(("module", d.firmwares.get(fid), dict(r, module=hm.get(r["hardware_module_id"]) if n == 0 else None,
                                                                  layer_id=r["layer_id"] if n == 0 else None, module_layer_id=r["layer_id"],
                                                                  firmware_id=fid, extra=n > 0, several=len(r["firmware_ids"]) > 1)))
    out = []
    ids = {}
    for kind, f, r in sections:
        if r:
            ids.setdefault(r["hardware_module_id"], "fw-" + f["code"] if f else "module-" + r["module_code"])
    for kind, f, r in sections:
        sec = {"kind": kind, "f": f, "r": r}
        if r:
            sec["id"] = ("fw-" + f["code"]) if r.get("extra") else ids[r["hardware_module_id"]]
            if r.get("several") and f:
                sec["title"] = f["name"] if f["name"].lower().startswith(r["module_name"].lower()) else "%s – %s" % (r["module_name"], f["name"])
            else:
                sec["title"] = r["module_name"]
            where = []
            if r["connects_to_name"]:
                where.append(("Slot %s of " % r["slot"] if r["slot"] else "A slot of " if r["connection"] == "SLOT" else "") + r["connects_to_name"])
            elif r["port"]:
                where.append(r["port"])
            sec["where"] = where[0] if where else None
            sec["label"] = (r["module_kind"].lower().replace("_", " ")) + (" · firmware" if f else "")
            sec["host_id"] = ids.get(r["connects_to_id"])
            sec["host_name"] = r["connects_to_name"] or ("%s (%s)" % (m["name"], r["port"]) if r["port"] else None)
            mod = r.get("module")
            sec["module_description"] = mod["description"] if mod else None
            sec["module_notes"] = mod["notes"] if mod else None
            lid = r["layer_id"]
            layer = d.layers.get(lid) if lid else None
            sec["layer"] = layer
            lid_rel = r.get("module_layer_id") or lid          # Requires and Enables are those of the module's layer, for each of its firmware
            sec["requires"] = []
            if lid_rel:
                for rel in d.q("SELECT * FROM layer_relation WHERE layer_id = ? AND kind = 'REQUIRES'", lid_rel):
                    o = d.layers.get(rel["other_layer_id"])
                    sec["requires"].append((o["name"] if o else "?", ids.get(o["hardware_module_id"]) if o and o.get("hardware_module_id") else None))
            my_dialects = {x["d"]["id"] for x in dialects}
            sec["dialects"] = [d.dialects[did] for did in d.dialects if lid_rel and did in my_dialects
                               and any(l["layer_id"] == lid_rel for l in d.stacks[did])]
        else:
            sec["id"] = "fw-" + f["code"]
            sec["title"] = f["name"]
            sec["where"] = None
            sec["label"] = f["kind"].lower().replace("_", " ")
            sec["layer"], sec["requires"], sec["dialects"] = None, [], []
            sec["module_description"] = sec["module_notes"] = None
            sec["host_id"] = sec["host_name"] = None
        fx = firmware_context(d, f, m) if f else None
        sec["fx"] = fx
        sec["fw_kind"] = f["kind"] if f else ""
        sec["text"] = "\n\n".join(x for x in ((f["description"] if f else None), sec["module_description"], sec["module_notes"],
                                              (f["notes"] if f else None)) if x and x.strip()) or None
        sec["rom"] = rom_rows(f["rom_range"], f["name"]) if f else []
        commands = []
        show_actions = False
        if fx:
            for c in fx["commands"]:
                commands.append({"id": c["c"]["id"], "name": c["c"]["name"], "syntax": c["c"]["syntax"], "syntaxes": [c["c"]["syntax"]], "tree": c["tree"], "notes": c["notes"],
                                 "matches": c["matches"], "description": c["c"]["description"], "source": c["source"],
                                 "page": c["c"]["page"], "actions": c["actions"], "evidence": c["c"]["evidence"],
                                 "lead": lead_rest(c["c"]["description"])[0], "rest": lead_rest(c["c"]["description"])[1],
                                 "entry": d.entries.get(c["c"].get("entry_id"))})       # entry_id: column of recent databases
            commands = order_by_access(commands, d.fw_access.get(f["id"], []))
            fx["no_run"] = no_run_accesses(d.fw_access.get(f["id"], []))
            show_actions = f["kind"] != "MONITOR" and any(c["actions"] for c in commands)
        elif sec.get("layer"):
            for e in d.entries.values():
                if e["layer_id"] != sec["layer"]["id"] or e.get("operation") == "REMOVE":
                    continue
                for fm in d.entry_forms[e["id"]]:
                    commands.append({"name": fm["title"] or e["name"], "syntax": fm["original_syntax"], "syntaxes": [fm["original_syntax"]], "tree": None, "notes": [],
                                     "matches": None, "description": fm["description"], "source": d.sources.get(fm["source_id"]),
                                     "page": fm["page"], "evidence": fm["evidence"], "entry": e,
                                     "lead": lead_rest(fm["description"])[0], "rest": lead_rest(fm["description"])[1],
                                     "actions": [(d.actions[x["action_id"]], x) for x in d.form_actions[fm["id"]]]})
            show_actions = any(c["actions"] for c in commands)
        sec["commands"], sec["show_actions"] = commands, show_actions
        sec["fw_errors"] = firmware_errors(d, f) if f else None
        sec["rom"] = rom_from_layout(d, f) or sec["rom"] or rom_rows(None, sec["title"])
        sec["tables"] = []
        out.append(sec)
    return out


def machine_basic_info(d, m, section_ids):
    video = None
    if m.get("video_kind"):
        video = VIDEO_TEXT[m["video_kind"]]
        if m.get("video_kind") != "NONE":
            if m.get("video_graphics"):
                video += ", " + ("with graphics" if m["video_graphics"] == "GRAPHICS" else "text only")
            if m.get("video_provided"):
                video += "; " + PROVIDED_TEXT[m["video_provided"]]
        video = video[0].upper() + video[1:]
    sound = SOUND_TEXT.get(m.get("sound_kind"))
    peripherals = []
    try:
        for p in d.q("SELECT * FROM machine_peripheral WHERE machine_id = ? ORDER BY id", m["id"]):
            peripherals.append({"name": p["name"] or PERIPHERAL_TEXT.get(p["kind"], p["kind"].title()),
                                "provided": PROVIDED_TEXT[p["provided"]].split(" on ")[0] if p["provided"] == "NATIVE" else "on an expansion card",
                                "notes": p["notes"], "section": section_ids.get(p["hardware_module_id"]),
                                "evidence": p.get("evidence"), "verified": p.get("verified")})
    except sqlite3.OperationalError:          # database without peripherals
        pass
    return {"video": video, "sound": sound[0].upper() + sound[1:] if sound else None, "peripherals": peripherals}


def machine_context(d, m):
    dialects = [{"d": d.dialects[r["dialect_id"]], "r": r,
                 "n_entries": len(d.dialect_entries[r["dialect_id"]])}
                for r in d.machine_dialect if r["machine_id"] == m["id"]]
    dialects.sort(key=lambda x: (-x["r"]["is_default"], x["d"]["name"].lower(), natural_key(x["d"]["version"] or "")))
    sections = machine_sections(d, m, dialects)
    section_ids = {}
    for x in sections:
        if x["r"]:
            section_ids.setdefault(x["r"]["hardware_module_id"], x["id"])
    return {"m": m, "dialects": dialects, "sections": sections, "info": machine_basic_info(d, m, section_ids),
            "colors": color_context(d, m), "palettes": palette_context(d, m)}


def machine_diagnostics(d, m):
    """What the machine page does not show: Unicode coverage, state of the hardware tables, one-off tables, colour attributes."""
    unicode_coverage = []
    try:
        unicode_coverage = d.q("SELECT cv.*, c.language FROM v_glyph_unicode_coverage cv JOIN charset c ON c.id = cv.charset_id "
                               "WHERE c.machine_id = ? AND cv.glyphs > 0 ORDER BY c.id", m["id"])
    except sqlite3.OperationalError:          # database without the coverage view
        pass
    return {"m": m, "unicode_coverage": unicode_coverage,
            "tables": [t for t in d.table_states([], [m["id"]]) if t["k"]["scope"] == "MACHINE"],
            "attributes": d.attributes[m["id"]]}


def actions_context(d):
    dialects = list(d.dialects.values())
    groups = []
    for g in list(d.groups.values()) + [None]:
        rows = []
        for a in d.actions.values():
            if (a["group_id"] if g else None) != (g["id"] if g else None):
                continue
            if g is None and a["group_id"] in d.groups:
                continue
            cells = defaultdict(list)
            for r in d.cover_by_action[a["id"]]:
                cells[r["dialect_id"]].append(d.cover_item(r))
            for items in cells.values():
                items.sort(key=lambda q: COVER_ORDER[q["kind"]])
            if not cells:
                continue          # action that no dialect implements: not shown
            rows.append({"a": a, "cells": [cells.get(x["id"], []) for x in dialects],
                         "dialects": sorted(cells)})
        if rows:
            groups.append((g, rows))
    return {"dialects": dialects, "groups": groups}


def translator_data(d):
    """Compact data for translator.js."""
    forms = {}
    for f in d.forms.values():
        if not d.entry_dialects[f["entry_id"]]:
            continue
        raw, _, _ = d.form_syntax(f["id"])
        forms[f["id"]] = {
            "e": f["entry_id"], "t": f["title"],
            "s": str(syntax_html(raw)) if raw else None,
            "o": f["original_syntax"],
            "a": [[x["action_id"], x["coverage"], x["notes"]] for x in d.form_actions[f["id"]]
                  if d.actions[x["action_id"]]["code"] != "SYS_NO_EFFECT"],
        }
    entries = {e["id"]: {"n": e["name"], "c": d.categories[e["category_id"]]["name"], "u": entry_url(e),
                         "f": [f["id"] for f in d.entry_forms[e["id"]] if f["id"] in forms]}
               for e in d.entries.values() if d.entry_dialects[e["id"]]}
    # procedures and firmware commands that carry out each action, by dialect
    cover = defaultdict(list)
    for r in d.cover:
        if r["kind"] == "ENTRY":
            continue
        c = d.cover_item(r)
        item = {"d": r["dialect_id"], "c": r["coverage"], "x": r["notes"],
                "m": c["machine"]["name"] if c["machine"] else None}
        if r["kind"] == "PROCEDURE":
            p = c["procedure"]
            item.update({"k": "P", "n": p["name"], "u": dialect_url(c["dialect"]) + "#procedures",
                         "v": p["verified"],
                         "desc": p["description"] if p["detail"] == "MENTION_ONLY" else None,
                         "st": [[s["kind"], s["text"], s["expected_result"]] for s in c["steps"]]})
        else:
            cmd = c["command"]
            item.update({"k": "F", "n": cmd["name"], "syn": cmd["syntax"], "fw": c["firmware"]["name"],
                         "ev": cmd["evidence"],
                         "u": machine_url(c["machine"]) + "#firmware" if c["machine"] else None})
        cover[r["action_id"]].append(item)
    return {
        "cover": cover,
        "dialects": [{"id": x["id"], "c": x["code"], "n": dialect_name(x),
                      "e": sorted((r["entry_id"] for r in d.dialect_entries[x["id"]]),
                                  key=lambda i: d.entries[i]["name"].upper())}
                     for x in d.dialects.values()],
        "entries": entries,
        "forms": forms,
        "actions": {a["id"]: {"c": a["code"], "n": a["name"], "fam": a.get("family")} for a in d.actions.values()},
        "ed": {e: d.entry_dialects[e] for e in entries},
    }


def search_index(d):
    items = []
    for e in d.entries.values():
        dial = [d.dialects[x]["code"] for x in d.entry_dialects[e["id"]]]
        if not dial:
            continue
        items.append({"t": e["name"], "k": d.categories[e["category_id"]]["name"],
                      "d": (e["description"] or "") + " — " + ", ".join(dial), "u": entry_url(e)})
    out = items
    out += [{"t": m["name"], "k": "Machine", "d": " ".join(filter(None, [m["manufacturer"], str(m["year"] or "")])),
             "u": machine_url(m)} for m in d.machines.values()]
    out += [{"t": dialect_name(x), "k": "Dialect", "d": x["code"], "u": dialect_url(x)}
            for x in d.dialects.values()]
    out += [{"t": a["code"], "k": "Action", "d": a["name"], "u": "actions.html#" + a["code"]}
            for a in d.actions.values()]
    seen = set()
    for r in d.cover:
        if r["kind"] == "PROCEDURE" and r["procedure_id"] not in seen:
            seen.add(r["procedure_id"])
            p = d.procedures[r["procedure_id"]]
            out.append({"t": p["name"], "k": "Procedure", "d": dialect_name(d.dialects[r["dialect_id"]]),
                        "u": dialect_url(d.dialects[r["dialect_id"]]) + "#procedures"})
    for c in d.firmware_commands.values():
        f = d.firmwares[c["firmware_id"]]
        m = d.machines.get(f["machine_id"])
        if m is None and f.get("hardware_module_id") is not None:      # firmware of a module only: any machine that has the module
            try:
                row = d.q("SELECT machine_id FROM machine_hardware_module WHERE hardware_module_id = ? ORDER BY machine_id LIMIT 1",
                          f["hardware_module_id"])
            except sqlite3.OperationalError:
                row = []
            m = d.machines.get(row[0]["machine_id"]) if row else None
        if m is None:
            continue
        out.append({"t": c["name"], "k": "Firmware command", "d": f"{c['syntax']} — {f['name']} ({m['name']})",
                    "u": machine_url(m) + "#firmware"})
    L = lineage_data(d)
    if L:
        out += [{"t": n["name"], "k": "Lineage", "d": n["family"]["name"] + (f" · {n['years']}" if n["years"] else ""),
                 "u": n["anchor"]} for n in L["nodes"].values()]
        out += [{"t": p["name"], "k": "Producer / developer", "d": f"{len(p['nodes'])} nodes", "u": p["url"]}
                for p in L["parties"].values() if p["nodes"]]
    # tokens: useful to recognize a byte in a tokenized listing
    for kid, toks in d.tokens.items():
        k = d.keywords[kid]
        dial = [x for x in d.dialects.values() if kid in
                d.active("v_dialect_keyword", "keyword_id", x["id"])]
        for t in toks:
            for x in dial:
                out.append({"t": "$" + t["hex_value"], "k": "Token",
                            "d": f"{k['text']}"
                                 + (f" ({t['context']})" if t.get("context") else "")
                                 + f" — {x['code']}"
                                 + (f" ({d.machines[t['machine_id']]['name']})" if t["machine_id"] else ""),
                            "u": (keyword_target(k, x)["url"] or dialect_url(x) + "#keywords")})
    return out


# ---------------------------------------------------------------------
# Lineage: the genealogy of the BASIC dialects (families, nodes, producers)
# ---------------------------------------------------------------------
LINEAGE_RELATION = {"INFLUENCE": ("influenced", "influenced by"),
                    "CONFORMS_TO": ("conforms to", "standard followed by"),
                    "COMPATIBLE": ("compatible with", "compatible with"),
                    "SAME_HARDWARE": ("same hardware as", "same hardware as"),
                    "HOMONYM": ("same name as", "same name as")}


def lineage_data(d):
    # None when the database has no lineage tables or they are empty
    try:
        families = d.q("SELECT * FROM lineage_family ORDER BY position, id")
        rows = d.q("SELECT * FROM lineage_node")
    except sqlite3.OperationalError:
        return None
    if not rows:
        return None
    fam = {f["id"]: f for f in families}
    for f in families:
        f["url"] = f"lineage/family-{slug(f['code'])}.html"
    sort_key = lambda n: (n["year_from"] if n["year_from"] is not None else 9999, n["name"].upper(), n["id"])

    nodes = {}
    for r in rows:
        f = fam[r["family_id"]]
        r.update({"family": f, "slug": slug(r["code"]), "parties": [], "reserves": [], "rel": []})
        r["anchor"] = f"{f['url']}#n-{r['slug']}"
        r["documented"] = r["dialect_id"] in d.dialects
        r["url"] = dialect_url(d.dialects[r["dialect_id"]]) if r["documented"] else r["anchor"]
        a, b = r["year_from"], r["year_to"]
        r["years"] = (r["year_text"] or (f"{a}–{b}" if a is not None and b is not None and a != b
                                         else str(a) if a is not None else f"until {b}" if b is not None else ""))
        nodes[r["id"]] = r

    parents = defaultdict(list)
    for e in d.q("SELECT * FROM lineage_edge ORDER BY child_id, parent_id"):
        parents[e["child_id"]].append(e)

    for r in d.q("SELECT * FROM lineage_relation ORDER BY id"):
        fwd, back = LINEAGE_RELATION[r["kind"]]
        nodes[r["node_a_id"]]["rel"].append({"label": fwd, "node": nodes[r["node_b_id"]], "status": r["status"]})
        nodes[r["node_b_id"]]["rel"].append({"label": back, "node": nodes[r["node_a_id"]], "status": r["status"]})

    parties = {p["id"]: dict(p, url=f"lineage/party-{slug(p['code'])}.html", nodes=[])
               for p in d.q("SELECT * FROM party ORDER BY name")}
    for r in d.q("SELECT * FROM lineage_node_party ORDER BY node_id, role DESC, position"):
        p, n = parties[r["party_id"]], nodes[r["node_id"]]
        n["parties"].append({"name": p["name"], "url": p["url"], "role": r["role"], "notes": r["notes"]})
        p["nodes"].append({"n": n, "role": r["role"]})
    for p in parties.values():
        p["nodes"].sort(key=lambda x: (x["role"], sort_key(x["n"])))

    reserves = d.q("SELECT * FROM lineage_reserve ORDER BY resolved, number")
    for r in reserves:
        r["nodes"] = [nodes[x["node_id"]] for x in d.q(
            "SELECT node_id FROM lineage_reserve_node WHERE reserve_id = ?", r["id"])]
        if not r["resolved"]:
            for n in r["nodes"]:
                n["reserves"].append(r)
    groups = d.q("SELECT * FROM lineage_group ORDER BY name")
    for g in groups:
        g["members"] = [dict(nodes[x["node_id"]], member_status=x["status"]) for x in d.q(
            "SELECT * FROM lineage_group_member WHERE group_id = ?", g["id"])]

    # one tree per family: each node under its first parent of the same family
    # (the others are listed as "also from")
    trees = {}
    for f in families:
        mine = sorted((n for n in nodes.values() if n["family_id"] == f["id"]), key=sort_key)
        ids = {n["id"] for n in mine}
        items = {}
        for n in mine:
            inside = sorted((e for e in parents[n["id"]] if e["parent_id"] in ids),
                            key=lambda e: sort_key(nodes[e["parent_id"]]))
            primary = inside[0] if inside else None
            items[n["id"]] = {"n": n, "edge": primary, "children": [],
                              "also": [dict(e, node=nodes[e["parent_id"]]) for e in parents[n["id"]] if e is not primary]}
        roots = []
        for n in mine:
            t = items[n["id"]]
            (items[t["edge"]["parent_id"]]["children"] if t["edge"] else roots).append(t)
        trees[f["id"]] = roots

    count = defaultdict(int)
    for n in nodes.values():
        f = fam[n["family_id"]]
        while f:
            count[f["id"]] += 1
            f = fam.get(f["parent_id"])
    by_parent = defaultdict(list)
    for f in families:
        by_parent[f["parent_id"]].append(dict(f, n_nodes=count[f["id"]]))
    stats = {"nodes": len(nodes), "documented": sum(1 for n in nodes.values() if n["documented"]),
             "VERIFIED": sum(1 for n in nodes.values() if n["status"] == "VERIFIED"),
             "UNVERIFIED": sum(1 for n in nodes.values() if n["status"] == "UNVERIFIED"),
             "DOUBT": sum(1 for n in nodes.values() if n["status"] == "DOUBT")}
    version_edges = [{"parent": nodes[e["parent_id"]], "child": nodes[e["child_id"]], "status": e["status"]}
                     for es in parents.values() for e in es if e["kind"] == "VERSION"]
    return {"families": families, "fam": fam, "nodes": nodes, "trees": trees, "parties": parties, "version_edges": version_edges,
            "reserves": reserves, "groups": groups, "by_parent": by_parent, "stats": stats}


def lineage_block(d, L, dialect_id):
    # ancestors and descendants of a documented dialect (view v_dialect_lineage)
    if not L:
        return None
    try:
        rows = d.q("SELECT * FROM v_dialect_lineage WHERE dialect_id = ?", dialect_id)
    except sqlite3.OperationalError:
        return None
    out = {"self": None, "ancestors": [], "descendants": []}
    for r in rows:
        item = {"node": L["nodes"][r["node_id"]], "depth": r["depth"], "status": r["status"]}
        if r["relation"] == "SELF":
            out["self"] = item["node"]
        else:
            out["ancestors" if r["relation"] == "ANCESTOR" else "descendants"].append(item)
    if not out["self"]:
        return None
    me = out["self"]["id"]
    sk = lambda n: (n["year_from"] if n["year_from"] is not None else 9999, n["name"].upper())
    out["predecessors"] = sorted((e["parent"] for e in L["version_edges"] if e["child"]["id"] == me), key=sk)
    out["successors"] = sorted((e["child"] for e in L["version_edges"] if e["parent"]["id"] == me), key=sk)
    out["ancestors"].sort(key=lambda x: (-x["depth"], x["node"]["name"].upper()))
    out["descendants"].sort(key=lambda x: (x["depth"], x["node"]["name"].upper()))
    return out


# Plural category names for the entry menu
PLURALS = {"Statement": "Statements", "Function": "Functions",
           "Operator": "Operators", "System variable": "System variables",
           "Reserved variable": "Reserved variables"}


def plural(name):
    return PLURALS.get(name, name)


def dialect_name(x):
    """Title of a dialect: the product (name) and the version with its diversifier; several dialects can share one name."""
    n, v = x["name"].lower(), (x["version"] or "").lower()
    repeated = not v or n.endswith(v) or n.endswith("(%s)" % v)      # old names that already end with the version
    return x["name"] + ("" if repeated else " " + x["version"])


# ---------------------------------------------------------------------
# Writing
# ---------------------------------------------------------------------
_PROGRESS = {}


def progress_result(d):
    """The counts of progress.py, computed once for the whole build (the Progress page and the Gaps pages)."""
    if "res" not in _PROGRESS:
        import progress
        _PROGRESS["res"] = progress.compute(d.conn)
    return _PROGRESS["res"]


def ready_lists(d, scope, code, page_url):
    """A77: the facts of a dialect or a machine that are ready for the verification of the user: [{area, n, items: [{label, url, src}], more}]."""
    areas = progress_result(d)["ready"].get((scope, code), {})
    out = []
    for area, (n, items) in sorted(areas.items()):
        rows = []
        for table, ident, eid in items:
            e = d.entries.get(eid) if eid is not None else None
            url = entry_url(e) if e and e.get("operation") != "REMOVE" else page_url
            row = d.conn.execute("SELECT * FROM %s WHERE rowid = ?" % table, (ident,)).fetchone()
            who = next((str(row[k]) for k in ("name", "code", "keyword", "symbol", "title", "label", "message", "number") if k in row.keys() and row[k] not in (None, "")), "#%s" % ident)
            label = table.replace("_", " ") + " " + who[:40] + (" · " + e["name"] if e and e["name"] != who else "")
            rows.append({"label": label, "url": url, "src": [m[0] for m in d.fact_marks([(table, ident)])][:3]})
        out.append({"area": area, "n": n, "items": rows, "more": n - len(rows)})
    return out


def above_lists(d, scope, code, page_url):
    """A78: the facts of a dialect or a machine whose evidence is above their ceiling: [{area, n, items: [{label, url, state, ceiling}], more}]."""
    areas = progress_result(d)["above"].get((scope, code), {})
    out = []
    for area, (n, items) in sorted(areas.items()):
        rows = []
        for table, ident, eid, state, ce in items:
            e = d.entries.get(eid) if eid is not None else None
            url = entry_url(e) if e and e.get("operation") != "REMOVE" else page_url
            row = d.conn.execute("SELECT * FROM %s WHERE rowid = ?" % table, (ident,)).fetchone()
            who = next((str(row[k]) for k in ("name", "code", "keyword", "symbol", "title", "label", "message", "number") if k in row.keys() and row[k] not in (None, "")), "#%s" % ident)
            label = table.replace("_", " ") + " " + who[:40] + (" \u00b7 " + e["name"] if e and e["name"] != who else "")
            rows.append({"label": label, "url": url, "state": state, "ceiling": ce})
        out.append({"area": area, "n": n, "items": rows, "more": n - len(rows)})
    return out


def progress_context(d):
    """A75: the Progress page. Counts of the facts by system (dialects and machines) and area, with the ceiling of each fact; the work queue
    (entries whose weakest fact is inferred); what was done (verified, history of the snapshots in history/progress_history.csv)."""
    res = progress_result(d)
    ORD = ("INFERRED", "MANUAL", "TESTED")

    def summarize(cn):
        t = sum(cn.values())
        r = {"n": t, "i": 0, "m": 0, "t": 0, "none": 0, "v": 0, "can_i": 0, "can_m": 0, "above": 0}
        for (st, v, ce), n in cn.items():
            r[{"INFERRED": "i", "MANUAL": "m", "TESTED": "t"}.get(st, "none")] += n
            if v:
                r["v"] += n
            if ce == "TESTED" and st == "INFERRED":
                r["can_i"] += n
            if ce == "TESTED" and st == "MANUAL":
                r["can_m"] += n
            if {"INFERRED": 0, "MANUAL": 1, "TESTED": 2}.get(st, -1) > {"INFERRED": 0, "MANUAL": 1, "TESTED": 2}[ce]:
                r["above"] += n
        w = lambda x: round(100.0 * x / t, 2) if t else 0
        r["wi"], r["wm"], r["wt"] = w(r["i"]), w(r["m"]), w(r["t"])
        r["wv"] = w(r["v"])
        return r

    def system(kind, code, name, url, areas):
        tot = Counter()
        rows = []
        for area, cn in sorted(areas.items()):
            tot.update(cn)
            a = summarize(cn)
            a["area"] = area
            rows.append(a)
        r = summarize(tot)
        r.update({"kind": kind, "code": code, "name": name, "url": url, "areas": rows})
        r["testable"] = r["can_i"] + r["can_m"] > 0 or r["t"] > 0
        return r

    layer_dialects = defaultdict(list)
    for x in d.conn.execute("SELECT dl.layer_id, dd.code FROM dialect_layer dl JOIN dialect dd ON dd.id = dl.dialect_id"):
        layer_dialects[x[0]].append(x[1])
    by_code = {x["code"]: x for x in d.dialects.values()}
    queue = defaultdict(list)
    for eid, st in res["entry_state"].items():
        e = d.entries.get(eid)
        if not e or st[0] != "INFERRED" or e.get("operation") == "REMOVE":          # an entry removed by a higher layer has no page
            continue
        for code in layer_dialects.get(e["layer_id"], []):
            queue[code].append(e)
    dialects = []
    for code, areas in res["dialect"].items():
        x = by_code.get(code)
        if not x:
            continue
        r = system("D", code, dialect_name(x), dialect_url(x), areas)
        es = sorted(queue.get(code, []), key=lambda e: e["name"])
        r["queue_n"] = len(es)
        r["queue"] = [{"name": e["name"], "url": entry_url(e)} for e in es[:25]]
        r["ready"] = ready_lists(d, "D", code, dialect_url(x))
        r["ready_n"] = sum(a["n"] for a in r["ready"])
        r["above_n"] = sum(v[0] for v in progress_result(d)["above"].get(("D", code), {}).values())
        r["entries"] = res["entries"].get(code, Counter())
        r["entries_n"] = sum(r["entries"].values())
        dialects.append(r)
    dialects.sort(key=lambda r: r["name"])
    by_mname = {m["name"]: m for m in d.machines.values()}
    machines = [system("M", n, n, machine_url(by_mname[n]), a) for n, a in res["machine"].items() if n in by_mname]
    for r in machines:
        r["ready"] = ready_lists(d, "M", r["code"], r["url"])
        r["ready_n"] = sum(a["n"] for a in r["ready"])
        r["above_n"] = sum(v[0] for v in progress_result(d)["above"].get(("M", r["code"]), {}).values())
    machines.sort(key=lambda r: r["name"])
    history = []
    hp = FOLDER / "history" / "progress_history.csv"
    if hp.exists():
        by_date = defaultdict(lambda: {"i": 0, "m": 0, "t": 0, "v": 0, "n": 0})
        with open(hp, newline="", encoding="utf-8") as fh:
            rd = csv.reader(fh)
            next(rd, None)
            for row in rd:
                if len(row) >= 8 and row[1] == "T":
                    h = by_date[row[0]]
                    n = int(row[7])
                    h[{"INFERRED": "i", "MANUAL": "m", "TESTED": "t"}.get(row[4], "n")] += n
                    if row[5] == "1":
                        h["v"] += n
        history = [dict(date=k, **v) for k, v in sorted(by_date.items())]
    total = summarize(res["total"])
    ent = res["entries"].get("*", Counter())
    entries = {"n": sum(ent.values()), "i": sum(n for k, n in ent.items() if k[0] == "INFERRED"), "m": sum(n for k, n in ent.items() if k[0] == "MANUAL"),
               "done": sum(n for k, n in ent.items() if k[0] == "TESTED" and k[1])}
    return {"total": total, "dialects": dialects, "machines": machines, "history": history, "entries": entries,
            "unattributed": sorted(res["unattributed"].items()), "unattributed_n": sum(res["unattributed"].values()),
            "unregistered": res["unregistered"], "means_missing": res["means_missing"]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("database", nargs="?", default=str(FOLDER / "basic2basic.db"))
    ap.add_argument("--output", default=str(FOLDER / "site"), help="site folder (it is rebuilt)")
    ap.add_argument("--no-snapshot", action="store_true", help="do not add today's snapshot to history/progress_history.csv")
    args = ap.parse_args()

    if not Path(args.database).exists():
        sys.exit(f"Database not found: {args.database}")
    d = SiteData(sqlite3.connect(args.database))
    _SITE["d"] = d
    # A75: every build of the real database adds the snapshot of the reliability counts (the history of the Progress page); a database that is
    # not the one of the project folder (a scratch build) writes nothing
    if not args.no_snapshot and Path(args.database).resolve() == (FOLDER / "basic2basic.db").resolve():
        try:
            import progress
            (FOLDER / "history").mkdir(exist_ok=True)
            res = progress.write_snapshot(sqlite3.connect(args.database), str(FOLDER / "history" / "progress_history.csv"))
            print("Progress snapshot: %d facts, %d not attributed to a dialect or machine" % (res["facts"], sum(res["unattributed"].values())))
        except Exception as exc:          # the snapshot never stops a build
            print("Warning: progress snapshot not written (%s)" % exc)

    env = Environment(loader=FileSystemLoader(FOLDER / "templates"),
                      autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)
    env.globals.update(entry_url=entry_url, dialect_url=dialect_url, machine_url=machine_url,
                       dialect_name=dialect_name, plural=plural, keyword_url=keyword_url, keyword_target=keyword_target, keyword_entries=lambda k: keyword_entries(d, k), keyword_uses=lambda k, dia: keyword_uses(d, k, dia),
                       diagnostics_url=diagnostics_url)
    # added to the addresses of CSS and JS (?v=...), so the browser loads them again after every build
    env.globals["asset_version"] = str(int(time.time()))
    L = lineage_data(d)
    env.globals["page_sources"] = lambda: sorted(((n, REFS["sources"][sid]) for sid, n in REFS["ranks"].items()
                                                      if source_block(sid) == REFS["base"]), key=lambda x: x[0])
    env.globals["has_lineage"] = bool(L)
    env.filters["md"] = md_block
    env.filters["readable"] = md_readable
    env.filters["compact"] = md_compact
    env.filters["slim"] = lambda d, keep=("c", "h", "pb", "attrs"): {k: v for k, v in d.items() if k in keep or (v not in ("", None, [], {}) )}
    env.filters["mdi"] = md_inline
    env.globals["source_mark"] = source_mark
    env.globals["fact_marks"] = d.fact_marks
    env.globals["fact_chips"] = lambda table, ident: Markup("".join(
        ' <span class="ref" tabindex="0" title="%s">[%s]</span>' % (escape(m[1]), escape(m[0])) for m in d.fact_marks([(table, ident)])))
    env.filters["mdm"] = md_of_machine
    env.filters["keycaps"] = key_caps
    env.filters["has_notes"] = lambda t: any(r["note"]["text"] or r["note"]["refs"] for r in t["rows"])
    if markdown_lib is None:
        print("Warning: the markdown library is missing (python -m pip install markdown): texts are shown as plain text.")
    env.filters["codepoint"] = lambda t: " ".join("U+%04X" % ord(c) for c in (t or ""))

    output = Path(args.output)
    if output.exists():
        generated = {"entries", "dialects", "machines", "lineage", "static"}      # what a build writes: an interrupted build leaves part of it
        leftovers = [x for x in output.iterdir() if x.name not in generated and x.suffix != ".html"]
        if not (output / "index.html").exists() and leftovers:
            sys.exit(f"{output} exists and does not look like a generated site: not deleting it.")
        shutil.rmtree(output)
    for sub in ("entries", "dialects", "machines") + (("lineage",) if L else ()):
        (output / sub).mkdir(parents=True)
    shutil.copytree(FOLDER / "static", output / "static")

    count = 0

    def write_page(path, template, **ctx):
        nonlocal count
        root = "../" * path.count("/")
        REFS["base"] = ref_base(d, ctx)
        REFS["root"] = root
        html = env.get_template(template).render(root=root, page=path, **ctx)
        html = re.sub(r'href="machine:([A-Za-z0-9_]+)(#[^"]*)?"', lambda mt: 'href="%smachines/%s.html%s"' % (root, mt.group(1), mt.group(2) or ""), html)
        REFS["base"] = None
        (output / path).write_text(html, encoding="utf-8")
        count += 1

    REFS["sources"] = d.sources
    by_block = defaultdict(list)
    for sid in sorted(d.sources):
        by_block[source_block(sid)].append(sid)
    REFS["ranks"] = {sid: n for ids in by_block.values() for n, sid in enumerate(ids, 1)}
    d.fs_apply_all()          # the source of a row: fact_source only
    for mm in sorted(d.machines.values(), key=lambda x: x["code"]):
        REFS["block_machine"].setdefault(block_of(mm["code"], mm["id"], mm), mm["code"])
    machines = [machine_context(d, m) for m in d.machines.values()]
    manufacturers = defaultdict(list)
    for m in machines:
        manufacturers[m["m"]["manufacturer"] or "Others"].append(m)
    write_page("index.html", "index.html", manufacturers=sorted(manufacturers.items()),
               dialects=[{"d": x, "n_entries": len(d.dialect_entries[x["id"]])} for x in d.dialects.values()],
               n_entries=len([e for e in d.entries.values() if d.entry_dialects[e["id"]]]), n_actions=len(d.actions))

    for ctx in machines:
        write_page(machine_url(ctx["m"]), "machine.html", **ctx)
    # previous/next navigation: in each dialect, entries follow the order of the
    # dialect page (by category; operators by class), each entry once
    nav = defaultdict(list)
    for x in d.dialects.values():
        ctx = dialect_context(d, x)
        diag = diagnostics_context(d, x)
        write_page(dialect_url(x), "dialect.html", diag_total=diag["total"],
                   lineage=lineage_block(d, L, x["id"]), **ctx)
        write_page(diagnostics_url(x), "diagnostics.html", **diag)
        order = []
        for c, rows, subgroups in ctx["by_category"]:
            items = [r["e"] for _, sg in subgroups for r in sg] if subgroups else [r["e"] for r in rows]
            order += [e for e in items if e not in order]
        for i, e in enumerate(order):
            nav[e["id"]].append({"dialect": x, "position": i + 1, "total": len(order),
                                 "prev": order[i - 1] if i > 0 else None,
                                 "next": order[i + 1] if i + 1 < len(order) else None})
    for e in d.entries.values():
        if e.get("operation") == "REMOVE":          # an entry removed by a higher layer has no page (no form, no description of its own)
            continue
        write_page(entry_url(e), "entry.html", nav=nav[e["id"]], nav_rows=nav_rows(nav[e["id"]]), **entry_context(d, e))
    write_page("actions.html", "actions.html", **actions_context(d))
    if L:
        write_page("lineage/index.html", "lineage_index.html", L=L)
        for f in L["families"]:
            write_page(f["url"], "lineage_family.html", L=L, f=f, roots=L["trees"][f["id"]],
                       children=L["by_parent"][f["id"]], parent=L["fam"].get(f["parent_id"]))
        write_page("lineage/parties.html", "lineage_parties.html", L=L,
                   parties=[p for p in L["parties"].values() if p["nodes"]])
        for p in L["parties"].values():
            if p["nodes"]:
                write_page(p["url"], "lineage_party.html", L=L, p=p)
    write_page("translator.html", "translator.html")
    write_page("reliability.html", "reliability.html", evidence_text=EVIDENCE_TEXT, genealogy_text=GENEALOGY_TEXT)
    write_page("progress.html", "progress.html", **progress_context(d))

    js = lambda name, var, obj: (output / "static" / name).write_text(
        f"window.{var} = " + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8")
    js("evidence_defs.js", "EVIDENCE", {k: [t, x] for k, t, x in EVIDENCE_TEXT + GENEALOGY_TEXT})
    js("search_index.js", "SEARCH_INDEX", search_index(d))
    js("translator_data.js", "TRANSLATOR_DATA", translator_data(d))

    print(f"Site built in {output}: {count} pages. Open {output / 'index.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
