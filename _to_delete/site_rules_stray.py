"""Checks of the rules in docs/STYLE_SITE.md on the generated site. Usage: python tests/site_rules.py [site_folder]
Prints only the violations (and "OK" when there are none). Every new rule of the style file gets a check here."""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"
SUBS = ["Description", "UI", "General syntax", "Commands"]
FAILS = []


def fail(rule, page, msg):
    FAILS.append("%s %s: %s" % (rule, page, msg))


class Details(HTMLParser):
    """Collects the <details> of a page: class, id, open, summary text, nesting, tables (header cells) and the text inside."""

    def __init__(self):
        super().__init__()
        self.stack, self.items, self.cur_table, self.in_summary, self.in_th = [], [], None, False, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "details":
            it = {"cls": a.get("class", ""), "id": a.get("id"), "open": "open" in a, "summary": "", "tables": [],
                  "text": "", "depth": len(self.stack), "parent": self.stack[-1] if self.stack else None, "children": []}
            if it["parent"] is not None:
                it["parent"]["children"].append(it)
            self.items.append(it)
            self.stack.append(it)
        elif tag == "summary":
            self.in_summary = True
        elif tag == "table" and self.stack:
            self.cur_table = {"head": [], "cls": a.get("class", "")}
            self.stack[-1]["tables"].append(self.cur_table)
        elif tag == "th" and self.cur_table is not None:
            self.in_th = True
            self.cur_table["head"].append("")
        if tag == "details" or tag in ("small",) and self.in_summary:
            pass

    def handle_endtag(self, tag):
        if tag == "details" and self.stack:
            self.stack.pop()
        elif tag == "summary":
            self.in_summary = False
        elif tag == "table":
            self.cur_table = None
        elif tag == "th":
            self.in_th = False

    def handle_data(self, data):
        if self.in_summary and self.stack:
            self.stack[-1]["summary"] += data
        elif self.in_th and self.cur_table is not None:
            self.cur_table["head"][-1] += data
        elif self.stack and data.strip():
            for it in self.stack:
                it["text"] += data


def parse(path):
    p = Details()
    p.feed(path.read_text(encoding="utf-8"))
    return p.items


def check_machine(path):
    name = path.name
    items = parse(path)
    secs = [i for i in items if "sec" in i["cls"].split() and i["depth"] == 0]
    ids = [s["id"] for s in secs]
    if not secs or secs[0]["id"] != "info" or not secs[0]["open"]:
        fail("M1", name, "BASIC information must be the first section and open")
    for i in items:
        if i["open"] and i["id"] != "info":
            fail("M1", name, "section '%s' is open at load" % (i["id"] or i["summary"].strip()))
    if ids[:2] != ["info", "dialects"]:
        fail("M1", name, "order must start with info, dialects (found %s)" % ids[:2])
    for s in secs:
        if not (s["id"] or "").startswith(("fw-", "module-")):
            continue
        subs = [re.sub(r"\s+", " ", c["summary"]).strip() for c in s["children"]]
        subs = [re.sub(r" \d+$", "", x) for x in subs]
        if subs[:1] != ["Description"] or subs[-1:] != ["Commands"] or [x for x in subs if x not in SUBS] or \
                subs != [x for x in SUBS if x in subs]:
            fail("M3", name, "%s: sub-sections %s, expected Description, [UI], [General syntax], Commands" % (s["id"], subs))
        has_cmds = any(c["tables"] for c in s["children"] if re.sub(r"\s+\d+$", "", c["summary"].strip()) == "Commands")
        if not has_cmds and ("UI" in subs or "General syntax" in subs):
            fail("M13", name, "%s has UI or General syntax but no commands: they are for a firmware with a pseudo-language" % s["id"])
        for c in s["children"]:
            label = re.sub(r"\s+\d+$", "", c["summary"].strip())
            if not c["text"].strip() and not c["tables"]:
                fail("M3", name, "%s/%s is empty: it must say None" % (s["id"], label))
            if label == "UI":
                for t in c["tables"]:
                    if [h.strip() for h in t["head"]] != ["Key", "Effect"]:
                        fail("M5", name, "%s UI has a table %s (only Key | Effect is allowed)" % (s["id"], t["head"]))
            if label == "Commands":
                for t in c["tables"]:
                    h = [x.strip() for x in t["head"]]
                    if h[:3] != ["Command", "Syntax", "Description"] or h[3:] not in ([], ["Action"]):
                        fail("M7", name, "%s Commands table has columns %s" % (s["id"], h))
    text = path.read_text(encoding="utf-8")
    n_desc = text.count("<summary>Description</summary>")
    n_rom = len(re.findall(r'<table class="small rom">', text))
    if n_desc != n_rom:
        fail("M4", name, "%d Description sections but %d ROM range tables" % (n_desc, n_rom))
    for tbl in re.findall(r'<table class="small rom">(.*?)</table>', text, re.S):
        if not re.search(r"<th>ROM range</th>\s*<th>Content</th>", tbl):
            fail("M4", name, "the ROM table must have the columns ROM range | Content")
        for rng, what in re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td></tr>", tbl, re.S):
            if not re.sub(r"<[^>]+>", "", what).strip():
                fail("M4", name, "ROM range %s has no content" % re.sub(r"<[^>]+>", "", rng))
    for ui in re.findall(r"<summary>UI</summary>(.*?)</details>", text, re.S):
        for key in re.findall(r"<tr><td>(.*?)</td><td>", ui, re.S):
            names = re.findall(r"<kbd[^>]*>(.*?)</kbd>", key)
            what = re.sub(r"<[^>]+>", "", re.search(r"<tr><td>%s</td><td>(.*?)</td></tr>" % re.escape(key), ui, re.S).group(1)).strip()
            for nm in names:
                if what.upper().startswith(nm.upper() + ":") or what.upper().startswith(nm.upper() + " ("):
                    fail("G9", name, "the effect repeats the key name '%s' that the Key column has" % nm)
            if not key.strip().startswith("<kbd"):
                fail("G7", name, "UI key not shown as a key cap: %s" % re.sub(r"<[^>]+>", "", key))
            if re.fullmatch(r"\s*(<code>)?\$[0-9A-Fa-f]{2}(</code>)?\s*", key):
                fail("M5", name, "UI key shown as a code (%s): use the key name" % re.sub(r"<[^>]+>", "", key))
    check_cards(name, text)
    for bad, rule in (("Commands and state", "M6"), ("<h4>State</h4>", "M6")):
        if bad in text:
            fail(rule, name, "'%s' is replaced by 'What the firmware remembers'" % bad)
    for code in re.findall(r"<code>([^<]*)</code>", "".join(re.findall(r"<h4>Special characters</h4>(.*?)</table>", text, re.S))):
        if " " in code.strip() and not re.fullmatch(r"\$[0-9A-Fa-f]+ \u2013 \$[0-9A-Fa-f]+", code.strip()):
            fail("M6", name, "Special characters: each character has its own mark, found '%s'" % code)
    for fw in re.findall(r"<!-- state-description-missing: (\w+) -->", text):
        fail("M12", name, "%s keeps state but has no firmware.state_description (the paragraph that says what it is for)" % fw)
    for bad, rule in (("Grammar of the line", "M6"), ("Unicode coverage of the character sets", "M9"),
                      ("Hardware tables", "M9")):
        if bad in text:
            fail(rule, name, "'%s' must not appear on the machine page" % bad)


TYPED_WORDS = {"RETURN", "ESC", "TAB", "SHIFT", "CNTL", "CTRL", "SPACE"}


def check_cards(name, text):
    """Rules of the firmware sections: G11 one key cap for each key, M14 versions ascending, M15 the three fields of a card,
    M16 no memory layout, syntax or command line in the Description, M17 no error messages outside the table of the dialect."""
    for kb in re.findall(r"<kbd[^>]*>(.*?)</kbd>", text):
        if re.search(r"\s\+\s", kb) or re.fullmatch(r"(?:SHIFT|CNTL|CTRL|CONTROL|ALT)-\S", kb):
            fail("G11", name, "keys combined in one key cap: '%s' (one cap for each key)" % kb)
    secs = re.findall(r'<details class="sec" id="((?:fw|module)-[^"]*)">(.*?)(?=<details class="sec"|\Z)', text, re.S)
    for sid, body in secs:
        mt = re.search(r"<summary>Description</summary>(.*?)</details>", body, re.S)
        desc = mt.group(1) if mt else ""
        if "<dl class=\"facts\">" in desc:
            for dt in ("Connected to", "Requires", "Enables the dialect"):
                if "<dt>%s</dt>" % dt not in desc:
                    fail("M15", name, "%s: Description lacks the field '%s'" % (sid, dt))
            if re.search(r"<dt>Connected to</dt><dd><span class=\"none\">", desc):
                fail("M15", name, "%s: 'Connected to' not recorded" % sid)
        elif sid.startswith("module-") or re.search(r"card|expansion unit|cartridge", body[:400]):
            fail("M15", name, "%s: a card or expansion needs Connected to, Requires, Enables the dialect" % sid)
        prose = re.sub(r'<table class="small rom">.*?</table>|<dl class="facts">.*?</dl>|<span class="ref-tip">.*?</span></span>', " ", desc, flags=re.S)
        plain = re.sub(r"<[^>]+>", " ", prose)
        hits = re.findall(r"\$[0-9A-Fa-f]{3,4}\b|\bsyntax\b|\bcommand line\b|\bat address\b|\bmemory map\b|\bROM range\b", plain)
        hits += ["code: " + c for c in re.findall(r"<code>([^<]*[(<@][^<]*)</code>", prose)]
        if hits:
            fail("M16", name, "%s: Description speaks of memory layout, syntax or the command line (%s)" % (sid, "; ".join(sorted(set(hits))[:5])))
        if re.search(r'<samp class="answer">[^<]*\bERR(?:OR)?\b', desc):
            fail("M17", name, "%s: an error message in the Description: it belongs in the error table of the dialect" % sid)


def check_typed(path):
    """G7: the commands of the page, the keys and the words typed or answered by the computer must be marked in the running
    text. Looks, outside <code>, <kbd> and tags, for the first words of the syntaxes of the Commands tables and key names."""
    name = path.name
    text = path.read_text(encoding="utf-8")
    words = set(TYPED_WORDS)
    for tbl in re.findall(r'<table class="small commands">(.*?)</table>', text, re.S):
        for syn in re.findall(r"<tr><td[^>]*>.*?</td>\s*<td>(.*?)</td>", tbl, re.S):
            for code in re.findall(r"<code>(.*?)</code>", syn, re.S):
                m = re.match(r"([A-Z][A-Z0-9$]{2,})\b", re.sub(r"<[^>]+>", "", code).replace("&lt;", "<"))
                if m:
                    words.add(m.group(1))
    titles = " ".join(re.findall(r'<span class="sec-title">(.*?)</span>', text, re.S))
    words = {w for w in words if not re.search(r"\b%s\b" % re.escape(w), titles)}       # a name of a card or firmware, not a command
    found = {}
    for block in re.findall(r"<summary>(?:Description|UI|General syntax|Commands(?: <small>\d+</small>)?)</summary>(.*?)</details>", text, re.S):
        block = re.sub(r'<span class="ref-tip">.*?</span></span>', "", block, flags=re.S)
        block = re.sub(r'<td class="cmd-name"[^>]*>.*?</td>', " ", block, flags=re.S)      # the name column of Commands is the command itself
        block = re.sub(r"<code[^>]*>.*?</code>|<samp[^>]*>.*?</samp>|<kbd[^>]*>.*?</kbd>|<h4>.*?</h4>|<th>.*?</th>|<[^>]+>", " ", block, flags=re.S)
        for w in re.findall(r"\b[A-Z][A-Z0-9$]{2,}\b", block):
            if w in words:
                found[w] = found.get(w, 0) + 1
    if found:
        fail("G7", name, "not marked in the text (commands between backticks, keys between [[ ]]): %s" %
             ", ".join("%s x%d" % kv for kv in sorted(found.items())))


def check_text_everywhere():
    """G6/G7 on every page of the site: in the running text (outside code, key caps, listings and the tips of references) no
    reference [n] left as text, no pages after a reference, no [[KEY]] and no Markdown backticks that were not turned into marks."""
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        text = re.sub(r'<span class="ref"[^>]*>\[\d+\]<span class="ref-tip">.*?</span></span>', " ", text, flags=re.S)
        text = re.sub(r"<script.*?</script>|<style.*?</style>|<pre.*?</pre>|<code[^>]*>.*?</code>|<kbd[^>]*>.*?</kbd>|<[^>]+>", " ", text, flags=re.S)
        rel = str(path.relative_to(SITE))
        for rule, rx, msg in (("G6", r"\[\d{1,3}\]", "reference left as text"),
                              ("G7", r"\[\[[^\]]{1,24}\]\]", "key not turned into a key cap"),
                              ("G7", r"`", "Markdown backtick left in the text"),
                              ("G10", r"\{\{[^{}]{1,80}\}\}", "answer {{...}} not turned into a mark")):
            ms = [m for m in re.finditer(rx, text)]
            if ms:
                m = ms[0]
                fail(rule, rel, "%s (%d times), e.g. '%s'" % (msg, len(ms), re.sub(r"\s+", " ", text[max(0, m.start() - 40):m.end() + 20]).strip()))


def check_all_pages():
    for path in SITE.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if re.search(r'<summary[^>]*>\s*(<[^>]+>\s*)*(More|more)\b', text) or re.search(r'class="[^"]*\bmore\b', text):
            fail("T1", str(path.relative_to(SITE)), "a 'More' toggle is not allowed")


def check_refs():
    """G6: the pages cited in a reference are in its tip, never in the running text."""
    for sub in ("machines", "dialects"):
        for path in (SITE / sub).glob("*.html"):
            text = re.sub(r'<span class="ref-tip">.*?</span></span>', "</span>", path.read_text(encoding="utf-8"), flags=re.S)
            text = re.sub(r"<code[^>]*>.*?</code>|<[^>]+>", "", text, flags=re.S)
            m2 = re.search(r"\[\[[^\[\]]{1,24}\]\]", text)
            if m2:
                fail("G7", "%s/%s" % (sub, path.name), "key not turned into a key cap: '%s'" % m2.group(0))
            m = re.search(r"\[\d+\][,;]?\s*pp?\.\s*\d+", text)
            if m:
                fail("G6", "%s/%s" % (sub, path.name), "pages in the running text: '%s'" % m.group(0))


def check_css():
    css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
    m = re.search(r"\.readable\s*\{([^}]*)\}", css)
    if m and "max-width" in m.group(1):
        fail("T2", "style.css", ".readable must not have a max-width")
    if ".ref:hover .ref-tip" not in css:
        fail("G6", "style.css", "the details of a reference must show when the cursor is over it")
    if "samp.answer" not in css:
        fail("G10", "style.css", "what the computer answers ({{READY}} in the data) must be set apart (samp.answer)")
    if "kbd" not in css:
        fail("G7", "style.css", "a key to press ([[KEY]] in the data) must be shown as a key cap (kbd)")
    if not re.search(r"\.sub p code", css):
        fail("G7", "style.css", "what is typed (code) must be set apart from the running text")
    if not re.search(r"table\.commands td:nth-child\(2\)[^{]*\{[^}]*white-space:\s*nowrap", css):
        fail("M7", "style.css", "the Syntax column of the commands table must be nowrap")


def check_actions():
    p = SITE / "actions.html"
    if p.exists():
        if 'id="filter-dialect"' in p.read_text(encoding="utf-8"):
            fail("A3", "actions.html", "no dialect menu: the category menu is the only filter")
        for i in parse(p):
            if i["open"]:
                fail("A2", "actions.html", "group '%s' is open at load" % i["summary"].strip()[:30])


def main():
    if not SITE.exists():
        print("site folder not found:", SITE)
        return 2
    mpages = sorted((SITE / "machines").glob("*.html"))
    for path in mpages:
        check_machine(path)
        check_typed(path)
    check_all_pages()
    check_refs()
    check_text_everywhere()
    check_css()
    check_actions()
    for f in FAILS:
        print(f)
    print("%d violation(s) in %d machine page(s)" % (len(FAILS), len(mpages)) if FAILS else "OK (%d machine pages)" % len(mpages))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
