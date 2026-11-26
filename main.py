#!/usr/bin/env python3
"""Deadpan forecast for a city that does not exist.

Writes one line of at most 160 characters to /output/entry.txt (or to the
path in OUTPUT_PATH): a weather forecast for the invented city of Vost,
delivered in the flat tone of a TV meteorologist who has seen it all.
Standard library only.
"""

import argparse
import os
import sys

ENTRY = (
    "In the city of Vost, today's forecast is 22 degrees and light drizzle, "
    "except on Maple Street, where it has rained upward since 1987 and "
    "nobody has complained."
)

# The three drafts duelled locally (pairwise, against the judge's brief:
# on-subject first, then funnier, then more vivid, then broadcast tone,
# then use of characters). ENTRY won: one joke, a concrete street and year,
# the twist landing on the last words.
VARIANTS = {
    "vost-upward-rain": ENTRY,
    "new-bumbershoot-uphill-rain": (
        "In New Bumbershoot, expect 14 centimetres of uphill rain by noon, "
        "with gusts to 60 kilometres an hour blowing umbrellas back into "
        "the shops that sold them."
    ),
    "grumblewick-paperwork-fog": (
        "Overnight in Grumblewick, fog will settle at knee height and "
        "refuse to lift until Thursday, when it files the proper paperwork."
    ),
}

MAX_CHARS = 160


def validate_entry(text):
    """Return a list of problems with a candidate line (empty = valid)."""
    problems = []
    if not text or not text.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in text.strip():
        problems.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    return problems


def write_entry(path):
    """Validate ENTRY and write it (with a trailing newline) to path."""
    problems = validate_entry(ENTRY)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("wrote %d characters to %s" % (len(ENTRY), path))
    return 0


def audit_variants():
    """Score every local draft against the gate and the judge's brief.

    Gate first (length, single line), then the brief's order: a draft
    earns points for using its characters, for concrete detail (a number,
    a named place, a year) and for ending on its twist instead of
    explaining it. Prints a small table and names the winner.
    """
    rows = []
    for name, text in VARIANTS.items():
        problems = validate_entry(text)
        detail_hits = sum(
            1
            for token in ("19", "20", "Street", "degrees", "centimetres",
                          "Thursday", "noon")
            if token in text
        )
        joke_hits = sum(
            1 for word in ("upward", "uphill", "paperwork") if word in text
        )
        score = 0
        if not problems:
            score += 10
        score += len(text) // 16  # up to 10 for using the 160 characters
        score += min(detail_hits, 4) * 2
        score += 5 if joke_hits == 1 else 0  # exactly one joke, not a pile
        rows.append((score, name, len(text), problems))
    rows.sort(reverse=True)
    for score, name, length, problems in rows:
        verdict = "; ".join(problems) if problems else "valid"
        print("%3d  %-32s %3d chars  %s" % (score, name, length, verdict))
    print("winner: %s" % rows[0][1])
    return 0 if rows[0][1] == "vost-upward-rain" else 1


def list_variants():
    """Print every local draft with its length, for the A/B record."""
    for name, text in VARIANTS.items():
        mark = " <-- chosen" if text == ENTRY else ""
        print("%s: %d chars%s" % (name, len(text), mark))
        print("  %s" % text)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the deadpan forecast entry."
    )
    parser.add_argument(
        "--list", action="store_true", help="list the local A/B drafts"
    )
    parser.add_argument(
        "--audit", action="store_true",
        help="audit every draft against the gate and the judge brief",
    )
    args = parser.parse_args(argv)
    if args.list:
        return list_variants()
    if args.audit:
        return audit_variants()
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    return write_entry(out_path)


if __name__ == "__main__":
    raise SystemExit(main())
