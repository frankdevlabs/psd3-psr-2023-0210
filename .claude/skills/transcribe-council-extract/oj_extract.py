#!/usr/bin/env python3
"""Turn the XHTML of an Official Journal act into the Markdown used in extracts/.

Use this for ADOPTED acts (extracts/adopted/, extracts/implementation/). It reads the
structure of the Official Journal file, so no text is retyped. Stdlib only.

Get the XHTML from the Publications Office (no WAF):
  curl -sL -H 'Accept: application/xhtml+xml' -H 'Accept-Language: eng' \
       https://publications.europa.eu/resource/celex/32022R2554 -o act.html

Usage:
  python3 oj_extract.py act.html --list                 # articles, recitals, annexes
  python3 oj_extract.py act.html --articles 28-30       # Markdown on stdout
  python3 oj_extract.py act.html --recitals
  python3 oj_extract.py act.html --annexes [I,II]

Left out: numbered footnotes and their references. Kept: notes with an asterisk, because
they are part of a quoted amendment.
"""
import argparse
import re
import sys
import xml.etree.ElementTree as ET

ROMAN = r"[IVXLC]+"


def cls(e):
    return (e.get("class") or "").split()


def tag(e):
    return e.tag.split("}")[-1] if isinstance(e.tag, str) else ""


def esc(s):
    return re.sub(r"([*_<\[\]])", r"\\\1", s)


def text(e):
    """Inline text of an element, without numbered footnote references."""
    out = [e.text or ""]
    for c in e:
        i = c.get("id") or ""
        if tag(c) == "a" and i.startswith("ntc") and not i.startswith("ntc*"):
            pass
        elif tag(c) in ("table", "div"):
            pass
        elif tag(c) == "br":
            out.append(" ")
        elif tag(c) == "img":
            out.append("[formula or image in source]")
        else:
            out.append(text(c))
        out.append(c.tail or "")
    return "".join(out)


def clean(s):
    s = re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
    return re.sub(r" ([,.;:)])(?=\s|$|[’”])", r"\1", s)


def rows(t):
    for c in t:
        if tag(c) in ("tbody", "thead"):
            yield from rows(c)
        elif tag(c) == "tr":
            r = [d for d in c if tag(d) in ("td", "th")]
            if len(r) == 3 and not clean("".join(r[0].itertext())) and len(clean("".join(r[1].itertext()))) <= 9:
                r = r[1:]                                            # empty indent column of a nested list
            yield r


def alltext(e):
    return clean(" ".join(b[1] for b in blocks(e)))


def is_list(t):
    if "oj-table" in cls(t):
        return False
    rr = list(rows(t))
    return bool(rr) and all(len(r) == 2 for r in rr) and all(len(clean("".join(r[0].itertext()))) <= 9 for r in rr)


def blocks(e, depth=0):
    """Yield (kind, text, depth) for everything below e, in document order."""
    for c in e:
        k = tag(c)
        if k == "p":
            if "oj-note" in cls(c):
                a = next(iter(c), None)
                if a is None or not (a.get("id") or "").startswith("ntr*"):
                    continue
            s = clean(text(c))
            if s:
                yield (next((x for x in cls(c) if x.startswith("oj-")), "p"), s, depth)
        elif k == "table":
            if is_list(c):
                for r in rows(c):
                    m = clean("".join(r[0].itertext()))
                    inner = list(blocks(r[1], depth + 1))
                    if inner and inner[0][0] != "table" and inner[0][2] == depth + 1:
                        yield ("li", m + " " + inner[0][1], depth)
                        yield from inner[1:]
                    else:
                        yield ("li", m, depth)
                        yield from inner
            else:
                yield ("table", c, depth)
        elif k == "div" and "oj-enumeration-spacing" in cls(c):      # number and text in separate inline parts
            s = clean(" ".join("".join(text(x)) for x in c if tag(x) in ("p", "span")))
            if s:
                yield ("oj-normal", s, depth)
            for x in c:
                if tag(x) not in ("p", "span"):
                    yield from blocks([x], depth)
        elif k == "span" and not any(tag(x) in ("p", "table", "div") for x in c.iter()):   # bare text in a cell
            s = clean(text(c))
            if s:
                yield ("oj-normal", s, depth)
        elif k in ("div", "span", "a", "td", "tbody", "tr"):
            yield from blocks(c, depth)


def cell(td):
    parts = []
    for k, s, d in blocks(td):
        if k == "table":
            for r in rows(s):
                parts.append(" / ".join(cell(x) for x in r))
        else:
            parts.append("&emsp;" * d + esc(s).replace("|", "\\|"))
    return "<br>".join(p for p in parts if p)


def md_table(t):
    rr = [[(cell(td), int(td.get("colspan") or 1)) for td in r] for r in rows(t)]
    rr = [[x for s, n in r for x in [s] + [""] * (n - 1)] for r in rr if r]
    if not rr:
        return []
    w = max(map(len, rr))
    rr = [r + [""] * (w - len(r)) for r in rr]
    return ["| " + " | ".join(rr[0]) + " |", "|" + "---|" * w] + ["| " + " | ".join(r) + " |" for r in rr[1:]]


def render(bs, anchor=None):
    """Blocks to blockquoted Markdown; anchors on numbered paragraphs or, without them, on points."""
    bs = list(bs)
    numbered = any(k != "table" and k != "li" and d == 0 and re.match(r"\d+[a-z]?\. ", s) for k, s, d in bs)
    out, seen = [], set()
    for k, s, d in bs:
        if k == "table":
            out += ["", *md_table(s), ""]
            continue
        a = ""
        if anchor and d == 0:
            m = re.match(r"(\d+[a-z]?)\. ", s) if k != "li" else None
            if not m and not numbered and k == "li":
                m = re.match(r"\(?(\d+|[a-z]{1,2})\)? ", s)
            if m and m.group(1) not in seen:
                seen.add(m.group(1))
                a = f'<a id="{anchor}-{m.group(1)}"></a>'
        if k in ("oj-ti-grseq-1", "oj-doc-ti"):
            out += ["", f"**{esc(s)}**", ""]
            continue
        if out and out[-1].startswith(">"):
            out.append(">")
        body = esc(s)
        if re.match(r"\d+\. ", body) and not a:
            body = body.replace(". ", "\\. ", 1)
        out.append("> " + "&emsp;" * d + a + body)
    res = []
    for line in out:
        if line == "" and (not res or res[-1] == ""):
            continue
        res.append(line)
    return res


class Act:
    def __init__(self, path):
        raw = open(path, encoding="utf8").read()
        raw = re.sub(r"<!DOCTYPE[^>]*>", "", raw)
        raw = raw.replace("&nbsp;", "\xa0")
        self.root = ET.fromstring(raw)
        self.articles, self.recitals, self.annexes = {}, {}, {}
        self.heading = {}
        cur = []
        for e in self.root.iter():
            i, c = e.get("id") or "", cls(e)
            if "oj-ti-section-1" in c or "oj-ti-section-2" in c:
                s = clean("".join(e.itertext()))
                if "oj-ti-section-1" in c:
                    cur = ([s] if re.match("CHAPTER|TITLE", s) else [x for x in cur if re.match("CHAPTER|TITLE", x)] + [s])
                elif cur:
                    cur[-1] += " — " + s
            elif re.fullmatch(r"art_\d+[a-z]?", i):
                self.articles[i[4:]] = e
                self.heading[i[4:]] = list(cur)
            elif re.fullmatch(r"rct_\d+", i):
                self.recitals[int(i[4:])] = e
            elif re.fullmatch(r"anx_\w+", i):
                self.annexes[i[4:]] = e
        if not self.articles:                          # older markup without ids
            sys.exit("no article ids found in this file")

    def article(self, n):
        e = self.articles[n]
        title = next((clean(text(p)) for p in e.iter() if "oj-sti-art" in cls(p)), "")
        body = list(blocks(e))
        for k in ("oj-ti-art", "oj-sti-art"):          # drop only the article's own heading,
            i = next((i for i, b in enumerate(body) if b[0] == k), None)   # not one in quoted text
            if i is not None and i < 3:
                del body[i]
        return title, body


def expand(spec):
    for part in spec.split(","):
        a, _, b = part.partition("-")
        yield from (str(x) for x in range(int(a), int(b or a) + 1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--articles")
    ap.add_argument("--recitals", action="store_true")
    ap.add_argument("--annexes", nargs="?", const="all")
    o = ap.parse_args()
    act = Act(o.file)
    if o.list:
        print(f"{len(act.articles)} articles, {len(act.recitals)} recitals, {len(act.annexes)} annexes")
        for n in act.articles:
            print(f"  Article {n} — {act.article(n)[0]}  [{' / '.join(act.heading[n])}]")
        return
    out = []
    if o.recitals:
        for n, e in act.recitals.items():
            out += [f'<a id="recital-{n}"></a>', "", *render(blocks(e)), ""]
    if o.articles:
        last = None
        for n in expand(o.articles):
            title, body = act.article(n)
            if act.heading[n] != last:
                last = act.heading[n]
                if last:
                    out += [f"_{esc(' / '.join(last))}_", ""]
            out += [f'<a id="article-{n}"></a>', "", f"## Article {n}" + (f" — {esc(title)}" if title else ""), "",
                    *render(body, f"article-{n}"), ""]
    if o.annexes:
        want = None if o.annexes == "all" else o.annexes.split(",")
        for n, e in act.annexes.items():
            if want and n not in want:
                continue
            bs = list(blocks(e))
            heads = [b[1] for b in bs if b[0] == "oj-doc-ti"][:2]
            first = {id(b) for b in [b for b in bs if b[0] == "oj-doc-ti"][:2]}
            a = "annex" if n == "1" and len(act.annexes) == 1 else f"annex-{n.lower()}"
            out += [f'<a id="{a}"></a>', "", "## " + esc(" — ".join(heads)), "",
                    *render(b for b in bs if id(b) not in first), ""]
    print("\n".join(out).rstrip() + "\n")


if __name__ == "__main__":
    main()
