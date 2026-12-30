"""Checks of the rules in docs/STYLE_SITE.md on the generated site. Usage: python tests/site_rules.py [site_folder]
Prints only the violations (and "OK" when there are none). Every new rule of the style file gets a check here."""
import json
import re
import html as html_mod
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
            it = {"cls": a.get("class", ""), "id": a.get("id"), "fw_kind": a.get("data-fw-kind", ""), "open": "open" in a, "summary": "", "tables": [],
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
        subs = [re.sub(r" \d+( \+ \d+ warnings?)?$", "", x) for x in subs]
        if subs[-1:] == ["Errors"]:              # M25: the sub-section Errors (only when the firmware has errors or warnings) comes after Commands
            subs = subs[:-1]
        if subs[:1] != ["Description"] or subs[-1:] != ["Commands"] or [x for x in subs if x not in SUBS] or \
                subs != [x for x in SUBS if x in subs]:
            fail("M3", name, "%s: sub-sections %s, expected Description, [UI], [General syntax], Commands, [Errors]" % (s["id"], subs))
        has_cmds = any(c["tables"] for c in s["children"] if re.sub(r"\s+\d+$", "", c["summary"].strip()) == "Commands")
        has_lang = any(c["tables"] for c in s["children"] if c["summary"].strip().startswith("General syntax"))   # language command tables
        if not has_cmds and not has_lang and s["fw_kind"] != "MONITOR" and ("UI" in subs or "General syntax" in subs):    # a menu monitor: keys in the UI, Commands = None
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
    check_colours(name, text)
    check_sources(name, text)
    if "What the firmware remembers" in text or "<th>Kept</th>" in text:
        fail("M21", name, "the state of the firmware is a note of Commands (paragraph), without heading and without table")
    if "Calls that run no command" in text:
        fail("M19", name, "'Calls that run no command' is merged into the Commands table (Not assigned / Error rows)")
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
        prose = re.sub(r'<table class="small rom">.*?</table>|<dl class="facts">.*?</dl>|<span class="ref-tip">.*?</span>(?:</span>|</a>)', " ", desc, flags=re.S)
        plain = re.sub(r"<[^>]+>", " ", prose)
        hits = re.findall(r"\$[0-9A-Fa-f]{3,4}\b|\bsyntax\b|\bcommand line\b|\bat address\b|\bmemory map\b|\bROM range\b", plain)
        hits += ["code: " + c for c in re.findall(r"<code>([^<]*[(<@][^<]*)</code>", prose)]
        if hits:
            fail("M16", name, "%s: Description speaks of memory layout, syntax or the command line (%s)" % (sid, "; ".join(sorted(set(hits))[:5])))
        for sx in re.findall(r"<code>(CALL \(@[0-9A-Fa-f]{3,4}\s*,\s*[0-9A-Fa-f]{4}\b[^<]*)</code>", body):
            fail("M24", name, "%s: syntax with example values ('%s'): the Syntax column is symbolic (names of the parameters, [ ] if optional)" % (sid, sx[:40]))
        cmd_tables = "".join(re.findall(r'<table class="small commands">.*?</table>', body, re.S))     # the Syntax column of the command tables only
        for cell in re.findall(r'</td>\s*<td>((?:<code>[^<]*</code><br>)*<code>[^<]*</code>)</td>', cmd_tables, re.S):
            for sx in re.findall(r"<code>(.*?)</code>", cell):
                sx = sx.replace("&lt;", "<").replace("&gt;", ">")
                bad = sx.count("[") != sx.count("]") or any("|" not in g for g in re.findall(r"<([^<>]*)>", sx)) or \
                    re.search(r"[{}]", sx) or re.search(r"<[^<>]*\|[^<>]*>(?![^<]*>)", "") 
                bad = bad or "|" in re.sub(r"<[^<>]*>", "", sx)          # a choice is written < a | b >
                if bad:
                    fail("M24", name, "%s: syntax '%s' does not follow the grammar of the entries ([ ] optional, <a | b> choices, ... repeated)" % (sid, sx[:50]))
        for nm in re.findall(r'<td class="cmd-name"[^>]*>(?:<a [^>]*>)?([^<]*)', body):
            if re.match(r"[A-Z][A-Z0-9$]+(?: [A-Za-z0-9]{1,3})?: ", nm.strip()):
                fail("M18", name, "%s: command name '%s' starts with the syntax: a command is named by what it does ('Select a slot')" % (sid, nm.strip()))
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
        block = re.sub(r'<span class="ref-tip">.*?</span>(?:</span>|</a>)', "", block, flags=re.S)
        block = re.sub(r'<td class="cmd-name"[^>]*>.*?</td>', " ", block, flags=re.S)      # the name column of Commands is the command itself
        block = re.sub(r"<code[^>]*>.*?</code>|<samp[^>]*>.*?</samp>|<kbd[^>]*>.*?</kbd>|<h4>.*?</h4>|<th>.*?</th>|<[^>]+>", " ", block, flags=re.S)
        for w in re.findall(r"\b[A-Z][A-Z0-9$]{2,}\b", block):
            if w in words:
                found[w] = found.get(w, 0) + 1
    if found:
        fail("G7", name, "not marked in the text (commands between backticks, keys between [[ ]]): %s" %
             ", ".join("%s x%d" % kv for kv in sorted(found.items())))


def check_sources(name, text):
    """G13: the references of a machine page are numbered 1, 2, 3 ... in the order of appearance and the last table of the page is
    Sources (# | Title | Author | Publisher | Year | URL), with a row for each reference; a source needs title, author and year."""
    tables = re.findall(r"<table[^>]*>.*?</table>", text, re.S)
    if not tables or 'class="small sources"' not in tables[-1]:
        fail("G13", name, "the last table of the page must be Sources")
        return
    if not re.search(r"<th[^>]*>#</th>\s*<th>Title</th>\s*<th>Author</th>\s*<th>Publisher</th>\s*<th[^>]*>Year</th>\s*<th>URL</th>", tables[-1]):
        fail("G13", name, "Sources columns must be # | Title | Author | Publisher | Year | URL")
    body = text[:text.rindex('id="sources"')]
    cited = {int(n) for n in re.findall(r'<a class="ref" href="[^"]*machines/%s#source-(\d+)"' % re.escape(name), body)}
    rows = [int(n) for n in re.findall(r'<tr id="source-(\d+)"', tables[-1])]
    if rows != list(range(1, len(rows) + 1)):
        fail("G13", name, "the numbers of Sources are not 1, 2, 3 ...: %s" % rows[:10])
    if cited - set(rows):
        fail("G13", name, "references %s have no row in Sources" % sorted(cited - set(rows)))
    for rid, nd, tr in re.findall(r'<tr id="source-(\d+)"( data-nd="1")?>(.*?)</tr>', tables[-1], re.S):
        if int(rid) not in cited:                     # the data of a source are required where the page cites it
            continue
        cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        miss = [h for h, c in zip(("number", "title", "author", "publisher", "year", "URL"), cells)
                if (not c and h in ("title", "author")) or (h == "year" and c in ("", "n.d.") and not nd)]
        if miss:
            fail("G13", name, "source '%s' lacks %s" % (cells[1][:50], ", ".join(miss)))


def check_source_numbers():
    """G13: the number of a reference is the same on every page of the system: the title in its tip is the title of the row of
    that number in the table Sources of the machine page."""
    titles = {}
    for path in sorted((SITE / "machines").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        if 'id="sources"' not in text:
            continue
        for n, t in re.findall(r'<tr id="source-(\d+)"[^>]*><td class="num">\[\d+\]</td><td>(.*?)</td>', text):
            titles[(path.name, int(n))] = t
    for path in sorted(SITE.rglob("*.html")):
        if path.parent.name in ("machines",) and False:
            continue
        text = path.read_text(encoding="utf-8")
        for mach, n, tip in re.findall(r'<a class="ref" href="[^"]*machines/([A-Za-z0-9_]+\.html)#source-(\d+)">\[\d+\]<span class="ref-tip"><b>(.*?)</b>', text):
            want = titles.get((mach, int(n)))
            if want is None:
                fail("G13", str(path.relative_to(SITE)), "reference [%s] to %s: no such row of Sources" % (n, mach))
            elif want != tip:
                fail("G13", str(path.relative_to(SITE)), "reference [%s] says '%s', the table Sources of %s says '%s'" % (n, tip[:40], mach, want[:40]))


SMALL_WORDS = {"of", "and", "for", "with", "to", "in", "on", "or", "the", "a", "an", "by", "at", "vs", "from", "as", "per"}


def bad_title(title):
    """M20: the words of a name (card, module, firmware, dialect) start with a capital, except the short words of the middle."""
    plain = re.sub(r"&amp;", "&", re.sub(r"<[^>]+>", "", title)).strip()
    words = re.findall(r"[^\s\u2013]+", plain)
    bad = []
    for n, w in enumerate(words):
        for part in re.split(r"-", w):
            core = part.strip("()[],:;\"'")
            if not core or not core[0].isalpha() or core[0].isupper():
                continue
            if core.lower() in SMALL_WORDS and 0 < n < len(words) - 1:
                continue
            bad.append(core)
    return bad


def check_titles():
    """M20: titles of the cards, modules, firmware and dialects are in Title Case; section titles of the site are not checked."""
    for path in sorted((SITE / "machines").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        titles = []
        for t in re.findall(r'<details class="sec" id="(?:fw|module)-[^"]*">\s*<summary><span class="sec-title">(.*?)</span>', text, re.S):
            titles.extend(re.sub(r"^Firmware: ", "", t).split(" \u2013 "))
        dsec = re.search(r'id="dialects">(.*?)</details>', text, re.S)
        if dsec:
            titles.extend(re.findall(r'<td><a href="[^"]*dialects/(?![^"]*diagnostics)[^"]*">(.*?)</a>', dsec.group(1), re.S))
        for t in titles:
            b = bad_title(t)
            if b:
                fail("M20", path.name, "title '%s': capital letter missing on %s" % (re.sub(r"<[^>]+>", "", t)[:60], ", ".join(b)))
    for path in sorted((SITE / "dialects").glob("*.html")):
        m = re.search(r"<h1[^>]*>(.*?)</h1>", path.read_text(encoding="utf-8"), re.S)
        if m:
            m = re.search(r"(.*)", re.sub(r'<span class="category".*?</span>', "", m.group(1), flags=re.S), re.S)      # the kind label (A25) is not part of the name
            b = bad_title(re.sub(r"^(?:Diagnostics|Gaps) ", "", re.sub(r"<small.*", "", m.group(1), flags=re.S)))
            if b:
                fail("M20", "dialects/" + path.name, "dialect title '%s': capital letter missing on %s" % (re.sub(r"<[^>]+>", "", m.group(1))[:60], ", ".join(b)))


def check_colours(name, text):
    """M22: the Notes of a colour table do not repeat the luminance (it has its own column); M23: the notes of the cells of a
    colour or palette table are short (up to 90 characters), the long ones are notes under the table."""
    for tbl in re.findall(r'<table class="small(?: palette)?">(?:(?!</table>).)*?<th class="num">Code</th>.*?</table>', text, re.S):
        for note in re.findall(r"<td>([^<]*luminance[^<]*)</td></tr>", tbl):
            if re.search(r"luminance\s+\d+\s*%", note, re.I):
                fail("M22", name, "a Notes cell repeats the luminance: '%s'" % note[:60])
                break
    for tbl in re.findall(r'<table class="small palette">.*?</table>', text, re.S):
        for cell in re.findall(r"<td>([^<]{91,})</td></tr>", tbl):
            fail("M23", name, "a long note inside the palette table (move it under the table): '%s...'" % cell[:50])
            break


def check_nested_links():
    """G14: a link never holds another link (a reference inside a card of the index broke the page): every page of the site."""
    for path in sorted(SITE.rglob("*.html")):
        text = re.sub(r"<script.*?</script>|<style.*?</style>", "", path.read_text(encoding="utf-8"), flags=re.S)
        if re.search(r"<a\s[^>]*>(?:(?!</a>).)*?<a\s", text, re.S):
            fail("G14", str(path.relative_to(SITE)), "a link inside a link")


def check_machine_links():
    """G12: a link written [text](machine:CODE#section) in the data goes to the machine page; every target must exist."""
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        if 'href="machine:' in text:
            fail("G12", str(path.relative_to(SITE)), "link machine:... not resolved")
        for rel, anchor in re.findall(r'href="((?:\.\./)*machines/[A-Za-z0-9_]+\.html)#([^"]+)"', text):
            target = (path.parent / rel).resolve()
            if not target.exists():
                fail("G12", str(path.relative_to(SITE)), "link to a machine page that does not exist: %s" % rel)
            elif 'id="%s"' % anchor not in target.read_text(encoding="utf-8"):
                fail("G12", str(path.relative_to(SITE)), "link to %s#%s: no such section" % (rel, anchor))


def check_text_everywhere():
    """G6/G7 on every page of the site: in the running text (outside code, key caps, listings and the tips of references) no
    reference [n] left as text, no pages after a reference, no [[KEY]] and no Markdown backticks that were not turned into marks."""
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        text = re.sub(r'<(?:span|a) class="ref"[^>]*>\[\d+\]<span class="ref-tip">.*?</span>(?:</span>|</a>)', " ", text, flags=re.S)
        text = re.sub(r'<button[^>]*class="cc[^"]*"[^>]*>.*?</button>', " ", text, flags=re.S)          # the cells of the code grids show the character itself (a backtick, a bracket)
        text = re.sub(r'<span class="ref"[^>]*>\[\d+\]</span>', " ", text)          # source chips of the panels (A54): the tip is in the title
        text = re.sub(r'<table class="small sources">.*?</table>', " ", text, flags=re.S)
        text = re.sub(r"<script.*?</script>|<style.*?</style>|<pre.*?</pre>|<code[^>]*>.*?</code>|<kbd[^>]*>.*?</kbd>|<[^>]+>", " ", text, flags=re.S)
        rel = str(path.relative_to(SITE))
        for rule, rx, msg in (("G6", r"\[\d{1,6}\]", "reference left as text"),
                              ("G7", r"\[\[[^\]]{1,24}\]\]", "key not turned into a key cap"),
                              ("G7", r"`[^`\s][^`]{0,40}`", "Markdown backtick left in the text"),          # a pair: a lone grave accent is a character of a grid (Apple-1 keyboard)
                              ("G10", r"\{\{[^{}]{1,80}\}\}", "answer {{...}} not turned into a mark")):
            ms = [m for m in re.finditer(rx, text)]
            if ms:
                m = ms[0]
                fail(rule, rel, "%s (%d times), e.g. '%s'" % (msg, len(ms), re.sub(r"\s+", " ", text[max(0, m.start() - 40):m.end() + 20]).strip()))


ANSWER_LIKE = re.compile(r"[A-Z][A-Z .]{2,}--|\bREADY\.?$|\bNEW OR OLD\b|\bUSER NUMBER\b")


def check_audit():
    """Audit of the machine pages (rules G7, G10, G15, T3): the dialogue with the computer is one dialogue block, the answers of
    the computer are marks, no raw markup in a code mark, no typographic slip (double full stop, empty parentheses)."""
    for path in sorted((SITE / "machines").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        text = re.sub(r'<span class="ref-tip">.*?</span>', "", text, flags=re.S)
        text = re.sub(r"<!--.*?-->|<script.*?</script>|<style.*?</style>", "", text, flags=re.S)
        text = re.sub(r'<table class="errors[^"]*">.*?</table>', "", text, flags=re.S)       # the messages of the tables of errors are literal
        rel = str(path.relative_to(SITE))
        for m in re.finditer(r"<code>([^<]*)</code>", text):
            c = html_mod.unescape(m.group(1))
            if ANSWER_LIKE.search(c):
                fail("G15", rel, "answer of the computer or dialogue in a code mark (use {{answer}} or a dialogue block): '%s'" % c[:70])
            if re.search(r"`|\{\{|\}\}|\[\[\w", c):
                fail("T3", rel, "raw markup in a code mark: '%s'" % c[:70])
        caps = {}
        for k in re.findall(r"<kbd[^>]*>([^<]*)</kbd>", text):
            k = html_mod.unescape(k).strip()
            if k.startswith("("):
                fail("G8", rel, "a key cap holds a description, not the name of a key: '%s'" % k)
            caps.setdefault(k.upper(), set()).add(k)
        for k, names in caps.items():
            if len(names) > 1:
                fail("G8", rel, "the same key written in two ways: %s" % ", ".join(sorted(names)))
        plain = re.sub(r"<pre[^>]*>.*?</pre>|<(?:code|samp|kbd)[^>]*>.*?</(?:code|samp|kbd)>", "\u0001", text, flags=re.S)
        plain = re.sub(r"<[^>]+>", "", plain)
        plain = html_mod.unescape(plain)
        for m in re.finditer(r"\bREADY\b|\bUSER NUMBER\b|\bNEW OR OLD\b|\bSORRY\b", plain):
            fail("G10", rel, "answer of the computer not marked ({{...}}): '%s'" % re.sub(r"\s+", " ", plain[max(0, m.start() - 30):m.end() + 20]))
        for rx, msg in ((r"(?<!\.)\.\.(?!\.)", "double full stop"), (r"\(\s*[,;.]", "parenthesis opened and closed with nothing"),
                        (r"\(\s*\)", "empty parentheses"), (r"\s[,;]\s", "space before a comma")):
            for m in re.finditer(rx, plain):
                fail("T5", rel, "%s: '%s'" % (msg, re.sub(r"\s+", " ", plain[max(0, m.start() - 40):m.end() + 25])))


CONTAINER = re.compile(r'<span class="category">[^<]*· container')


def check_entries():
    """Rule A7 (header of the entry page): class (with the type for the operators), description, Usage, Layer and Dialects are
    always there and filled; the description holds no reference to external sources and does not repeat what other fields say."""
    ext = re.compile(r"\bmanuals?\b|\bp\. ?\d|\[\d+\]|Wikipedia|https?:|\btable \d+(\.\d+)+", re.I)
    rep = re.compile(r"cannot be executed directly|not (allowed|possible) in direct mode|only (in|inside) (a )?program|direct mode only|at least once", re.I)
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        m = re.search(r'<h1>.*?<span class="category">([^<]*)</span>', text, flags=re.S)
        if not m:
            fail("A7", rel, "no class (Statement, Function, Operator...) next to the name")
        elif m.group(1).startswith("Operator") and " · " not in m.group(1):
            fail("A7", rel, "operator without its type (Relational, String...)")
        d = re.search(r'<div class="subtitle md">(.*?)</div>', text, flags=re.S)
        if not d:
            fail("A7", rel, "no description")
        else:
            plain = html_mod.unescape(re.sub(r"<[^>]+>", "", d.group(1)))
            for rx, msg in ((ext, "reference to an external source in the description"),
                            (rep, "the description repeats what Usage or the syntax say")):
                mm = rx.search(plain)
                if mm:
                    fail("A7", rel, "%s: '%s'" % (msg, plain[max(0, mm.start() - 30):mm.end() + 25].replace("\n", " ")))
        facts = re.search(r'<dl class="facts">(.*?)</dl>', text, flags=re.S)
        facts = facts.group(1) if facts else ""
        for label in (("Layer", "Dialects") if CONTAINER.search(text) else ("Usage", "Layer", "Dialects")):
            row = re.search(r"<dt>%s</dt><dd>(.*?)</dd>" % label, facts, flags=re.S)
            if not row or not row.group(1).strip() or 'class="tag warning"' in row.group(1):
                fail("A7", rel, "%s missing or not valued" % label)


FORMULAIC_FOR = ["var", "start", "limit", "incr"]
FORMULAIC_FOR_DESC = ["Loop control variable.", "Initial value.", "Final value.", "Increment; defaults to 1 if STEP is omitted."]


def formulaic_descriptions():
    """The descriptions fixed for the common statements (docs/schema/formulaic-parameters.md): accepted by the test A8."""
    f = Path(__file__).resolve().parent.parent / "docs" / "schema" / "formulaic-parameters.md"
    if not f.exists():
        return set()
    return {m.strip() for m in re.findall(r"\(([A-Z][^()`]*?\.)[;)]?", f.read_text(encoding="utf-8"))} | \
           {m.strip() + "." for m in re.findall(r"\(([A-Z][^()`.;]*?);", f.read_text(encoding="utf-8"))}


FORMULAIC = None


def check_syntax_section():
    """Rule A8 (section Syntax of the entry page): the reference to the manual is a mark [n]; the parameters have descriptive names
    without spaces; Type is filled; Allowed values holds only the values (Whole range when all the values of the type are allowed);
    Description is a full sentence; the notes are a numbered list."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        for m in re.finditer(r'<p class="manual">(.*?)</p>', text, flags=re.S):
            if 'class="ref"' not in m.group(1) and 'class="ref' not in m.group(1):
                fail("A8", rel, "the manual is cited without a reference [n]")
            if re.search(r"p\.\s*p\.", m.group(1)):
                fail("A8", rel, "page written twice ('p. p.') in the reference to the manual")
        for form in re.finditer(r'<table class="parameters">(.*?)</table>', text, flags=re.S):
            names = []
            descs = []
            for row in re.findall(r"<tr>(.*?)</tr>", form.group(1), flags=re.S):
                cells = re.findall(r"<td>(.*?)</td>", row, flags=re.S)
                if len(cells) != 4:
                    continue
                clean = [html_mod.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'<a class="ref"[^>]*>.*?</a>', "", c, flags=re.S)))).strip() for c in cells]     # the source chip [n] and its popup are not text of the description
                name, typ, allowed, desc = clean
                mn = re.search(r'<code class="par">([^<]*)</code>', cells[0])
                name = html_mod.unescape(mn.group(1)).strip() if mn else name
                names.append(name)
                descs.append(desc)
                if " " in name:
                    fail("A8", rel, "parameter name with a space: '%s' (use _)" % name)
                if not typ:
                    fail("A8", rel, "parameter '%s' without type" % name)
                if not allowed or "missing" in allowed:
                    fail("A8", rel, "parameter '%s' without allowed values" % name)
                elif re.search(r"otherwise|error|ERR|truncat|rounded|\.\.|<=|>=", re.sub(r"Only a comparison \([^)]*\)", "Only a comparison", allowed)):   # feature TRUTH_TEST (rule A49): its text is not a value list
                    fail("A8", rel, "allowed values of '%s' hold something else than values: '%s'" % (name, allowed[:60]))
                if re.search(r"[\[(]-?[\d\u221e\u2212][^\]) ]*, ?-?[\d\u221e]", allowed):
                    fail("A8", rel, "allowed values of '%s' written as a mathematical interval: '%s' (use 0-9 or with the signs)" % (name, allowed[:60]))
                if not desc or desc == "missing":
                    fail("A8", rel, "parameter '%s' without description" % name)
                else:
                    if not desc.endswith("."):
                        fail("A8", rel, "description of '%s' is not a sentence ending with a full stop: '%s'" % (name, desc[:50]))
                    global FORMULAIC
                    if FORMULAIC is None:
                        FORMULAIC = formulaic_descriptions()
                    if desc not in FORMULAIC and re.fullmatch(r"\S+ (value|number|parameter|expression|variable|argument)\.?", desc, flags=re.I):
                        fail("A8", rel, "description of '%s' too generic: '%s'" % (name, desc))
                    if re.search(r"\berror\b|\bERR\b", desc):
                        fail("A8", rel, "description of '%s' holds information of the errors table: '%s'" % (name, desc[:60]))
            title = re.search(r"<h1>.*?<span class=\"entry-name\">([^<]*)</span>", text, flags=re.S)
            if title and html_mod.unescape(title.group(1)).upper().startswith("FOR...TO"):
                if names != FORMULAIC_FOR[:len(names)] or (len(names) < 3):
                    fail("A8", rel, "FOR...TO...STEP: parameters %s instead of %s" % (names, FORMULAIC_FOR))
                elif descs != FORMULAIC_FOR_DESC[:len(descs)]:
                    fail("A8", rel, "FOR...TO...STEP: the descriptions are not the formulaic ones: %s" % descs)
        for m in re.finditer(r'<h3>Notes</h3>\s*<(\w+)', text):
            if m.group(1) != "ol":
                fail("A8", rel, "the notes are not a numbered list")


def check_reference_placement():
    """A26: a source reference follows the full stop of the sentence it supports ("text. [1]"); never "(source [1])"."""
    pat = re.compile(r"\((?:see\s+)?(?:sources?\s+)(?:<(?:a|span)[^>]*class=\"ref\"|\[\d)", re.I)
    for path in sorted(SITE.rglob("*.html")):
        if pat.search(path.read_text(encoding="utf-8")):
            fail("A26", str(path.relative_to(SITE)), "reference written as \"(source [n])\": put it after the full stop")
    # a manual is a source of the machine: it is cited as a numbered reference with the section ("[1] sec. 5.2"), not in free text
    free = re.compile(r"\((?:see\s+)?(?:the\s+)?(?:[\w.-]+\s+){0,2}manual(?:\s+\d|\s*,\s*(?:p|pp|ch|sec|sect|section|chapter)\b|\s+(?:p|pp|ch|sec|sect|section|chapter)\.?\s*\d)[^)<>]{0,30}\)", re.I)
    free2 = re.compile(r"\bmanual\s+\d+(?:\.\d+)+\b|\bsection\s+\d+(?:\.\d+)*\s+of\s+the\s+(?:[\w.-]+\s+){0,2}manual\b", re.I)
    for path in sorted(SITE.rglob("*.html")):
        text = re.sub(r"<(script|style)\b.*?</\1>", "", path.read_text(encoding="utf-8"), flags=re.S)
        m = free.search(re.sub(r"<[^>]+>", " ", text)) or free2.search(re.sub(r"<[^>]+>", " ", text))
        if m:
            fail("A26", str(path.relative_to(SITE)), "manual cited in free text \"%s\": use the numbered reference of the source with the section (\"[1] sec. 5.2\")" % m.group(0))


def check_table_bar():
    """A29: the table bar of the dialect page has the groups Language, Codes, Memory in this order (Optional when it has something),
    every link opens a panel of the page, and the panel "Tokens with no effect" does not exist."""
    order = ["Language", "Codes", "Memory", "Optional"]
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        nav = re.search(r'<nav class="table-bar".*?</nav>', text, re.S)
        rel = "dialects/" + path.name
        if not nav:
            fail("A29", rel, "no table bar")
            continue
        labels = re.findall(r'<span class="bar-label">(.*?)</span>', nav.group(0))
        if labels != [x for x in order if x in labels] or labels[:3] != order[:3]:
            fail("A29", rel, "groups of the table bar: %s" % labels)
        panels = set(re.findall(r'<dialog class="panel" id="([^"]+)"', text))
        for target in re.findall(r'<a [^>]*href="#([\w-]+)"[^>]*data-panel', nav.group(0)):
            if target not in panels:
                fail("A29", rel, "the bar link #%s opens no panel" % target)
        if "noeffect" in text:
            fail("A29", rel, "panel of the tokens with no effect (removed by decision)")


def check_type_panels():
    """A30: the panels Data types, Variable types and Parameter types of the dialect page have the approved columns; the role Other
    and a type name of the dialect instead of a standard type do not appear as a column."""
    want = {"types": ["Standard type", "Class", "Suffix", "Bits", "Range", "Mantissa", "Exponent", "Format", "Signed", "Notes", "Source"],
            "variables": ["Standard type", "Form", "Role", "Name", "Maximum length", "Significant characters", "Examples", "Notes", "Ev."],
            "parameters": ["Parameter type", "Accepts", "Limits", "Notes", "Ev."]}
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        for pid, cols in want.items():
            m = re.search(r'<dialog class="panel" id="%s".*?</dialog>' % pid, text, re.S)
            if not m:
                continue
            head = re.search(r"<thead>(.*?)</thead>", m.group(0), re.S)
            got = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
            if got != cols:
                fail("A30", rel, "panel %s: columns %s instead of %s" % (pid, got, cols))
        v = re.search(r'<dialog class="panel" id="variables".*?</dialog>', text, re.S)
        if v and re.search(r"<td>Other</td>", v.group(0)):
            fail("A30", rel, "variable role Other is not valid")
        if v:
            for n in re.findall(r'<p class="note var-use">(.*?)</p>', v.group(0), re.S):
                if not re.match(r"(No arrays of|No variables of type) [^.]+\.$", n.strip()):
                    fail("A30", rel, "variable-use note %r" % n)


def check_keyboard_panel():
    """A42: a keyboard grid has one table per plane (div.plane), the Plane menu only when there is more than one plane,
    exactly one plane visible at first, and the key popups (data-kpop) are valid JSON with at least one plane."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        for box in re.findall(r'<div class="keyplanes".*?(?=<div class="keyplanes"|<h3|</dialog>)', text, re.S):
            planes = re.findall(r'<div class="scroll plane"[^>]*>', box)
            has_menu = 'class="plane-select"' in box
            if len(planes) > 1 and not has_menu:
                fail("A42", rel, "keyboard grid with several planes and no Plane menu")
            if len(planes) == 1 and has_menu:
                fail("A42", rel, "Plane menu on a keyboard grid with a single plane")
            if sum(1 for p in planes if " hidden" not in p) != 1:
                fail("A42", rel, "exactly one plane must be visible at first")
        for raw in re.findall(r"data-kpop='([^']*)'", text):
            try:
                data = json.loads(html_mod.unescape(raw))
            except ValueError:
                fail("A42", rel, "data-kpop is not valid JSON")
                break
            if not data.get("pl"):
                fail("A42", rel, "popup of a key without planes")
                break


def check_character_panel():
    """A39: panel Character codes: the glyph cells carry data-pop (valid JSON, code and hex) and no title; no palette menu and
    no NTSC check box; the Control codes table has the columns of the rule in order, one row group for each code with the code
    written once (rowspan = rows of the group), codes in ascending order."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        if "data-cut=" in text or re.search(r"display only the first \d+ rows are shown", text):
            fail("A45", rel, "rows dimmed or a note about the rows of NTSC: the grid shows the PAL glyph, the popup the standards")
        for m in re.finditer(r"data-std='([^']*)'", text):
            try:
                if not all(len(x) == 2 for x in json.loads(m.group(1))):
                    raise ValueError
            except ValueError:
                fail("A45", rel, "data-std is not a list of [standard, rows]")
        if "data-palette-for" in text or "data-limit-rows" in text:
            fail("A39", rel, "palette menu or NTSC check box (replaced by the default palette and the dimmed rows)")
        if re.search(r"<td class=\"g-[^>]*? data-pop='[^']*'\s*<", text):
            fail("A39", rel, "the start tag of a glyph cell is not closed (its content becomes attributes: no glyph, no style)")
        for m in re.finditer(r"<td class=\"g-[^>]*? data-pop='([^']*)'", text):
            try:
                data = json.loads(html_mod.unescape(m.group(1)))
            except ValueError:
                fail("A39", rel, "data-pop is not valid JSON")
                break
            if "c" not in data or not isinstance(data["c"], int):
                fail("A39", rel, "data-pop without a numeric code")
                break
        for box in re.findall(r'<div class="setbox".*?(?=<div class="setbox"|<h3 id="control-codes"|<h3>Differences)', text, re.S):
            blocks = re.findall(r'<div class="setblock"[^>]*>', box)
            if len(blocks) > 1 and 'class="set-select"' not in box:
                fail("A43", rel, "several character sets of a machine without the Set drop-down")
            if len(blocks) == 1 and 'class="set-select"' in box:
                fail("A43", rel, "Set drop-down with a single character set")
            if blocks and sum(1 for b in blocks if " hidden" not in b) != 1:
                fail("A43", rel, "exactly one set must be visible at first")
        sp = re.search(r'<dialog class="panel" id="screens".*?</dialog>', text, re.S)
        if sp:
            for x in re.findall(r"data-pop='([^']*)'", sp.group(0)):
                data = json.loads(html_mod.unescape(x))
                if "pb" not in data or "attrs" not in data:
                    fail("A40", rel, "screen code %s: popup without Printed by or Attributes" % data.get("c"))
                    break
                pb = data["pb"]
                if pb and pb["first"] and len(pb["first"]) != 1:
                    fail("A40", rel, "screen code %s: more than one primary character code" % data.get("c"))
                    break
        if sp:
            for tb in re.findall(r'<table class="control-codes special-screen">(.*?)</table>', sp.group(0), re.S):
                head = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", tb, re.S)]
                order = ["Code", "Name", "Mode", "Effect", "Set", "Attributes", "Printed by", "Notes", "Ev."]
                if "Code" not in head or "Effect" not in head or head != [h for h in order if h in head]:
                    fail("A41", rel, "Special codes columns %s" % head)
                codes, left = [], 0
                for kind, body in re.findall(r'<tr class="(grp-first|grp-next)">(.*?)</tr>', tb, re.S):
                    span = re.match(r'\s*<td rowspan="(\d+)"[^>]*><b>(\d+)</b>', body)
                    if kind == "grp-first":
                        if not span:
                            fail("A41", rel, "Special codes: first row of a group without the code")
                            break
                        codes.append(int(span.group(2)))
                        left = int(span.group(1)) - 1
                    elif span or left <= 0:
                        fail("A41", rel, "Special codes: code repeated or group longer than its rowspan")
                        break
                    else:
                        left -= 1
                if codes != sorted(codes) or len(codes) != len(set(codes)):
                    fail("A41", rel, "Special codes not in ascending order or a code twice")
        m = re.search(r'<h3 id="control-codes">.*?</table>', text, re.S)
        if not m:
            continue
        head = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", m.group(0), re.S)]
        order = ["Code", "Name", "Short name", "Long name", "Mode", "Action", "Typed as", "Notes", "Layer", "Ev."]
        if "Code" not in head or "Action" not in head or head != [h for h in order if h in head]:
            fail("A39", rel, "Control codes columns %s" % head)
        codes, i = [], 0
        for row in re.findall(r'<tr class="(grp-first|grp-next)">(.*?)</tr>', m.group(0), re.S):
            kind, body = row
            span = re.match(r'\s*<td rowspan="(\d+)"[^>]*><b>(\d+)</b>', body)
            if kind == "grp-first":
                if not span:
                    fail("A39", rel, "Control codes: first row of a group without the code")
                    break
                codes.append(int(span.group(2)))
                i = int(span.group(1)) - 1
            else:
                if span or i <= 0:
                    fail("A39", rel, "Control codes: code repeated or group longer than its rowspan")
                    break
                i -= 1
        if codes != sorted(codes) or len(codes) != len(set(codes)):
            fail("A39", rel, "Control codes not in ascending order or a code twice")


def check_procedures_panel():
    """A32: the panel Procedures of the dialect page opens with an index (Procedure, On, Steps, Carries out) with one row for each
    procedure, and every procedure with steps has a table with the columns Step, Where, Result."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="procedures".*?</dialog>', text, re.S)
        if not m:
            continue
        panel = m.group(0)
        idx = re.search(r'<table class="proc-index">(.*?)</table>', panel, re.S)
        if not idx:
            fail("A32", rel, "Procedures without the index")
            continue
        head = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", idx.group(1), re.S)]
        if head != ["Procedure", "On", "Steps", "Carries out", "Ev."]:
            fail("A32", rel, "index columns %s" % head)
        rows = len(re.findall(r"<tr>", idx.group(1))) - 1
        blocks = len(re.findall(r'<div class="procedure" id="proc-', panel))
        if rows != blocks:
            fail("A32", rel, "index with %d rows for %d procedures" % (rows, blocks))
        for t in re.findall(r'<table class="proc-steps">(.*?)</table>', panel, re.S):
            cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
            if cols != ["", "Step", "Where", "Result"]:
                fail("A32", rel, "steps columns %s" % cols)
        if re.search(r"<ol class=\"steps\">", panel):
            fail("A32", rel, "steps as a list instead of a table")


def check_editing_panel():
    """A31: the panel Editing of the dialect page has, for each configuration, the tables "Line entry" and "Line editing" with the columns
    Operation, Key or command, Notes, Evidence; "Automatic line numbers" only in the first; the link of the panel follows Errors in the
    group Language of the table bar."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        bar = re.search(r'<nav class="table-bar".*?</nav>', text, re.S)
        if bar:
            labels = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<a [^>]*data-panel[^>]*>(.*?)</a>", bar.group(0), re.S)]
            if "Editing" in labels and "Errors" in labels and labels.index("Editing") != labels.index("Errors") + 1:
                fail("A31", rel, "the link Editing does not follow Errors in the table bar")
        m = re.search(r'<dialog class="panel" id="editing".*?</dialog>', text, re.S)
        if not m or "has not been entered yet" in m.group(0):
            continue
        for cfg in re.findall(r'<div class="editing-config".*?(?=<div class="editing-config"|</div>\s*</div>\s*</dialog>|$)', m.group(0), re.S):
            titles = re.findall(r"<h3>(.*?)</h3>", cfg, re.S)
            if [t.split(": ")[-1] for t in titles] != ["Line entry", "Line editing"]:
                fail("A31", rel, "tables of a configuration: %s" % titles)
        for t in re.findall(r'<table class="editing-rows">(.*?)</table>', m.group(0), re.S):
            cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
            if cols != ["Operation", "Key or command", "Notes", "Evidence"]:
                fail("A31", rel, "editing columns %s" % cols)
        for h3, tab in re.findall(r"<h3>(.*?)</h3>(.*?)(?=<h3>|$)", m.group(0), re.S):
            if h3.endswith("Line editing") and "Automatic line numbers" in tab:
                fail("A31", rel, "Automatic line numbers in the table Line editing")


def check_layers_panel():
    """A33: the panel Layers of the dialect page is a table (Layer, Presence, Producer, Developers, Year, Entries, Notes) from the topmost layer to the
    core; the note of a layer is short (one sentence, up to 120 characters): a longer one is a data gap of the owner."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="layers".*?</dialog>', text, re.S)
        if not m:
            fail("A33", rel, "panel Layers missing")
            continue
        t = re.search(r'<table class="layer-table">(.*?)</table>', m.group(0), re.S)
        if not t:
            fail("A33", rel, "Layers is not a table")
            continue
        cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", t.group(1), re.S)]
        if cols != ["", "Layer", "Presence", "Producer", "Developers", "Year", "Entries", "Notes"]:
            fail("A33", rel, "layer columns %s" % cols)
        nums = [int(x) for x in re.findall(r'<td class="n">(\d+)</td>', t.group(1))]
        if nums != sorted(nums, reverse=True):
            fail("A33", rel, "layers not from the topmost to the core")
        for code in re.findall(r"<code>([^<]+)</code></td>\s*<td>[^<]*(?:<[^>]+>[^<]*)*?</td>\s*<td>[^<]*</td>\s*<td>[^<]*(?:<span[^>]*>[^<]*</span>)?</td>\s*<td>[^<]*(?:<span[^>]*>[^<]*</span>)?</td>\s*<td>[^<]*(?:<span[^>]*>[^<]*</span>)?</td>\s*<td><span class=\"gap\">note too long", t.group(1)):
            fail("A33", rel, "note of the layer %s is longer than 120 characters (data gap)" % code)


def check_features_panel():
    """A34: the panel Features of the dialect page has the line with the counts, the row of column names (Characteristic, Value, Notes,
    and Layer when the dialect has more than one layer), the count "(n of m entered)" on each section, and the value in code font only
    when it is a literal (one character or a code with a prefix)."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="features".*?</dialog>', text, re.S)
        if not m:
            continue
        panel = m.group(0)
        if not re.search(r"<p class=\"note\">\d+ characteristics:", panel):
            fail("A34", rel, "Features without the line with the counts")
        head = re.search(r"<thead>(.*?)</thead>", panel, re.S)
        cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
        if cols not in (["Characteristic", "Value", "Notes"], ["Characteristic", "Value", "Notes", "Layer"]):
            fail("A34", rel, "feature columns %s" % cols)
        for sec in re.findall(r'<tr class="sec"><th[^>]*>(.*?)</th></tr>', panel, re.S):
            if not re.search(r"\(\d+ of \d+ entered\)", sec):
                fail("A34", rel, "section without the count: %s" % re.sub(r"<[^>]+>", "", sec)[:50])
        for row in re.findall(r'<tr id="feature-[^"]*">(.*?)</tr>', panel, re.S):
            cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
            mv = re.match(r"\s*<code>([^<]*)</code>", cells[1]) if len(cells) > 1 else None
            if mv:
                v = html_mod.unescape(mv.group(1)).strip()
                if not (len(v) == 1 or re.fullmatch(r"(\$|&H?|0x)[0-9A-Fa-f]+", v)):
                    fail("A34", rel, "value in code font that is not a literal: %s" % v[:40])


def check_operators_panel():
    """A35: the panel Operator precedence has the columns Precedence, Class, Operators, Associativity (no column Order); one row for each
    precedence, class and associativity, highest precedence first; the classes are those of the vocabulary; the two calls of functions,
    the parentheses and the unary plus are always in the list (a grey row "not recorded" without data)."""
    classes = {"Function call", "Grouping", "Unary arithmetic", "Arithmetic", "String", "Logical", "Bitwise", "Conditional",
               "Relational", "Indirection"}
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="operators".*?</dialog>', text, re.S)
        if not m:
            continue
        panel = m.group(0)
        head = re.search(r"<thead>(.*?)</thead>", panel, re.S)
        cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
        if cols != ["Precedence", "Class", "Operators", "Associativity", "Source"]:
            fail("A35", rel, "operator columns %s" % cols)
        rows = re.findall(r"<tr[^>]*>(.*?)</tr>", re.search(r"<tbody>(.*?)</tbody>", panel, re.S).group(1), re.S)
        cells = [[html_mod.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)] for r in rows]
        seen = []
        for c in cells:
            if len(c) not in (4, 5):
                continue
            c = c[:4]                              # the fifth cell is the Source (A70)
            if c[1] not in classes:
                fail("A35", rel, "class of operators not in the vocabulary: %s" % c[1])
            seen.append(c)
        precs = [int(c[0]) for c in seen if c[0].isdigit()]
        if precs != sorted(precs, reverse=True):
            fail("A35", rel, "precedence not from the highest to the lowest: %s" % precs)
        if len({(c[0], c[1], c[3], c[2]) for c in seen}) != len(seen):
            fail("A35", rel, "two equal rows")
        if sum(1 for c in seen if c[1] == "Function call") != 2:
            fail("A35", rel, "the two rows Function call are not both in the list")
        if not any(c[1] == "Grouping" for c in seen):
            fail("A35", rel, "no row Grouping")
        if not any(c[1] == "Unary arithmetic" and re.search(r"(^|\s)\+(\s|$)", c[2]) for c in seen):
            fail("A35", rel, "no row of the unary plus")


def check_constructs_panel():
    """A36: Constructs is an optional table: its link is in the group Optional of the table bar, only when the dialect has a construct, and
    the panel is a table (Construct, Syntax, Notes, Used by)."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        nav = re.search(r'<nav class="table-bar".*?</nav>', text, re.S)
        m = re.search(r'<dialog class="panel" id="constructs".*?</dialog>', text, re.S)
        link = re.search(r'<a [^>]*href="#constructs"[^>]*>', nav.group(0)) if nav else None
        if bool(m) != bool(link):
            fail("A36", rel, "the panel Constructs and its link do not go together")
        if link and (nav.group(0).find("Optional") == -1 or nav.group(0).find("Optional") > link.start()):
            fail("A36", rel, "the link Constructs is not in the group Optional")
        if m:
            head = re.search(r"<thead>(.*?)</thead>", m.group(0), re.S)
            cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
            if cols != ["Construct", "Syntax", "Notes", "Used by"]:
                fail("A36", rel, "constructs columns %s" % cols)


def check_errors_panel():
    """A37: panel Error messages: columns [No.,] Message, Meaning, Raised by [, Layer]; numbered errors first ascending, then the ones
    without a number alphabetical; the message is the short form (no initial "?", no final " ERROR", no "IN n"; a data gap otherwise).
    The warnings (messages that do not stop the program) are a separate table with the columns Message, Behaviour (once, repeats,
    becomes error N), Meaning, Raised by [, Layer], alphabetical by message; "becomes" links to a row of the panel."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="errors".*?</dialog>', text, re.S)
        if not m:
            continue
        panel = m.group(0)
        # the final " ERROR" is a decoration only where most messages of the dialect have it (Commodore: SYNTAX ERROR); where a few have it
        # the ROM prints the word as part of the message (Dartmouth: SUBSCRIPT ERROR) and it is not a data gap (user, 2026-12-21)
        all_msgs = [html_mod.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r'<tr id="err-[^"]*">\s*(?:<td class="num">.*?</td>\s*)?<td class="nowrap">(.*?)</td>', panel, re.S)]
        suffix = bool(all_msgs) and sum(1 for x in all_msgs if x.endswith(" ERROR")) * 2 > len(all_msgs)
        short_form = lambda msg: not (msg.startswith("?") or (suffix and msg.endswith(" ERROR")) or re.search(r"\bIN (n|LINE|\w*xx)\b", msg))
        for tb in re.findall(r'<table class="errors">(.*?)</table>', panel, re.S):
            head = re.search(r"<thead>(.*?)</thead>", tb, re.S)
            cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
            core = [c for c in cols if c != "Layer"]
            with_no = "No." in cols
            if core != (["No."] if with_no else []) + ["Message", "Meaning", "Raised by"]:
                fail("A37", rel, "errors columns %s" % cols)
            rows = re.findall(r'<tr id="err-[^"]*">(.*?)</tr>', tb, re.S)
            if with_no:
                seq = []
                for r in rows:
                    num = re.search(r'<td class="num">(.*?)</td>', r, re.S)
                    v = re.sub(r"<[^>]+>", "", num.group(1)).strip() if num else ""
                    seq.append(int(v) if v.isdigit() else None)
                nums = [x for x in seq if x is not None]
                first_none = seq.index(None) if None in seq else len(seq)
                if nums != sorted(nums) or any(x is not None for x in seq[first_none:]):
                    fail("A37", rel, "errors not ordered (numbered ascending first, then unnumbered)")
            for r in rows:
                tds = re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)
                msg = html_mod.unescape(re.sub(r"<[^>]+>", "", tds[1 if with_no else 0])).strip()
                if not short_form(msg):
                    fail("A37", rel, "error message not in the short form (data gap): %s" % msg)
        ids = set(re.findall(r'<tr id="err-([^"]*)"', panel))
        for tb in re.findall(r'<table class="errors warnings">(.*?)</table>', panel, re.S):
            head = re.search(r"<thead>(.*?)</thead>", tb, re.S)
            cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
            if [c for c in cols if c != "Layer"] != ["Message", "Behaviour", "Meaning", "Raised by"]:
                fail("A37", rel, "warnings columns %s" % cols)
            msgs = []
            for r in re.findall(r'<tr id="err-[^"]*">(.*?)</tr>', tb, re.S):
                tds = re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)
                msg = html_mod.unescape(re.sub(r"<[^>]+>", "", tds[0])).strip()
                msgs.append(msg.upper())
                beh = html_mod.unescape(re.sub(r"<[^>]+>", "", tds[1])).strip()
                if not (beh in ("once", "repeats") or beh.startswith("becomes")):
                    fail("A37", rel, "warning %s: behaviour %r (once, repeats or becomes error N)" % (msg, beh))
                if "becomes an error" in beh:
                    fail("A37", rel, "warning %s: the error it becomes is not recorded (data gap)" % msg)
                for tgt in re.findall(r'href="#err-([^"]*)"', tds[1]):
                    if tgt not in ids:
                        fail("A37", rel, "warning %s: the link to the error %s leads nowhere" % (msg, tgt))
                if not short_form(msg):
                    fail("A37", rel, "warning message not in the short form (data gap): %s" % msg)
            if msgs != sorted(msgs):
                fail("A37", rel, "warnings not in alphabetical order")


def check_firmware_errors():
    """M25: sub-section Errors of a firmware section (machine page), after Commands: a counts line, the table of errors (column No. only
    when some error has a number; Message, Meaning, Raised by), "Errors that cannot be trapped" only when there are any, the table of
    warnings (Message, Behaviour, Meaning, Raised by); no column Layer; the links of Raised by lead to a command of the page and the
    links of "becomes" to an error of the page; order as in the panel of the dialect."""
    for path in sorted((SITE / "machines").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "machines/" + path.name
        ids = set(re.findall(r'id="([^"]+)"', text))
        for blk in re.findall(r'<details class="sub fw-errors">(.*?)</details>\s*(?=<details class="sub|</div>|<details class="sec)', text, re.S):
            note = re.search(r'<p class="note">(\d+) errors?(?:, (\d+) warnings?)?\.</p>', blk)
            if not note:
                fail("M25", rel, "firmware errors: counts line missing")
                continue
            n_err = n_warn = 0
            for kind, tb in re.findall(r'<table class="(errors(?: warnings)?)">(.*?)</table>', blk, re.S):
                head = re.search(r"<thead>(.*?)</thead>", tb, re.S)
                cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
                rows = re.findall(r'<tr id="fwerr-[^"]*">(.*?)</tr>', tb, re.S)
                if kind == "errors warnings":
                    n_warn += len(rows)
                    if cols != ["Message", "Behaviour", "Meaning", "Raised by"]:
                        fail("M25", rel, "firmware warnings columns %s" % cols)
                    msgs = [html_mod.unescape(re.sub(r"<[^>]+>", "", re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)[0])).strip().upper() for r in rows]
                    if msgs != sorted(msgs):
                        fail("M25", rel, "firmware warnings not in alphabetical order")
                    for r in rows:
                        beh = html_mod.unescape(re.sub(r"<[^>]+>", "", re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)[1])).strip()
                        if not (beh in ("once", "repeats") or beh.startswith("becomes")) or "becomes an error" in beh:
                            fail("M25", rel, "firmware warning behaviour %r (data gap or not valid)" % beh)
                else:
                    n_err += len(rows)
                    if [c for c in cols if c != "No."] != ["Message", "Meaning", "Raised by"]:
                        fail("M25", rel, "firmware errors columns %s" % cols)
                    if "Layer" in cols:
                        fail("M25", rel, "firmware errors: column Layer (a firmware has no layers)")
                    if "No." in cols:
                        seq = []
                        for r in rows:
                            num = re.search(r'<td class="num">(.*?)</td>', r, re.S)
                            v = re.sub(r"<[^>]+>", "", num.group(1)).strip() if num else ""
                            seq.append(int(v) if v.isdigit() else None)
                        nums = [x for x in seq if x is not None]
                        first_none = seq.index(None) if None in seq else len(seq)
                        if nums != sorted(nums) or any(x is not None for x in seq[first_none:]):
                            fail("M25", rel, "firmware errors not ordered (numbered ascending first, then unnumbered)")
            if (n_err, n_warn) != (int(note.group(1)), int(note.group(2) or 0)):
                fail("M25", rel, "firmware errors: line says %s/%s, rows %d/%d" % (note.group(1), note.group(2) or 0, n_err, n_warn))
            for tgt in re.findall(r'href="#((?:fwcmd|fwerr)-[^"]*)"', blk):
                if tgt not in ids:
                    fail("M25", rel, "firmware errors: the link #%s leads nowhere" % tgt)


def check_keywords_panel():
    """A38: panel Keywords: a counts line; columns Keyword, [Abbreviation,] Token..., Used in, [Notes,] [Layer]; a keyword without a token
    shows the grey "no token" and the count in the line agrees."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="keywords".*?</dialog>', text, re.S)
        if not m:
            continue
        panel = m.group(0)
        note = re.search(r'<p class="note">(\d+) keywords(?:, (\d+) without a token)?\.(?: <span class="gap">[^<]*</span>)?</p>', panel)
        if not note:
            fail("A38", rel, "keywords: counts line missing")
            continue
        if "abbreviations are key sequences" in panel:
            fail("A38", rel, "keywords: abbreviations that are key sequences (data gap: they belong to the keyboard codes)")
        if "[[" in re.sub(r"data-\w+='[^']*'", "", panel):          # the popup data (JSON) holds nested lists
            fail("A38", rel, "keywords: unrendered key marks [[ ]]")
        tb = re.search(r'<table class="keywords"[^>]*>(.*?)</table>', panel, re.S)
        head = re.search(r"<thead>(.*?)</thead>", tb.group(1), re.S) if tb else None
        cols = [html_mod.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), re.S)] if head else []
        if not cols or cols[0] != "Keyword" or "Used in" not in cols or not all(c.startswith("Token") or c in ("Keyword", "Abbreviation", "Typed as", "Used in", "Notes", "Layer") for c in cols):
            fail("A38", rel, "keywords columns %s" % cols)
        rows = re.findall(r"<tr(?: [^>]*)?><td>.*?</tr>", tb.group(1), re.S) if tb else []
        if int(note.group(1)) != len(rows):
            fail("A38", rel, "keywords count %s but %d rows" % (note.group(1), len(rows)))
        no_tok = sum(1 for r in rows if not re.search(r'<td class="tokens">[^<]*(<code>|<span class="gap">no token)', r) or all('no token' in c for c in re.findall(r'<td class="tokens">(.*?)</td>', r, re.S)))
        if int(note.group(2) or 0) != no_tok:
            fail("A38", rel, "keywords without a token: line says %s, rows %d" % (note.group(2) or 0, no_tok))


def check_returns_line():
    """Rule A23 (line Returns: of the Syntax section): every form of a function or operator has it; statements have none;
    a missing type or truth values are a data gap."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        cat = re.search(r'<span class="category">\s*([^<·]*?)\s*(?:·|<)', text)
        cat = html_mod.unescape(cat.group(1)).strip() if cat else ""
        lines = re.findall(r'<p class="returns">(.*?)</p>', text, flags=re.S)
        if cat in ("Function", "Operator"):
            if not lines:
                fail("A23", rel, "function or operator without the line Returns:")
            for ln in lines:
                if "type missing" in ln:
                    fail("A23", rel, "Returns: type not recorded (data gap)")
                if "values missing" in ln:
                    fail("A23", rel, "Returns: true/false values of the dialect not recorded (data gap)")
        elif lines:
            fail("A23", rel, "the line Returns: on a %s" % (cat or "page without category"))


def check_reference_numbers():
    """Rule G13 (numbers of the references, user rule of 2026-12-14): the list of the sources of a machine page is numbered 1..N
    with no gap and no duplicate; every reference [n] of an entry page is a number of that list (same number as on the machine page)."""
    sizes = {}
    for path in sorted((SITE / "machines").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        ids = [int(x) for x in re.findall(r'<tr id="source-(\d+)"', text)]
        shown = [int(x) for x in re.findall(r'<tr id="source-\d+"[^>]*><td class="num">\[(\d+)\]', text)]
        sizes[path.name] = len(ids)
        if ids != list(range(1, len(ids) + 1)) or shown != ids:
            fail("G13", str(path.relative_to(SITE)), "the numbers of the sources are not 1..%d consecutive and equal to the anchors" % len(ids))
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        for mach, n in re.findall(r'href="\.\./machines/([^"#]+)#source-(\d+)"', text):
            if mach in sizes and not 1 <= int(n) <= sizes[mach]:
                fail("G13", str(path.relative_to(SITE)), "reference [%s] is not in the list of %s (1..%d)" % (n, mach, sizes[mach]))


def check_procedure_tables():
    """Rules A12b/A12c: a procedure of the dialect page and an entry page that carry out SYS_MONITOR show the row "Monitor" with the link to the
    section of the firmware that is the monitor (not the table of the commands of the machine); no firmware recorded is a data gap."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        for m in re.finditer(r'<div class="procedure" id="proc-([^"]+)">(.*?)\n</div>', text, flags=re.S):
            if "#SYS_MONITOR" in m.group(2):
                if "<td>Monitor<br>" not in m.group(2):
                    fail("A12c", rel, "procedure %s carries out SYS_MONITOR without the row Monitor" % m.group(1))
                elif "firmware missing" in m.group(2):
                    fail("A12c", rel, "procedure %s: the monitor is not registered as firmware (data gap)" % m.group(1))
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        sec = text.split("<h2>Tables</h2>", 1)[1] if "<h2>Tables</h2>" in text else ""
        if "SYS_MONITOR" in sec:
            if "Firmware commands" in sec.split("SYS_MONITOR")[0][-200:]:
                fail("A12c", rel, "action SYS_MONITOR with the table of the firmware commands instead of the row Monitor")
            if "firmware missing" in sec:
                fail("A12c", rel, "the monitor is not registered as firmware (data gap)")


def check_containers():
    """Rule A24 (container entries): the page of a container has the section Entries (a table of the entries that belong to it, with
    links) instead of Syntax and Examples; a child has the line "Part of" with the link to its container."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if CONTAINER.search(text):
            if "<h2>Entries</h2>" not in text:
                fail("A24", rel, "container without the section Entries")
            elif "no entry belongs to it" in text:
                fail("A24", rel, "container without children (data gap: parent_id)")
            if '<section class="form">' in text or "<h2>Examples</h2>" in text:
                fail("A24", rel, "container with the sections Syntax or Examples")
        elif "<h2>Entries</h2>" in text:
            fail("A24", rel, "the section Entries on an entry that is not a container")


def check_dialect_header():
    """Rule A25 (header of the dialect page): name with the kind (BASIC dialect, version, extension, standard) of the genealogy, a
    description (a sentence, not a technical note), the facts Machines, Year, Author, Based on, Contents and Code; gaps have the tag."""
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        h1 = re.search(r'<h1><span class="entry-name">.*?</h1>', text, flags=re.S)
        if not h1:
            fail("A25", rel, "no header with name and kind")
            continue
        if "kind missing" in h1.group(0):
            fail("A25", rel, "kind of the dialect missing (not in the genealogy)")
        sub = re.search(r'<(?:div|p) class="subtitle[^"]*">(.*?)</(?:div|p)>', text, flags=re.S)
        plain = re.sub(r"<[^>]+>", "", sub.group(1)).strip() if sub else ""
        if not sub or "missing" in plain:
            fail("A25", rel, "description missing (data gap)")
        elif re.search(r"(?i)stage \d|to be (loaded|entered)|no entries yet|only the machine data", plain):
            fail("A25", rel, "the description is a work note: '%s'" % plain[:50])
        elif not plain.endswith("."):
            fail("A25", rel, "description not ending with a full stop: '%s'" % plain[:50])
        nt = re.search(r"<h2>Notes</h2>\s*<div class=\"md\">(.*?)</div>", text, flags=re.S)
        if nt:
            plain_n = re.sub(r"<[^>]+>", "", nt.group(1)).strip()
            if re.search(r"(?i)stage \d|to be (loaded|entered)|no entries yet|only the machine data|^todo", plain_n) or len(plain_n) < 25:
                fail("A25", rel, "the notes of the dialect are not informative: '%s'" % plain_n[:50])
        facts = re.search(r'<dl class="facts">(.*?)</dl>', text, flags=re.S)
        facts = facts.group(1) if facts else ""
        if not any(re.search(r"<dt>%s</dt><dd>(.*?)</dd>" % x, facts, flags=re.S) for x in ("Producer", "Developers")):
            fail("A25", rel, "neither Producer nor Developers in the header (they replace the old Author; data of the genealogy)")
        for label in ("Machines", "Year", "Based on", "Contents", "Code"):
            row = re.search(r"<dt>%s</dt><dd>(.*?)</dd>" % label, facts, flags=re.S)
            if label == "Based on" and not row and "<dt>Predecessors</dt>" in facts:
                continue                    # only revisions of the same dialect: the row Predecessors replaces it
            if not row or not row.group(1).strip():
                fail("A25", rel, "fact %s missing in the header" % label)
            elif 'class="tag warning"' in row.group(1):
                fail("A25", rel, "%s: %s (data gap)" % (label, re.sub(r"<[^>]+>", "", row.group(1)).strip()))


def check_errors_section():
    """Rule A11 (section Errors of the entry page): always there; a table Code / Error message / When, or the standard message;
    no parameter, rule or identifier of the error in the cause."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if CONTAINER.search(text) and "<h2>Errors</h2>" not in text:
            continue                              # container entry: no errors of its own (A24)
        if "<h2>Errors</h2>" not in text:
            fail("A11", rel, "no section Errors")
            continue
        sec = text.split("<h2>Errors</h2>", 1)[1]
        sec = re.split(r"<h2>|<nav class=\"entry-nav", sec, 1)[0]
        if "errors not recorded" in sec:
            fail("A11", rel, "errors not recorded (no error in entry_error and entry.no_errors = 0)")
        for m in re.finditer(r"<thead>(.*?)</thead>", sec, flags=re.S):
            cols = re.findall(r"<th[^>]*>([^<]*)</th>", m.group(1))
            if cols not in (["Code", "Error message", "When"], ["Warning message", "Behaviour", "When"]):
                fail("A11", rel, "columns of the errors table: %s" % cols)
        if re.search(r"Parameters?:|>automatic<|Form: ", sec):
            fail("A11", rel, "information that is not in the rule (parameter, automatic, Form:) in the errors table")


def check_keywords_section():
    """Rule A13 (section Keywords of the entry page): a value that is equal on several machines is written once; no
    abbreviation is "None" with a capital, never "none" in italics."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if "<h2>Keywords</h2>" not in text:
            continue
        sec = text.split("<h2>Keywords</h2>", 1)[1].split("</table>", 1)[0]
        if "<em>none</em>" in sec:
            fail("A13", rel, "abbreviation 'none' in italics (it is 'None')")
        for row in re.findall(r"<tr>(.*?)</tr>", sec, flags=re.S):
            cells = re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)
            for c in cells[1:]:
                vals = re.findall(r"<code>([^<]*)</code>", c)
                if len(vals) != len(set(vals)) and "<small>" not in c:
                    fail("A13", rel, "the same value repeated: %s" % vals[:3])


TECHNICAL = re.compile(r"\$[0-9A-Fa-f]{3,4}\b|\bROM (?:listing|routine|table)|\broutine\b|\bhandler\b|\bdisassembl|\bopcode|\bregister\b|\bstack pointer\b|\bjumps? to\b", re.I)


def check_notes_section():
    """Rule A14 (section Notes of the entry page): all the notes are in this section, as a numbered list; the features that
    apply are a table Feature / Value / Dialects; the notes are about BASIC, not about the machine code (no addresses, routines,
    registers)."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if '<h3>Notes</h3>' in text:
            fail("A14", rel, "notes outside the section Notes")
        if "<h2>Notes</h2>" not in text:
            continue
        sec = re.split(r"<h2>(?!Notes)|<nav class=\"entry-nav", text.split("<h2>Notes</h2>", 1)[1], 1)[0]
        if 'class="feature-notes"' in sec:
            fail("A14", rel, "features as a list: they are a table")
        ol = re.search(r'<ol class="form-notes">(.*?)</ol>', sec, flags=re.S)
        if ol:
            for li in re.findall(r"<li>(.*?)</li>", ol.group(1), flags=re.S):
                plain = html_mod.unescape(re.sub(r"<[^>]+>", "", re.sub(r'<span class="ref-tip">.*?</span>', "", li, flags=re.S)))
                m = TECHNICAL.search(plain)
                if m:
                    fail("A14", rel, "too technical for a note about BASIC: '%s'" % plain[max(0, m.start() - 30):m.end() + 30].replace("\n", " "))


def check_related():
    """Rule A15 (Related entries): at most 10 automatic entries (same action, same dialect), no entry twice, no entry that is also
    in the "See also" group."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if "<h2>Related entries</h2>" not in text:
            continue
        sec = re.split(r"<h2>(?!Related)|<nav class=\"entry-nav", text.split("<h2>Related entries</h2>", 1)[1], 1)[0]
        tabs = re.findall(r'<table class="related">(.*?)</table>', sec, flags=re.S)
        names = []
        for tab in tabs:
            ns = re.findall(r'<td><a href="[^"]*entries/[^"]*">([^<]*)</a></td>', tab)
            if len(ns) > 10:
                fail("A15", rel, "more than 10 related entries in a group")
            names += ns
        if len(names) != len(set(names)):
            fail("A15", rel, "an entry twice among the related ones (groups of the same action and of the sets)")
        manual = re.search(r"<h3>See also</h3>(.*?)(?:<h3>|$)", sec, flags=re.S)
        if manual:
            for n in re.findall(r'<a href="[^"]*entries/[^"]*">([^<]*)</a>', manual.group(1)):
                if n in names:
                    fail("A15", rel, "'%s' both in See also and among the entries with the same action" % n)


def check_structures():
    """Rule A16 (Structures): the entries of the statements that open or close a block (FOR, NEXT, GOSUB, RETURN, DEF FN,
    FN END) always have the section, with the blocks or the gap tag; the section follows the syntax (after Keywords, before Errors,
    Tables, Notes, Examples); no block twice; the description is a sentence."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        has = "<h2>Structures</h2>" in text
        if re.search(r'actions\.html#(FLOW_FOR|FLOW_NEXT|FLOW_GOSUB|FLOW_RETURN|FLOW_ON_GOSUB)"', text) and not has:
            fail("A16", rel, "statement that opens or closes a block without the section Structures")
        if not has:
            continue
        before = text.split("<h2>Structures</h2>", 1)[0]
        after = re.split(r"<h2>(?!Structures)", text.split("<h2>Structures</h2>", 1)[1], 1)[0]
        for h in ("Errors", "Tables", "Notes", "Examples"):
            if "<h2>%s</h2>" % h in before:
                fail("A16", rel, "section Structures after %s: it follows the syntax" % h)
        blocks = re.findall(r'<h3 class="struct-title">(.*?)</h3>\s*(?:<p class="struct-desc"><small>(.*?)</small></p>)?\s*<ol class="block-structure">(.*?)</ol>', after, flags=re.S)
        if not blocks and "structure not recorded" not in after:
            fail("A16", rel, "section Structures without blocks and without the gap tag")
        if "structure not recorded" in after:
            fail("A16", rel, "structure not recorded (data gap)")
        seen = set()
        for title, desc, parts in blocks:
            key = (re.sub(r"<small>.*", "", title, flags=re.S).strip(), parts)
            if key in seen:
                fail("A16", rel, "structure '%s' shown twice" % key[0])
            seen.add(key)
            if desc and not re.search(r"[.!?]\s*$", re.sub(r"<[^>]+>", "", desc).strip()):
                fail("A16", rel, "description of '%s' is not a sentence" % key[0])


def check_examples():
    """Rule A17 (Examples): every form has at least one example, at most 4 for each form, no two examples with the same code;
    each example has a caption (a sentence, not generic, not long), the line "Works in", the listing in the listing format and the
    output as a dialogue."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if CONTAINER.search(text):
            continue                              # container entry: no forms, no examples (A24)
        if "<h2>Examples</h2>" not in text:
            fail("A17", rel, "no section Examples")
            continue
        sec = re.split(r"<h2>(?!Examples)", text.split("<h2>Examples</h2>", 1)[1], 1)[0]
        if "no example" in sec:
            fail("A17", rel, "no example for a form (data gap)")
        codes = []
        for grp in re.split(r'<h3 class="ex-form">', sec):
            figs = re.findall(r'<figure class="example">(.*?)</figure>', grp, flags=re.S)
            if len(figs) > 4:
                fail("A17", rel, "%d examples for one form: at most 4" % len(figs))
            for f in figs:
                code = re.search(r'<pre class="listing">(.*?)</pre>', f, flags=re.S)
                if not code:
                    fail("A17", rel, "an example without the listing format")
                    continue
                if code.group(1) in codes:
                    fail("A17", rel, "two examples with the same code")
                codes.append(code.group(1))
                if "Works in:" not in f:
                    fail("A17", rel, "an example without 'Works in'")
                if '<pre class="output"' in f or 'class="output"' in f:
                    fail("A17", rel, "output of an example not as a dialogue")
                if re.search(r"Source: (?!<a class=\"ref\"|<span class=\"ref\")", f):
                    fail("A17", rel, "source of an example written as text: it is the reference [n]")
                cap = re.search(r"<figcaption>(.*?)</figcaption>", f, flags=re.S)
                if not cap or "missing description" in cap.group(1):
                    fail("A17", rel, "an example without caption (data gap)")
                    continue
                c = re.sub(r'<span class="ref-tip">.*?</span>', "", cap.group(1), flags=re.S)
                c = re.sub(r"<small>.*?</small>|<[^>]+>", "", c, flags=re.S).strip()
                if re.fullmatch(r"(\[\d+\][\s,.]*(p\.\s*\S+)?)+", c):
                    fail("A17", rel, "the caption is only a source reference (data gap: description missing)")
                elif not re.search(r"[.!?]$", re.sub(r"(\s*\[\d+\])+$", "", c)):          # a closing reference [n] after the full stop is fine
                    fail("A17", rel, "caption without full stop: '%s'" % c[:40])
                if len(c) > 200:
                    fail("A17", rel, "caption too long (%d characters)" % len(c))
                if re.match(r"(?i)(an? )?(simple )?example\b|this (example|program) (shows|demonstrates)|shows how", c):
                    fail("A17", rel, "generic caption: '%s'" % c[:40])


def check_sources_section():
    """Rule A18 (Sources): the section is always present; a table Ref./Source/Where with the reference [n] of each source (the
    same number as in the Syntax section), in increasing order; "no source" and "page missing" are data gaps."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if "<h2>Sources</h2>" not in text:
            fail("A18", rel, "no section Sources")
            continue
        sec = re.split(r"<nav class=\"entry-nav", text.split("<h2>Sources</h2>", 1)[1], 1)[0]
        if "no source" in sec:
            fail("A18", rel, "no source (data gap)")
            continue
        if "<ul>" in sec:
            fail("A18", rel, "sources as a list: the rule is a table")
        nums = [int(n) for n in re.findall(r'<td><(?:a|span) class="ref"[^>]*>\[(\d+)\]', sec)]
        if nums != sorted(nums):
            fail("A18", rel, "sources not in the order of their numbers")
        if len(nums) != len(re.findall(r"<tr><td>", sec)):
            fail("A18", rel, "a source without the reference [n]")
        if "page missing" in sec:
            fail("A18", rel, "page missing (data gap)")


ENTRY_ORDER = ["Syntax", "Equivalents in other dialects", "Effect", "Keywords", "Structures", "Errors", "Tables", "Notes", "Examples",
               "Related entries", "Sources"]


def check_section_order():
    """Rule A19 (order of the sections of the entry page): the syntax (one section for each form), Equivalents (or Effect),
    Keywords, Structures, Errors, Tables, Notes, Examples, Related entries, Sources."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        body = text.split("</header>", 1)[-1] if "</header>" in text else text
        last, last_name = -1, ""
        for h in re.findall(r"<h2[^>]*>(.*?)</h2>", body, flags=re.S):
            h = re.sub(r"<[^>]+>", "", h).strip()
            name = h if h in ENTRY_ORDER else "Syntax"
            i = ENTRY_ORDER.index(name)
            if name == "Effect":
                i = ENTRY_ORDER.index("Equivalents in other dialects")
            if i < last:
                fail("A19", rel, "section '%s' after '%s': the order is %s" % (h, last_name, ", ".join(ENTRY_ORDER)))
                break
            last, last_name = i, h


def check_layer_chain():
    """Rule A20 (layers of the entry): the row Layer shows the name without the code; the chain of the entries that redefine one
    another is one table (this page highlighted, the others linked); no old boxes; "differences not described" is a data gap."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        m = re.search(r"<dt>Layer</dt><dd>(.*?)</dd>", text, flags=re.S)
        if not m:
            fail("A20", rel, "no row Layer")
        elif "<code>" in m.group(1):
            fail("A20", rel, "the row Layer shows the code of the layer")
        if re.search(r"Redefines <a|Redefined in a later layer|replaced by <a", text):
            fail("A20", rel, "old boxes of the layers: the chain is the table")
        if 'class="eq-table layer-chain"' in text:
            tab = text.split('class="eq-table layer-chain"', 1)[1].split("</table>", 1)[0]
            if tab.count('class="here"') != 1:
                fail("A20", rel, "the chain must highlight this page once")
            if "differences not described" in tab:
                fail("A20", rel, "differences not described (data gap)")


NO_VALUE_RELATION = re.compile(r"Returns:</strong>\s*no value; usable only in the condition of IF")


def check_operators():
    """Rule A21 (operators): the class only in the header (no line "Class:"), the precedence in the facts as "n, left to right"
    with the link to the table; an operator without precedence has the tag "missing" (data gap), except the parentheses."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if re.search(r"<strong>Class:</strong>|<strong>Precedence:</strong>", text):
            fail("A21", rel, "class or precedence under the syntax: they are in the header and in the facts")
        m = re.search(r"<dt>Precedence</dt><dd>(.*?)</dd>", text, flags=re.S)
        if m and NO_VALUE_RELATION.search(text):
            continue                              # relations only inside IF (returns_value = 0): no precedence by design
        if m:
            body = re.sub(r"<small>.*?</small>", "", m.group(1), flags=re.S)
            if "missing" in body and not NO_VALUE_RELATION.search(text):
                fail("A21", rel, "operator without precedence (data gap)")
            elif not re.search(r"\d+(, (left|right) to (right|left))?", body):
                fail("A21", rel, "precedence not written as 'n, left to right'")


def check_entry_nav():
    """Rule A22 (navigation between the entries): one block at the top and one at the bottom; an entry in several dialects has a
    table (one row for the dialects with the same neighbours, alphabetical by family), an entry in one dialect has a bar."""
    for path in sorted((SITE / "entries").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        navs = re.findall(r'<nav class="entry-nav entry-nav-(top|bottom)( entry-nav-table)?"', text)
        if not navs:
            continue
        if sorted(w for w, _ in navs) != ["bottom", "top"]:
            fail("A22", rel, "navigation blocks: %d (one at the top and one at the bottom)" % len(navs))
            continue
        top = re.search(r'<nav class="entry-nav entry-nav-top( entry-nav-table)?".*?</nav>', text, flags=re.S).group(0)
        rows = re.findall(r"<tr>(.*?)</tr>", top, flags=re.S)
        if len(rows) != len(set(re.sub(r"<td class=\"dia\">.*?</td>", "", r, flags=re.S) for r in rows)):
            fail("A22", rel, "two rows with the same neighbours")
        fams = [re.sub(r"<[^>]+>", "", re.search(r'<td class="dia">(.*?)</td>', r, flags=re.S).group(1)).strip() for r in rows]
        if fams != sorted(fams):
            fail("A22", rel, "rows of the navigation not in the alphabetical order of the family")


def check_all_pages():
    for path in SITE.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if re.search(r"Source: (?!<a class=\"ref\"|<span class=\"ref\")", text):
            fail("A8b", str(path.relative_to(SITE)), "source written as text: it is the reference [n]")
        for m in re.finditer(r'<a class="tk" href="([^"]*)"([^>]*)>', text):
            if not (m.group(1).startswith("../entries/") or m.group(1) == "#keywords"):
                fail("A5", str(path.relative_to(SITE)), "a keyword of the token grid leads to '%s': an entry or the keywords table" % m.group(1))
            if "Used in" in m.group(2) and m.group(1).startswith("#") and "data-panel" not in m.group(2):
                fail("A5", str(path.relative_to(SITE)), "link to the keywords table without data-panel")
        if re.search(r'href="[^"]*keywords/', text):
            fail("A5", str(path.relative_to(SITE)), "a link to a page of keywords: the site has none")
        if re.search(r'<summary[^>]*>\s*(<[^>]+>\s*)*(More|more)\b', text) or re.search(r'class="[^"]*\bmore\b', text):
            fail("T1", str(path.relative_to(SITE)), "a 'More' toggle is not allowed")


def check_evidence_marks():
    """A48/A54: a reliability mark is the letter M, I or T in a circle (filled when verified); a mark with no letter is the tick of a verified
    row with no evidence; the marks of the three letters carry data-ev; the glyph grids draw no empty T (tested is the usual case there).
    A46: the cell typed as a token carries a title. A53: the Control codes table has the column Long name and no key caps in the names.
    Also reads the database: a verified row with no evidence is a data anomaly."""
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if rel == "reliability.html":          # the explanation page draws samples of the marks, with no popup
            continue
        for m in re.finditer(r'<span class="evm([^"]*)"([^>]*)>([^<]*)</span>', text):
            cls, attrs, letter = m.group(1), m.group(2), m.group(3).strip()
            ev = re.search(r'data-ev="([^"]*)"', attrs)
            if not ev:
                fail("A54", rel, "a reliability mark without data-ev")
                continue
            if ev.group(1) in ("M", "I", "T") and letter != ev.group(1):
                fail("A54", rel, "mark %s shows the letter '%s'" % (ev.group(1), letter))
            if ev.group(1) == "V" and (letter != "\u2713" and letter != "&#10003;" or "evm-v" not in cls):
                fail("A54", rel, "the mark of a verified row with no evidence is a filled circle with a tick")
        if re.search(r'class="evm evm-(manual|tested|inferred)"|class="evm-v"', text):
            fail("A54", rel, "old shape of the reliability mark (square, dashed, tick)")
        for m in re.finditer(r'<td class="g-[^"]*"[^>]*>(.*?)</td>', text, re.S):
            if re.search(r'<span class="evm" data-ev="T"', m.group(1)):
                fail("A54", rel, "empty T in a glyph cell: a tested, not verified code has no mark")
                break
        for m in re.finditer(r'<span class="via-tok"([^>]*)>', text):
            if "title=" not in m.group(1):
                fail("A46", rel, "the mark of a code typed as a token has no title")
                break
    for path in sorted((SITE / "dialects").glob("*.html")):
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        i = text.find('<table class="control-codes">')
        if i < 0:
            continue
        head = text[i:text.find("</thead>", i)]
        if "<th>Name</th>" in head or ("<th>Long name</th>" not in head and "<th>Name" in head):
            fail("A53", "dialects/" + path.name, "the Control codes table has the column Name: it is Short name (when some row has one) and Long name")
        body = text[i:text.find("</table>", i)]
        if re.search(r'<td class="s-name"><kbd>', body):
            fail("A53", "dialects/" + path.name, "the short name of a control code is plain text, not key caps")
    import sqlite3
    dbp = ROOT / "basic2basic.db"
    if dbp.exists():
        try:
            c = sqlite3.connect("file:%s?mode=ro" % dbp, uri=True)
            for (t,) in c.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall():
                cols = [r[1] for r in c.execute("PRAGMA table_info(%s)" % t)]
                if "verified" in cols and "evidence" in cols:
                    n = c.execute("SELECT COUNT(*) FROM %s WHERE verified = 1 AND evidence IS NULL" % t).fetchone()[0]
                    if n:
                        fail("A54", "database", "%s: %d row(s) verified with no evidence" % (t, n))
            c.close()
        except sqlite3.Error:
            pass


def check_fact_sources():
    """A57: a source chip of a table row (class "ref" with a title) shows [N] with N a number and a title that is not empty; the popups
    carry "src" as a list of [label, tip] pairs; a tip does not repeat the same place twice (page and location with the same text)."""
    import html as _h
    import json as _j
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        for m in re.finditer(r'<span class="ref" tabindex="0" title="([^"]*)">\[([^\]]*)\]</span>', text):
            if not m.group(2).isdigit() or not m.group(1).strip():
                fail("A57", rel, "source chip [%s] without a number or without a tip" % m.group(2))
            parts = [x.strip() for x in _h.unescape(m.group(1)).split(" \u00b7 ")]
            if len(parts) > 1 and parts[-1] == parts[-2]:
                fail("A57", rel, "the place of a source is shown twice: %s" % parts[-1])
        for m in re.finditer(r"data-(?:pop|kpop)='([^']*)'", text):
            try:
                data = _j.loads(_h.unescape(m.group(1)))
            except ValueError:
                continue
            stack = [data]
            while stack:
                x = stack.pop()
                if isinstance(x, dict):
                    if "src" in x and not all(isinstance(r, list) and len(r) == 2 and all(isinstance(t, str) for t in r) for r in x["src"]):
                        fail("A57", rel, "popup src is not a list of [label, tip]")
                    stack.extend(x.values())
                elif isinstance(x, list):
                    stack.extend(x)


def check_keyboard_hardware():
    """A63: a keyboard with hardware data has the "Hardware code" view first and open; the cells of that view carry a code, a position or "no code"
    (never the text None); a key of the view has its hardware lines first in the popup; a View menu entry marked keycap is never the hardware one."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        for um in re.finditer(r'<div class="keyplanes" data-main="(\d+)">(.*?)(?=<div class="keyplanes"|<p class="note legend">|$)', text, re.S):
            body = um.group(2)
            opts = re.findall(r'<option value="(\d+)"[^>]*>([^<]*)</option>', body)
            has_hw = 'class="hwv"' in body
            if has_hw:
                if not opts or opts[0][1] != "Hardware code" or um.group(1) != "0":
                    fail("A63", rel, "keyboard with hardware cells whose first and open view is not 'Hardware code'")
                if any(n == "Hardware code (keycap)" for _, n in opts):
                    fail("A63", rel, "the hardware view is marked as the keycap view")
            for cm in re.finditer(r'<div class="kd ([^"]*)"[^>]*data-kpop=\'([^\']*)\'[^>]*>(.*?)</div>', body, re.S):
                if "None" in cm.group(3):
                    fail("A63", rel, "key cell with the text None")
                if 'class="hwv"' in cm.group(3) and "k-nocode" not in cm.group(1):          # a key with no code ("no code") has no hardware lines
                    try:
                        data = _j.loads(_h.unescape(cm.group(2)))
                    except ValueError:
                        fail("A63", rel, "key popup that is not JSON")
                        continue
                    if not data.get("hw"):
                        fail("A63", rel, "key %s: a hardware cell with no hardware lines in the popup" % data.get("k"))


def check_token_popups():
    """A64: every used cell of a Token codes grid has a popup (data-tpop, JSON, with the byte and one block for each use), no tooltip (title),
    the mark x n only with several uses, and the circle of the reliability when a use has evidence."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        for tm in re.finditer(r'<table class="tokgrid"[^>]*>(.*?)</table>', text, re.S):
            for m in re.finditer(r'<td class="(t-used|t-unimpl|t-internal)"([^>]*)>(.*?)</td>', tm.group(1), re.S):
                if " title=" in m.group(2):
                    fail("A64", rel, "token cell with a tooltip")
                pm = re.search(r"data-tpop='([^']*)'", m.group(2))
                if not pm:
                    fail("A64", rel, "token cell without popup")
                    continue
                try:
                    data = _j.loads(_h.unescape(pm.group(1)))
                except ValueError:
                    fail("A64", rel, "token popup that is not JSON")
                    continue
                n = len(data.get("u", []))
                has_x = "tk-n" in m.group(3)
                if has_x != (n > 1):
                    fail("A64", rel, "byte %s: %d uses and the mark x n %s" % (data.get("c"), n, "present" if has_x else "missing"))
                if any(u.get("e") for u in data.get("u", [])) and 'class="evm' not in m.group(3):
                    fail("A64", rel, "byte %s: evidence without a circle in the cell" % data.get("c"))


def check_colour_grids():
    """A66: the colours and palettes are grids of cells (button.cc), not tables: every cell has a popup (data-colpop, JSON, with the name,
    the colour code and the RGB), no tooltip, a circle exactly when the popup has evidence; a palette row has one line with its statement
    and no video-chip text after a semicolon; in the panel Procedures the title has the circle and no tag 'to verify', and every step has
    the circle when it has evidence."""
    import html as _h
    import json as _j
    pages = sorted(SITE.glob("dialects/*.html")) + sorted(SITE.glob("machines/*.html"))
    for path in pages:
        if path.name.endswith("-diagnostics.html"):
            continue
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if re.search(r'<table class="small palette">', text):
            fail("A66", rel, "palette drawn as a table")
        for m in re.finditer(r'<button type="button" class="cc" data-colpop=\'([^\']*)\'([^>]*)>(.*?)</button>', text, re.S):
            if " title=" in m.group(2):
                fail("A66", rel, "colour cell with a tooltip")
            try:
                data = _j.loads(_h.unescape(m.group(1)))
            except ValueError:
                fail("A66", rel, "colour popup that is not JSON")
                continue
            for k in ("n", "c", "rgb"):
                if k not in data:
                    fail("A66", rel, "colour popup without '%s'" % k)
            if bool(data.get("e")) != ('class="evm' in m.group(3)):
                fail("A66", rel, "colour %s: evidence and circle disagree" % data.get("n"))
            if ";" in (data.get("p") or "") or "COLB" in (data.get("p") or ""):
                fail("A66", rel, "palette statement with the video-chip text: %s" % data.get("p"))
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        pm = re.search(r'<dialog class="panel" id="procedures".*?</dialog>', text, re.S)
        if not pm:
            continue
        for h in re.findall(r'<div class="procedure" id="proc-[^"]*">\s*<h3>(.*?)</h3>', pm.group(0), re.S):
            if "to verify" in h:
                fail("A66", rel, "procedure title with the tag 'to verify'")
        for t in re.findall(r'<table class="proc-steps">(.*?)</table>', pm.group(0), re.S):
            for tr in re.findall(r"<tr><td class=\"n\">.*?</tr>", t, re.S):
                if "to verify" in tr:
                    fail("A66", rel, "step with the tag 'to verify'")


def check_layers_gaps():
    """A67: in the panel Layers a value that is not entered (year, developers of a layer that is not the core) is the gap 'missing', never 'to verify'."""
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        m = re.search(r'<table class="layer-table">.*?</table>', text, re.S)
        if m and "to verify" in m.group(0):
            fail("A67", "dialects/" + path.name, "panel Layers with the gap 'to verify' (it is 'missing')")


def check_ev_summary():
    """A68: the panel Features opens with the summary line (p.ev-summary): the circles M, T, I with their counts that are not zero, then
    'verified n of m (p %)'; n is the number of filled circles of the rows of the table, and the old '... to verify' count is gone."""
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<dialog class="panel" id="features".*?</dialog>', text, re.S)
        if not m:
            continue
        panel = m.group(0)
        sm = re.search(r'<p class="ev-summary">(.*?)</p>', panel, re.S)
        if not sm:
            fail("A68", rel, "panel Features without the summary line")
            continue
        vm = re.search(r"verified (\d+) of (\d+) \((\d+) %\)", sm.group(1))
        if not vm:
            fail("A68", rel, "summary line without 'verified n of m (p %)'")
            continue
        rows = re.findall(r'<tr id="feature-[^"]*">(.*?)</tr>', panel, re.S)
        entered = [r for r in rows if 'class="gap">not entered' not in r]
        filled = sum(1 for r in entered if 'class="evm evm-v"' in r)
        if (int(vm.group(1)), int(vm.group(2))) != (filled, len(entered)):
            fail("A68", rel, "summary %s of %s, the table has %d of %d" % (vm.group(1), vm.group(2), filled, len(entered)))
        if 'class="tag warning">to verify' in panel:
            fail("A68", rel, "a value of the panel Features with the tag 'to verify' beside its circle")
        if re.search(r"\d+ to verify\.", panel.split("<table", 1)[0]):
            fail("A68", rel, "panel Features still counts 'to verify' in its introduction")


def check_keyword_rows():
    """A69: every row of the panel Keywords has a popup (data-kwpop, JSON, with the keyword), no tooltip on the row, the circle exactly
    when the popup has evidence, and the summary line agrees with the table (the filled circles and the rows)."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        pm = re.search(r'<dialog class="panel" id="keywords".*?</dialog>', text, re.S)
        if not pm:
            continue
        rows = re.findall(r"<tr class=\"kwrow\"[^>]*data-kwpop='([^']*)'[^>]*>(.*?)</tr>", pm.group(0), re.S)
        for raw, body in rows:
            try:
                data = _j.loads(_h.unescape(raw))
            except ValueError:
                fail("A69", rel, "keyword popup that is not JSON")
                continue
            if "k" not in data:
                fail("A69", rel, "keyword popup without the keyword")
            if bool(data.get("e")) != ('class="evm' in body):
                fail("A69", rel, "keyword %s: evidence and circle disagree" % data.get("k"))
        sm = re.search(r"verified (\d+) of (\d+) \((\d+) %\)", pm.group(0))
        if rows and not sm:
            fail("A69", rel, "panel Keywords without the summary line")
        elif sm and (int(sm.group(1)), int(sm.group(2))) != (sum(1 for _, b in rows if 'class="evm evm-v"' in b), len(rows)):
            fail("A69", rel, "summary line %s of %s and %d rows" % (sm.group(1), sm.group(2), len(rows)))


def check_operator_rows():
    """A70: the panel Operator precedence has the summary line, the column Source, a popup on every row that has an operator (data-oppop,
    JSON), the circle exactly for the operators that have evidence, and the associativity written in full (never a bare 'not applicable'
    or 'left to right')."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        pm = re.search(r'<dialog class="panel" id="operators".*?</dialog>', text, re.S)
        if not pm:
            continue
        panel = pm.group(0)
        if not re.search(r'<p class="ev-summary">', panel):
            fail("A70", rel, "panel Operator precedence without the summary line")
        heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", panel, re.S)]
        if heads != ["Precedence", "Class", "Operators", "Associativity", "Source"]:
            fail("A70", rel, "operator columns %s" % heads)
        for raw in re.findall(r"data-oppop='([^']*)'", panel):
            try:
                blocks = _j.loads(_h.unescape(raw))
            except ValueError:
                fail("A70", rel, "operator popup that is not JSON")
                continue
            if not blocks or any("o" not in b or "a" not in b for b in blocks):
                fail("A70", rel, "operator popup without operator or associativity")
        if re.search(r"<td>(left to right|right to left|not applicable)</td>", panel):
            fail("A70", rel, "associativity without the word 'associativity'")


def check_datatype_rows():
    """A71: the panel Data types has the summary line, the column Source, a popup on every row (data-dtpop, JSON with the name),
    the circle after the standard type and no 'to verify' tag."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        pm = re.search(r'<dialog class="panel" id="types".*?</dialog>', text, re.S)
        if not pm:
            continue
        panel = pm.group(0)
        tm = re.search(r'<table class="datatypes".*?</table>', panel, re.S)
        if not tm:
            continue
        if not re.search(r'<p class="ev-summary">', panel):
            fail("A71", rel, "panel Data types without the summary line")
        heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", tm.group(0), re.S)]
        if not heads or heads[0] != "Standard type" or heads[-1] != "Source":
            fail("A71", rel, "data type columns %s" % heads)
        rows = re.findall(r"<tr class=\"dtrow\"[^>]*data-dtpop='([^']*)'", tm.group(0))
        if len(rows) != len(re.findall(r"<tr", tm.group(0))) - 1:
            fail("A71", rel, "data type row without popup")
        for raw in rows:
            try:
                if "n" not in _j.loads(_h.unescape(raw)):
                    fail("A71", rel, "data type popup without name")
            except ValueError:
                fail("A71", rel, "data type popup that is not JSON")
        if "to verify" in tm.group(0):
            fail("A71", rel, "tag 'to verify' in the Data types table")


def check_error_rows():
    """A72: the panel Error messages has the summary line, the column Source before Layer, the circle after every message and a popup on
    every row (data-erpop, JSON with the message)."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        pm = re.search(r'<dialog class="panel" id="errors".*?</dialog>', text, re.S)
        if not pm:
            continue
        panel = pm.group(0)
        if not re.search(r'<p class="ev-summary">', panel):
            fail("A72", rel, "panel Error messages without the summary line")
        for tm in re.findall(r'<table class="errors[^"]*".*?</table>', panel, re.S):
            heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", tm, re.S)]
            if "Source" not in heads or heads.index("Source") != heads.index("Raised by") + 1:
                fail("A72", rel, "error columns %s" % heads)
            raws = re.findall(r"data-erpop='([^']*)'", tm)
            if len(raws) != len(re.findall(r"<tr", tm)) - 1:
                fail("A72", rel, "error row without popup")
            for raw in raws:
                try:
                    if "n" not in _j.loads(_h.unescape(raw)):
                        fail("A72", rel, "error popup without message")
                except ValueError:
                    fail("A72", rel, "error popup that is not JSON")


def check_music_notes():
    """A73: every table of musical notes has Note, a column of generating values, Equal (Hz), the frequencies (one column or PAL and NTSC),
    Notes and Ev.; the percentage beside a frequency agrees with the equal-tempered frequency of the row (A4 = 440 Hz)."""
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        pm = re.search(r'<dialog class="panel" id="notes".*?</dialog>', text, re.S)
        if not pm:
            continue
        for tm in re.findall(r'<table class="notes".*?</table>', pm.group(0), re.S):
            heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", tm, re.S)]
            freq = heads[3:-2]
            if heads[0] != "Note" or heads[2] != "Equal (Hz)" or freq not in (["Frequency (Hz)"], ["PAL (Hz)", "NTSC (Hz)"]) or heads[-2:] != ["Notes", "Ev."]:
                fail("A73", rel, "musical notes columns %s" % heads)
                continue
            for tr in re.findall(r"<tr>.*?</tr>", tm.split("<tbody>", 1)[1], re.S):
                cells = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
                try:
                    eq = float(re.sub(r"<[^>]+>", "", cells[2]))
                except ValueError:
                    continue
                for c in cells[3:3 + len(freq)]:
                    m = re.match(r"\s*([0-9.eE+-]+)\s*<small class=\"delta\">([+\u2212]?)([0-9.]+) %</small>", c)
                    if not m:
                        continue
                    pct = (float(m.group(1)) / eq - 1) * 100
                    shown = float(m.group(3)) * (-1 if m.group(2) == "\u2212" else 1)
                    if abs(pct - shown) > 0.06:
                        fail("A73", rel, "difference %s %% of %s Hz against %.2f Hz is %.2f %%" % (shown, m.group(1), eq, pct))


def check_ready_section():
    """A77: every Gaps page has the section "Ready for your verification" (its number is the sum of the counts of its areas, not part of the
    total); the Progress page shows the same number in the row of the dialect."""
    prog = (SITE / "progress.html").read_text(encoding="utf-8") if (SITE / "progress.html").exists() else ""
    for path in sorted((SITE / "dialects").glob("*-diagnostics.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<h2 id="ready">Ready for your verification <small>(\d+)</small></h2>(.*?)(?=<h2|</main>)', text, re.S)
        if not m:
            fail("A77", rel, "section Ready for your verification missing")
            continue
        areas = [int(x) for x in re.findall(r"<details class=\"ready-area\"><summary>[^<]*<small>(\d+)</small>", m.group(2))]
        if sum(areas) != int(m.group(1)):
            fail("A77", rel, "the areas add up to %d, the section says %s" % (sum(areas), m.group(1)))
        code = path.name[:-len("-diagnostics.html")]
        row = re.search(r'<details class="psys" id="D-%s">(.*?)</details>' % re.escape(code), prog, re.S)
        if row:
            pm = re.search(r"Ready for your verification: ([\d,]+)", row.group(1))
            if int(m.group(1)) and (not pm or int(pm.group(1).replace(",", "")) != int(m.group(1))):
                fail("A77", rel, "Progress shows %s, the Gaps page %s" % (pm.group(1) if pm else "nothing", m.group(1)))
        tot = re.search(r"<th>Total</th><th class=\"num\">(\d+)</th>", text)
        if tot and re.search(r"<td><a href=\"#ready\">", text):
            fail("A77", rel, "Ready for your verification must not be a row of the summary table (it is not part of the total)")


def check_above_section():
    """A78: a Gaps page that has the section "Above ceiling" shows its number as the sum of the areas, not as a row of the summary table;
    the Progress row shows the same number (a dialect without facts above the ceiling has neither)."""
    prog = (SITE / "progress.html").read_text(encoding="utf-8") if (SITE / "progress.html").exists() else ""
    for path in sorted((SITE / "dialects").glob("*-diagnostics.html")):
        text = path.read_text(encoding="utf-8")
        rel = "dialects/" + path.name
        m = re.search(r'<h2 id="above">Above ceiling <small>(\d+)</small></h2>(.*?)(?=<h2|</main>)', text, re.S)
        code = path.name[:-len("-diagnostics.html")]
        row = re.search(r'<details class="psys" id="D-%s">(.*?)</details>' % re.escape(code), prog, re.S)
        pm = re.search(r"Above ceiling: ([\d,]+) to fix", row.group(1)) if row else None
        if not m:
            if pm:
                fail("A78", rel, "Progress shows facts above the ceiling, the Gaps page has no section")
            continue
        areas = [int(x) for x in re.findall(r"<details class=\"ready-area\"><summary>[^<]*<small>(\d+)</small>", m.group(2))]
        if sum(areas) != int(m.group(1)):
            fail("A78", rel, "the areas add up to %d, the section says %s" % (sum(areas), m.group(1)))
        if row and (not pm or int(pm.group(1).replace(",", "")) != int(m.group(1))):
            fail("A78", rel, "Progress shows %s, the Gaps page %s" % (pm.group(1) if pm else "nothing", m.group(1)))


def check_progress_page():
    """A75: the Progress page has both views, a row with a bar for every system, the quadratura line, and its links point to pages that exist."""
    f = SITE / "progress.html"
    if not f.exists():
        fail("A75", "progress.html", "page missing")
        return
    h = f.read_text(encoding="utf-8")
    for need in ('id="missing"', 'id="done"', 'id="ptabs"', "static/progress.js"):
        if need not in h:
            fail("A75", "progress.html", "missing " + need)
    m = re.search(r"([\d,]+) facts in ([\d,]+) attributed, (\d+) unattributed", h)
    if not m:
        fail("A75", "progress.html", "the line with the facts, the attributed and the unattributed is missing")
    elif int(m.group(1).replace(",", "")) - int(m.group(2).replace(",", "")) != int(m.group(3)):
        fail("A75", "progress.html", "facts - attributed is not the unattributed")
    if "Unregistered tables:" not in h:
        fail("A75", "progress.html", "the line Unregistered tables is missing")
    systems = re.findall(r'<details class="psys" id="([DM]-[^"]+)">(.*?)</details>', h, re.S)
    if not systems:
        fail("A75", "progress.html", "no system row")
    for ident, body in systems:
        if 'class="pbar"' not in body or "<table" not in body:
            fail("A75", "progress.html", "row %s has no bar or no table of the areas" % ident)
        w = [float(x) for x in re.findall(r'<i class="p[imt]" style="width:([\d.]+)%"', body)]
        if len(w) != 3 or sum(w) > 100.05:
            fail("A75", "progress.html", "row %s: the three widths of the bar are %s" % (ident, w))
    if (SITE / "entries").exists():
        for href in set(re.findall(r'href="((?:\.\./)*(?:entries|dialects|machines)/[^"#]+)"', h)):
            if not (SITE / href).exists():
                fail("A75", "progress.html", "link to a page that does not exist: " + href)


def check_fact_tables():
    """A75: every table with `evidence` and `verified` is registered in progress.AREA_OF and reaches a dialect or a machine; the counts of the
    Progress page add up (every fact is counted once). Prints the tables to register; reads the database, not the site."""
    import sqlite3
    sys.path.insert(0, str(ROOT))
    import progress
    db = ROOT / "basic2basic.db"
    if not db.exists():
        return
    conn = sqlite3.connect(db)
    res = progress.compute(conn)
    for t in res["unregistered"]:
        fail("A75", "progress", "Unregistered tables: the table %s has evidence and verified but no area in progress.AREA_OF" % t)
    total = sum(res["total"].values())
    expected = sum(conn.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0] for t in progress.fact_tables(conn))
    if total != expected:
        fail("A75", "progress", "facts counted %d, rows in the tables %d" % (total, expected))
    for t, n in sorted(res["unattributed"].items()):
        print("Progress: %d facts of %s reach no dialect or machine" % (n, t))


def check_action_marks():
    """A74: on an entry page the circle of the link to the action stands after the name of the action and before the tag 'partial'; the
    popup of a code of the Character codes grid shows the long name only when it differs from the name."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("entries/*.html")):
        text = path.read_text(encoding="utf-8")
        for p in re.findall(r'<div class="action">\s*<p>(.*?)</p>', text, re.S):
            if 'class="evm' in p and 'class="tag">partial' in p and p.index('class="evm') > p.index('class="tag">partial'):
                fail("A74", "entries/" + path.name, "circle of the action after the tag partial")
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        for raw in re.findall(r"data-pop='([^']*)'", text):
            try:
                d = _j.loads(_h.unescape(raw))
            except ValueError:
                continue
            if d.get("ln") and d["ln"] == d.get("t"):
                fail("A74", "dialects/" + path.name, "long name equal to the name in the popup of code %s" % d.get("c"))


def check_memory_map():
    """A65: the map of the areas (div.memmap) has no text None, never two gaps in a row, and no gap at its ends; the legend follows it."""
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        for m in re.finditer(r'<div class="memmap"[^>]*>(.*?)</div>\n(?:<div class="memmap-un">.*?</div>\n)?<p class="note legend">', text, re.S):
            body = m.group(1)
            if "None" in body:
                fail("A65", rel, "memory map with the text None")
            kinds = re.findall(r'<div class="(mm-gap|mm-seg)', body)
            if not kinds or kinds[0] == "mm-gap" or kinds[-1] == "mm-gap" or "mm-gap" in [a for a, b in zip(kinds, kinds[1:]) if a == b]:
                fail("A65", rel, "memory map with a gap at an end or two gaps in a row")
        if 'class="memmap"' in text and text.count('class="memmap"') != text.count("Areas in memory order, from the pointers"):
            fail("A65", rel, "memory map without its legend")


def check_screen_and_primary():
    """A61, A62: the cells of the Screen codes grids (popup with "sk", a hardware code shows a name, a mark for MANUAL/INFERRED rows, no "None");
    the roles of the Character codes popups (primary or secondary; a secondary names its primary, which is another code; "not typable" only
    without keys); the Diagnostics pages have the table of the primary and secondary codes."""
    import html as _h
    import json as _j
    for path in sorted(SITE.glob("dialects/*.html")):
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(SITE))
        if path.name.endswith("-diagnostics.html"):
            if "Primary and secondary codes" not in text:
                fail("A62", rel, "Diagnostics without the table of the primary and secondary codes")
            continue
        for tm in re.finditer(r'<table class="glyphs screengrid"[^>]*>(.*?)</table>', text, re.S):
            for m in re.finditer(r'<td class="([^"]*)" data-pop=\'([^\']*)\'>(.*?)</td>', tm.group(1), re.S):
                try:
                    data = _j.loads(_h.unescape(m.group(2)))
                except ValueError:
                    fail("A61", rel, "screen cell with a popup that is not JSON")
                    continue
                body = m.group(3)
                if data.get("sk") != 1:
                    fail("A61", rel, "screen code %s: popup without the flag of a screen code" % data.get("c"))
                if "None" in body:
                    fail("A61", rel, "screen code %s: the text None in the cell" % data.get("c"))
                if "g-control" in m.group(1) and not re.search(r'<span class="token[^"]*">[^<]+</span>', body):
                    fail("A61", rel, "screen code %s: a hardware code without name or hex code in the cell" % data.get("c"))
                if data.get("ev") in ("m", "i") and 'class="evm' not in body:
                    fail("A61", rel, "screen code %s: evidence %s without a mark in the cell" % (data.get("c"), data["ev"]))
                if data.get("same") and re.search(r"(^|[ ,-])%d($|[ ,-])" % data["c"], data["same"]):
                    fail("A61", rel, "screen code %s: 'Same glyph as' names the code itself" % data["c"])
        for m in re.finditer(r"data-pop='([^']*)'", text):
            try:
                data = _j.loads(_h.unescape(m.group(1)))
            except ValueError:
                continue
            if data.get("sk"):
                continue
            role = data.get("role")
            if role and role not in ("primary", "secondary"):
                fail("A62", rel, "code %s: unknown role %s" % (data.get("c"), role))
            if role == "secondary" and (data.get("prim") is None or data.get("prim") == data.get("c")):
                fail("A62", rel, "code %s: a secondary code without a primary, or its own primary" % data.get("c"))
            if data.get("ntyp") and (role != "secondary" or data.get("typed")):
                fail("A62", rel, "code %s: 'not typable' on a code that is not secondary or has keys" % data.get("c"))


def check_place_and_features():
    """A50: place_text writes "p. 52", "p. 102, 103 · sec. 3", a location alone without "p.", keeps a page that starts with an abbreviation and
    shows a location equal to the page once. A49: group_features joins the dialects with the same feature and value in one line, names the
    dialects only when they are not all those of the entry, and marks the line unverified when some row is. Pages: no "p. p." and no "None"."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("build_site_t", ROOT / "build_site.py")
    bs = importlib.util.module_from_spec(spec)
    saved = sys.argv
    sys.argv = ["x"]
    try:
        spec.loader.exec_module(bs)
    finally:
        sys.argv = saved
    cases = [((52, None), "p. 52"), (("102, 103", "sec. 3"), "p. 102, 103 \u00b7 sec. 3"), ((None, "@ $0E00"), "@ $0E00"),
             (("App. II", None), "App. II"), (("App. II", "App. II"), "App. II"), ((None, None), "")]
    for (page, loc), want in cases:
        got = bs.place_text(page, loc)
        if got != want:
            fail("A50", "build_site.py", "place_text(%r, %r) = %r, expected %r" % (page, loc, got, want))

    class Fake:
        def feature_text(self, kind, value):
            return value
    rows = [{"feature_kind_id": 1, "value": "A", "code": "X", "name": "Kind", "dialect_id": 1, "dialect": {"id": 1}, "verified": 1},
            {"feature_kind_id": 1, "value": "A", "code": "X", "name": "Kind", "dialect_id": 2, "dialect": {"id": 2}, "verified": 0},
            {"feature_kind_id": 1, "value": "B", "code": "X", "name": "Kind", "dialect_id": 3, "dialect": {"id": 3}, "verified": 1}]
    out = bs.group_features(Fake(), rows, [1, 2, 3])
    if len(out) != 2:
        fail("A49", "build_site.py", "group_features: %d lines instead of 2 (same feature and value is one line)" % len(out))
    else:
        a = [g for g in out if g["value"] == "A"][0]
        b = [g for g in out if g["value"] == "B"][0]
        if len(a["dialects"]) != 2 or a["verified"] or a["all_dialects"]:
            fail("A49", "build_site.py", "group_features: line of A (two dialects, not verified, not all) is wrong")
        if not b["verified"] or b["all_dialects"]:
            fail("A49", "build_site.py", "group_features: line of B is wrong")
    for path in sorted(SITE.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        if re.search(r"\bp\. p\.|\bp\. None\b|\u00b7 None\b", text):
            fail("A50", str(path.relative_to(SITE)), "a place of a source with 'p. p.' or 'None'")


def check_refs():
    """G6: the pages cited in a reference are in its tip, never in the running text."""
    for sub in ("machines", "dialects"):
        for path in (SITE / sub).glob("*.html"):
            text = re.sub(r'<span class="ref-tip">.*?</span>(?:</span>|</a>)', "</span>", path.read_text(encoding="utf-8"), flags=re.S)
            text = re.sub(r"<code[^>]*>.*?</code>|<[^>]+>", "", text, flags=re.S)
            m2 = re.search(r"\[\[[^\[\]]{1,24}\]\]", text)
            if m2:
                fail("G7", "%s/%s" % (sub, path.name), "key not turned into a key cap: '%s'" % m2.group(0))
            m = re.search(r"\[\d+\][,;]?\s*(?:pp?|ch|chapter|sect?|section)\.?\s*\d+", text)
            if m:
                fail("G6", "%s/%s" % (sub, path.name), "pages in the running text: '%s'" % m.group(0))


def check_css():
    css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
    m = re.search(r"\.readable\s*\{([^}]*)\}", css)
    if m and "max-width" in m.group(1):
        fail("T2", "style.css", ".readable must not have a max-width")
    if ".ref:hover .ref-tip" not in css:
        fail("G6", "style.css", "the details of a reference must show when the cursor is over it")
    if "table-layout: fixed" not in css.split("table.palette", 1)[-1][:200]:
        fail("M23", "style.css", "the palette table must have a fixed layout (columns of the same width, header aligned)")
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
    check_audit()
    check_entries()
    check_syntax_section()
    check_errors_section()
    check_returns_line()
    check_table_bar()
    check_type_panels()
    check_character_panel()
    check_keyboard_panel()
    check_procedures_panel()
    check_editing_panel()
    check_layers_panel()
    check_features_panel()
    check_operators_panel()
    check_constructs_panel()
    check_errors_panel()
    check_firmware_errors()
    check_keywords_panel()
    check_reference_placement()
    check_reference_numbers()
    check_procedure_tables()
    check_containers()
    check_dialect_header()
    check_keywords_section()
    check_notes_section()
    check_related()
    check_structures()
    check_examples()
    check_sources_section()
    check_section_order()
    check_layer_chain()
    check_operators()
    check_entry_nav()
    check_machine_links()
    check_nested_links()
    check_titles()
    check_source_numbers()
    check_css()
    check_actions()
    check_evidence_marks()
    check_fact_sources()
    check_screen_and_primary()
    check_keyboard_hardware()
    check_token_popups()
    check_memory_map()
    check_colour_grids()
    check_layers_gaps()
    check_ev_summary()
    check_keyword_rows()
    check_operator_rows()
    check_datatype_rows()
    check_error_rows()
    check_music_notes()
    check_action_marks()
    check_progress_page()
    check_ready_section()
    check_above_section()
    check_fact_tables()
    check_place_and_features()
    for f in FAILS:
        print(f)
    print("%d violation(s) in %d machine page(s)" % (len(FAILS), len(mpages)) if FAILS else "OK (%d machine pages)" % len(mpages))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
