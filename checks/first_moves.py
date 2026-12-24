"""Check that every persona has its own first move. Standard library only; reads the skills, changes nothing.

  python -I -B checks/first_moves.py              exit 1 and one line per fault
  python -I -B checks/first_moves.py --selftest   plants each fault and makes sure it is caught

A persona passes when its SKILL.md has one "## Your First Move" section, before "## Mindset And First Principles", with
a bold title, a line that puts the move before any A/B test, a **Do:** and a **Dissent:**, in at most MAX_WORDS words.
No two personas may share a title, and no two may use mostly the same words for what they do or for their dissent.
"""
import itertools
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_WORDS = 110
ALIKE = 0.35          # share of words in common (common words left out) from which two moves count as the same one
SECTION = re.compile(r"^## Your First Move\n(.*?)(?=^## )", re.M | re.S)
SHAPE = re.compile(r"\n\*\*(?P<title>[^*]+)\.\*\* Make this move before you propose any A/B test\.\n\n- \*\*Do:\*\* (?P<do>.+?)\n- \*\*Dissent:\*\* (?P<dissent>.+?)\n\n", re.S)
COMMON = set("a an and any are as at before but by do each every for from has have hold if in is it its more no not of on one only or others "
             "so than that the them then this to two until what when which who with you your".split())


def words(text):
    return {w for w in re.findall(r"[a-z]+", text.lower()) if w not in COMMON}


def faults(personas):
    """personas: {name: text of its SKILL.md}. Returns one sentence per fault."""
    out, moves = [], {}
    for name, text in sorted(personas.items()):
        found = SECTION.findall(text)
        if len(found) != 1:
            out.append(f"{name}: {len(found)} sections called 'Your First Move', not 1")
            continue
        if text.index("## Your First Move") > text.find("## Mindset And First Principles"):
            out.append(f"{name}: the first move does not stand before the mindset section")
        m = SHAPE.fullmatch(found[0])
        if not m:
            out.append(f"{name}: the section needs a bold title, the line about A/B tests, a Do and a Dissent")
            continue
        n = len(found[0].split())
        if n > MAX_WORDS:
            out.append(f"{name}: {n} words, more than {MAX_WORDS}")
        moves[name] = m.groupdict()
    for a, b in itertools.combinations(sorted(moves), 2):
        if moves[a]["title"].lower() == moves[b]["title"].lower():
            out.append(f"{a} and {b}: the same title")
        for part in ("do", "dissent"):
            x, y = words(moves[a][part]), words(moves[b][part])
            share = len(x & y) / max(1, min(len(x), len(y)))
            if share >= ALIKE:
                out.append(f"{a} and {b}: {share:.0%} of the words of one {part} are in the other")
    return out


def read():
    return {f.parent.name: f.read_text(encoding="utf8") for f in (ROOT / "skills").glob("*/SKILL.md")}


def selftest():
    good = read()
    a, b = "statistician", "probabilist"
    move = SECTION.search(good[a])[0]
    plants = {
        "the skills as they are": (good, None),
        "a section left out": ({**good, a: good[a].replace(move, "")}, "0 sections"),
        "a second section": ({**good, a: good[a].replace(move, move * 2)}, "2 sections"),
        "no dissent": ({**good, a: good[a].replace("**Dissent:**", "**Note:**")}, "needs a bold title"),
        "an A/B test first": ({**good, a: good[a].replace("before you propose any A/B test", "after the A/B test")}, "needs a bold title"),
        "too long": ({**good, a: good[a].replace("**Do:** ", "**Do:** " + "word " * MAX_WORDS)}, "more than"),
        "after the mindset": ({**good, a: good[a].replace(move, "").replace("## How You Frame A Problem", move + "## How You Frame A Problem")}, "does not stand before"),
        "one persona's move given to another": ({**good, b: good[b].replace(SECTION.search(good[b])[0], move)}, "the same title"),
        "the same move under another title": ({**good, b: good[b].replace(SECTION.search(good[b])[0], move.replace("Measure the noise", "Look at the noise"))}, "of the words"),
    }
    bad = 0
    for name, (personas, want) in plants.items():
        got = faults(personas)
        ok = not got if want is None else any(want in x for x in got)
        bad += not ok
        print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  got: {got}"))
    print("SELFTEST " + ("PASS" if not bad else f"FAIL ({bad})"))
    return 1 if bad else 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    personas = read()
    found = faults(personas)
    print("\n".join(found) if found else f"FIRST MOVES OK: {len(personas)} personas, no two alike")
    return 1 if found or not personas else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
