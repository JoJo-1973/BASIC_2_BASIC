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
        if subs != SUBS:
            fail("M3", name, "%s: sub-sections %s, expected %s" % (s["id"], subs, SUBS))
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
    for bad, rule in (("Grammar of the line", "M6"), ("Unicode coverage of the character sets", "M9"),
                      ("Hardware tables", "M9")):
        if bad in text:
            fail(rule, name, "'%s' must not appear on the machine page" % bad)


def check_all_pages():
    for path in SITE.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if re.search(r'<summary[^>]*>\s*(<[^>]+>\s*)*(More|more)\b', text) or re.search(r'class="[^"]*\bmore\b', text):
            fail("T1", str(path.relative_to(SITE)), "a 'More' toggle is not allowed")


def check_css():
    css = (ROOT / "static" / "style.css").read_text(encoding="utf-8")
    m = re.search(r"\.readable\s*\{([^}]*)\}", css)
    if m and "max-width" in m.group(1):
        fail("T2", "style.css", ".readable must not have a max-width")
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
    check_all_pages()
    check_css()
    check_actions()
    for f in FAILS:
        print(f)
    print("%d violation(s) in %d machine page(s)" % (len(FAILS), len(mpages)) if FAILS else "OK (%d machine pages)" % len(mpages))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
