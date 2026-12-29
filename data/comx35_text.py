"""BASIC 2 BASIC - COMX-35: free texts carry no evidence word (rule of docs/rules/extraction-checklist.md, General rules, point 4).

The site shows the marks of the columns `evidence` and `verified`, so INFERRED / TESTED / MANUAL in a note are redundant. clean_text() drops the word
and keeps what is not the label (the emulator, the battery, the reference). The prefixes "Manual text:" and "Manual message:" of the error
descriptions are dropped too (the source is in the column `source`). The source names inside a sentence ("manual A.2 gives...") are not touched.
"""
import re

SOURCE_REFS = True
TEXT_COLUMNS = {"notes", "description", "cause", "action", "difference_notes"}


def _cap(s):
    return s[:1].upper() + s[1:]


# --- source citations (A26, docs/site/style-entry-page.md): a manual is cited as `text. [n] sec. 5.2`, never named in free text -------------
LAYER_MANUAL = {500001: 2, 510002: 2, 530003: 30101, 550001: 6, 550002: 30102, 560001: 60002, 570001: 70002, 580001: 80002, 590001: 90002}
_NAMED = [  # phrase -> (source number, word that replaces it)
    (r"(?:[Tt]he )?Superboard manual", 30102, "the source"),
    (r"(?:[Tt]he )?(?:[Dd]utch )?DOS manual|(?:[Tt]he )?DOS [Tt]echnical [Mm]anual", 6, "the source"),
    (r"(?:[Tt]he )?[Dd]utch manual", 50004, "the Dutch source"),
    (r"(?:[Tt]he )?[Bb]ox manual", 70002, "the source"),
    (r"(?:[Tt]he )?[Tt]echnical [Mm]anual", 4, "the source"),
    (r"(?:[Tt]he )?[Mm]anual A\.2", 2, "the source"),
    (r"(?:[Tt]he )?(?:[A-Z][\w&]* )?[Mm]anual\b", None, "the source"),   # the default manual of the layer
]
_LOC = re.compile(r"^\s*(?:\((p{1,2})\. ?([\d-]+)\)|(p{1,2})\. ?([\d-]+))")


def _src_refs(t, default):
    """Replace the manual names inside a sentence by "the source" and put the numbered reference at the end of the sentence."""
    t = re.sub(r"(\[\d+\](?: (?:App\. [A-Z][\d.]*|sec\. [\d.]+|pp?\. [\d-]+))?)\s+(?=[A-Z`(])", "\\1\x00", t)
    sents = [x for part in re.split(r"(?<=[.!?])\s+(?=[A-Z`(])", t) for x in part.split("\x00")]
    out = []
    for sent in sents:
        refs = []
        if "not in the folder" in sent:      # the document named is not one of the sources: nothing to cite
            out.append(sent)
            continue
        if re.search(r"\[\d+\]", sent):   # the sentence already carries its numbered reference: drop the manual name
            sent = re.sub(r"\s+(?:of|in|from|by) (?:the )?(?:Dutch |Superboard |DOS |box |technical )?manual", "", sent)
            sent = re.sub(r"\b(?:[Tt]he )?(?:Dutch |Superboard |DOS |box |technical )?[Mm]anuals\b", "the sources", sent)
            sent = re.sub(r"\b(?:[Tt]he )?(?:[A-Z][\w&]* )?[Mm]anual\b", lambda m: "The source" if m.group(0)[0] in "TM" and m.start() == 0 else "the source", sent)
            out.append(sent)
            continue
        for pat, num, word in _NAMED:
            def sub(m, pat=pat, num=num, word=word):
                n = num if num is not None else default
                tail = sent[m.end():]
                loc = ""
                mm = re.match(r"\s*\(?(pp?)\. ?(\d+(?:-\d+)?)\)?", tail)
                if mm and word != "the source" or mm:
                    loc = " %s %s" % ("pp." if "-" in mm.group(2) else "p.", mm.group(2)) if mm else ""
                a2 = " App. A.2" if "A.2" in m.group(0) else ""
                refs.append("[%d]%s%s" % (n, a2, loc))
                cap = m.group(0)[:1].isupper() or sent.startswith(m.group(0))
                return (word[:1].upper() + word[1:]) if cap else word
            sent2 = re.sub(pat, sub, sent)
            if sent2 != sent:
                sent = sent2
        sent = re.sub(r"\b[Bb]oth manuals\b", "Both sources", sent)
        sent = re.sub(r"\bthe manuals\b", "the sources", sent)
        if refs:
            sent = re.sub(r"\s*\((?:pp?\. ?[\d-]+)\)", "", sent)
            sent = re.sub(r"(the (?:Dutch )?source)\s+pp?\. ?[\d-]+", r"\1", sent)
            seen = []
            for r in refs:
                if r not in seen and not (sent.rstrip(".").endswith(r)):
                    seen.append(r)
            body = sent.rstrip()
            if not body.endswith((".", "!", "?")):
                body += "."
            sent = body + (" " + " ".join(seen) if seen else "")
        out.append(sent)
    return " ".join(out)


def clean_text(s, default_src=2, refs=True):
    if not isinstance(s, str):
        return s
    if s in ("INFERRED", "TESTED", "MANUAL"):   # a value of the column evidence, not a text
        return s
    t = s
    t = re.sub(r"^Manual (?:text|message): ", "", t)
    if refs and SOURCE_REFS:
        t = re.sub(r"^Manual A\.2 \(([^)]*)\)\.?", lambda m: m.group(1)[:1].upper() + m.group(1)[1:] + ". [2] App. A.2", t)
    t = re.sub(r"\s*\((?:INFERRED|TESTED|MANUAL)\)", "", t)
    t = re.sub(r"\bTESTED\s+(?:on|in)\s+(?:the\s+)?Emma(?:\s+02)?\b", "on Emma 02", t)
    t = re.sub(r"\bTESTED\s+with\s+", "with ", t)
    t = re.sub(r"\bINFERRED\s+from\b", "from", t)
    t = re.sub(r"\b(?:INFERRED|TESTED|MANUAL)\b[:,]?\s*", "", t)
    t = re.sub(r"\s+([.,;:])", r"\1", t)
    t = re.sub(r"  +", " ", t).strip()
    t = re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), t)
    t = re.sub(r"\bno manual or ROM\b", "no document or ROM", t)
    t = re.sub(r"\bhas no manual in the folder\b", "has no document in the folder", t)
    if SOURCE_REFS and refs and re.search(r"[Mm]anual", t):   # off: the source names stay in the free text until the schema change that moves them (user, 2026-12-27)
        t = _src_refs(t, default_src)
    return t


def clean_values(values, table=None):
    d = LAYER_MANUAL.get(values.get("layer_id"), 2)
    if table == "source":       # a source describes itself: its notes name the manual and keep the file names
        return {k: (clean_text(v, d, refs=False) if k in TEXT_COLUMNS else v) for k, v in values.items()}
    return {k: (clean_text(v, d) if k in TEXT_COLUMNS else v) for k, v in values.items()}
