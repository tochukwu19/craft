#!/usr/bin/env python3
"""Advisory style lint for pm-brief drafts (markdown).

Usage: python3 lint_brief.py <brief.md>     (or pipe the draft on stdin)

Flags phrases and patterns from style.md that make a brief read as generated
or corporate. Advisory only: it always exits 0. The Appendix section and HTML
comments are skipped. The template's fixed bold labels are allowed.
"""
import re
import statistics
import sys

BANNED = [
    # inflated verbs / adjectives
    "delve", "delves", "delving", "leverage", "leveraged", "leverages", "leveraging", "utilize", "utilise",
    "utilizing", "utilized", "streamline", "streamlined", "streamlines", "empower", "empowers", "unlock",
    "unlocks", "unlocked", "elevate", "elevates", "foster", "fostering", "robust", "seamless",
    "seamlessly", "cutting-edge", "game-changer", "game changer", "holistic",
    "synergy", "synergies", "best-in-class", "world-class", "comprehensive",
    "pivotal", "transformative",
    # filler openers / hedges
    "it's worth noting", "it is worth noting", "it's important to note",
    "it is important to note", "importantly,", "notably,", "essentially,",
    "basically,", "in today's fast-paced", "when it comes to",
    "at the end of the day", "moving forward,", "going forward,",
    # chatbot framing
    "here's the thing", "let's dive in", "dive into", "let's break it down",
    "great question", "i hope this helps", "happy to help", "in summary",
    "in conclusion", "to sum up", "overall,",
    # vague quantities
    "significantly", "a number of", "various",
]
CONSTRUCTIONS = [
    (r"\bnot (just|only) [^.]{1,60}?,? but\b", "'not just X, but Y' construction"),
    (r"\bisn't just\b", "'isn't just' construction"),
    (r"\bwhether you're\b", "'whether you're A or B' construction"),
]
ALLOWED_BOLD = re.compile(
    r"^(For:|Option [A-Z]\b.*|We recommend:?|If we don't hear back.*|Decisions needed by:|Date:)$",
    re.I,
)
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅❌]")


def strip_comments(text):
    return re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)


def main():
    raw = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    lines = strip_comments(raw).split("\n")
    findings = []
    section = "(top)"
    in_appendix = False
    in_code = False
    h1_count = 0
    sec_dashes = {}
    sec_bold = {}
    prose_sentences = []

    def add(n, msg):
        findings.append((n, msg))

    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,6})\s+(.*)", s)
        if m:
            level, title = len(m.group(1)), m.group(2)
            if level == 1:
                h1_count += 1
            if level <= 2:
                section = title
                in_appendix = title.lower().startswith("appendix")
            if level >= 3 and not section.lower().startswith("decision") and not in_appendix:
                add(i, f"H{level} heading outside 'Decisions needed' — use fewer heading levels")
            if EMOJI.search(title):
                add(i, "emoji in heading")
            continue
        if in_appendix or not s:
            continue
        low = s.lower()
        for phrase in BANNED:
            pat = r"(?<![\w-])" + re.escape(phrase) + (r"(?![\w-])" if phrase[-1].isalnum() else "")
            if re.search(pat, low):
                add(i, f"avoid '{phrase}'")
        for pat, label in CONSTRUCTIONS:
            if re.search(pat, low):
                add(i, label)
        if EMOJI.search(s):
            add(i, "emoji")
        if re.fullmatch(r"(-{3,}|\*{3,}|_{3,})", s):
            add(i, "decorative horizontal rule")
        sec_dashes[section] = sec_dashes.get(section, 0) + s.count("—")
        bolds = re.findall(r"\*\*([^*]+)\*\*", s)
        for b in bolds:
            if not ALLOWED_BOLD.match(b.strip()):
                sec_bold[section] = sec_bold.get(section, 0) + 1
        lab = re.match(r"^[-*]\s+\*\*([^*]+?)\*\*\s*:?", s)
        if lab and not ALLOWED_BOLD.match(lab.group(1).strip()) and (
            lab.group(1).strip().endswith(":") or s[lab.end() - 1] == ":"
        ):
            add(i, f"bold-label bullet '**{lab.group(1).strip()}**' — use a table or plain sentence")
        if not s.startswith(("|", "-", "*", ">")) and not re.match(r"^\d+\.", s):
            for sent in re.split(r"(?<=[.!?])\s+", s):
                words = len(re.findall(r"\b\w[\w'’-]*\b", sent))
                if words:
                    prose_sentences.append(words)
                if words > 30:
                    add(i, f"long sentence ({words} words) — split it")

    if h1_count > 1:
        add(0, f"{h1_count} H1 headings — use one title")
    for sec, n in sec_dashes.items():
        if n > 1:
            add(0, f"section '{sec}': {n} em dashes (max 1)")
    for sec, n in sec_bold.items():
        if n > 2:
            add(0, f"section '{sec}': {n} bold phrases (max 2 outside template labels)")
    if len(prose_sentences) >= 6:
        sd = statistics.pstdev(prose_sentences)
        if sd < 4:
            add(0, f"sentence lengths very uniform (std dev {sd:.1f} words) — vary the rhythm")

    if not findings:
        print("pm-brief lint: no issues found.")
    else:
        print(f"pm-brief lint: {len(findings)} issue(s) (advisory):")
        for n, msg in sorted(findings):
            print(f"  {'line ' + str(n) if n else 'doc':>9}: {msg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
