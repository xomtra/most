#!/usr/bin/env python3
"""Check profile tags [P1]-[P5] in the MOST methodology texts (chapter 4.7).

Counts tags per chapter in the Czech and English text, compares the counts
between the languages and with the generated list in chapter 4.7.
Exit code 0 = match, 1 = mismatch. With --write the list in both texts is
regenerated from the tags (the counts must still match between languages).
Backticked tags (`[P1]`) and the generated list itself are ignored.
"""
import re
import sys
from collections import Counter
from pathlib import Path

TAG = re.compile(r"(?<!`)\[P([1-5])\](?!`)")
HEADING = re.compile(r"^(#{2,3}) (\d+(?:\.\d+)?)\.?\s")
START = "<!-- profily:začátek -->"
END = "<!-- profily:konec -->"
START_EN = "<!-- profiles:start -->"
END_EN = "<!-- profiles:end -->"


def split_list(text, start, end):
    """Return (text without the generated list, list body or None)."""
    if text.count(start) != 1 or text.count(end) != 1:
        return text, None
    a = text.index(start) + len(start)
    b = text.index(end)
    if b < a:
        return text, None
    return text[:a] + text[b:], text[a:b]


def count_tags(text):
    counts = Counter()
    section = "0"
    fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
            continue
        if not fence:
            m = HEADING.match(line)
            if m:
                section = m.group(2)
        for t in TAG.findall(line):
            counts[(section, "P" + t)] += 1
    return counts


def render(counts):
    def key(item):
        (sec, prof), _ = item
        return tuple(int(x) for x in sec.split(".")), prof
    lines = [f"- {sec}: {prof} ×{n}" for (sec, prof), n in sorted(counts.items(), key=key)]
    return "\n" + "\n".join(lines) + "\n"


def parse(body):
    counts = Counter()
    for line in body.strip().splitlines():
        m = re.fullmatch(r"- (\d+(?:\.\d+)?): (P[1-5]) ×(\d+)", line.strip())
        if not m:
            raise ValueError(f"unreadable line in list: {line!r}")
        counts[(m.group(1), m.group(2))] += int(m.group(3))
    return counts


def check(cz_text, en_text):
    """Return a list of error messages (empty = OK)."""
    errors = []
    cz_rest, cz_body = split_list(cz_text, START, END)
    en_rest, en_body = split_list(en_text, START_EN, END_EN)
    if cz_body is None:
        errors.append("CZ: generated list markers missing or duplicated")
    if en_body is None:
        errors.append("EN: generated list markers missing or duplicated")
    if errors:
        return errors
    cz, en = count_tags(cz_rest), count_tags(en_rest)
    for k in sorted(set(cz) | set(en)):
        if cz[k] != en[k]:
            errors.append(f"{k[0]} {k[1]}: CZ {cz[k]} × EN {en[k]}")
    for lang, body, counts in (("CZ", cz_body, cz), ("EN", en_body, en)):
        try:
            listed = parse(body)
        except ValueError as e:
            errors.append(f"{lang}: {e}")
            continue
        for k in sorted(set(listed) | set(counts)):
            if listed[k] != counts[k]:
                errors.append(f"{lang} list {k[0]} {k[1]}: listed {listed[k]} × tagged {counts[k]}")
    return errors


def main(argv):
    root = Path(__file__).resolve().parent.parent
    cz_files = sorted(root.glob("metodika-ai-assisted-vyvoje-v*.md"))
    en_files = sorted(root.glob("ai-assisted-development-methodology-v*.md"))
    if len(cz_files) != 1 or len(en_files) != 1:
        print("expected exactly one CZ and one EN methodology file in the root")
        return 1
    cz_text = cz_files[0].read_text(encoding="utf-8")
    en_text = en_files[0].read_text(encoding="utf-8")
    if "--write" in argv:
        cz_rest, _ = split_list(cz_text, START, END)
        en_rest, _ = split_list(en_text, START_EN, END_EN)
        if count_tags(cz_rest) != count_tags(en_rest):
            print("CZ and EN tags differ; fix the texts first")
            for e in check(cz_text, en_text):
                print(e)
            return 1
        body = render(count_tags(cz_rest))
        for f, text, s, e in ((cz_files[0], cz_text, START, END), (en_files[0], en_text, START_EN, END_EN)):
            a = text.index(s) + len(s)
            b = text.index(e)
            f.write_text(text[:a] + body + text[b:], encoding="utf-8")
    errors = check(cz_files[0].read_text(encoding="utf-8"), en_files[0].read_text(encoding="utf-8"))
    for e in errors:
        print(e)
    print("profile tags: OK" if not errors else f"profile tags: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
