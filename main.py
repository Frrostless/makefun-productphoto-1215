#!/usr/bin/env python3
"""Product photo prompt formula entry.

The whole entry is one reusable prompt template. The decisive move is
branching on the product's finish before anything else: glass and metal
live or die by reflections, so they get a strip light and black cards;
matte products die under flat light, so they get a softbox and no rim.
Everything after the branch is fixed slots - surface, background, angle,
lens, aperture, style - so the formula can be filled in mechanically.
A worked example with a clear perfume bottle shows the glass branch
already filled in, ready to copy and adapt.
"""

import os
import stat
import sys

# The entry text, exactly as submitted. Keep it on one logical line so
# the character count below always measures the real payload.
ENTRY = """CHOOSE BY FINISH FIRST — reflections ruin glass and metal, flat light ruins matte. FORMULA: '[PRODUCT] on [SURFACE], [BACKGROUND]; IF GLASS/METAL: [STRIP LIGHT] behind-side + black cards to carve edges; IF MATTE: [SOFTBOX] front-left, no rim; shot [ANGLE] with [LENS] at f/[APERTURE], [STYLE], label undistorted, no hands/text.' EXAMPLE: 'Clear perfume bottle on frosted glass, pale grey backdrop; glass branch: strip light behind-right + black cards both sides, shot eye-level with 100mm lens at f/11, luxury minimal style, label undistorted, no hands or text.' One template, no blown highlights."""

# Hard ceiling for this bounty, in characters.
MAX_CHARS = 780

# Preferred output location inside the grading sandbox.
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def check_length(text, limit=MAX_CHARS):
    """Return (ok, count) for text measured against the character cap."""
    count = len(text)
    return count <= limit, count


def word_count(text):
    """Count whitespace-separated words, for a quick sanity report."""
    return len(text.split())


def branch_summary(text):
    """Confirm both finish branches survived into the final text."""
    return {
        "glass_metal": "IF GLASS/METAL" in text,
        "matte": "IF MATTE" in text,
        "example": "EXAMPLE:" in text,
    }


def headroom(text, limit=MAX_CHARS):
    """Characters still spare under the cap; negative means over."""
    return limit - len(text)


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt.

    The file is chmodded 0644 so the grader, running as another user,
    can always read it. Returns the path that was written, or None if
    even the fallback failed.
    """
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        return path
    except OSError:
        pass
    try:
        path = os.path.join(os.getcwd(), OUTPUT_NAME)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(path, 0o644)
        return path
    except OSError:
        return None


def main():
    """Validate the entry, write it out, and print it for the record."""
    ok, count = check_length(ENTRY)
    if not ok:
        print(f"entry too long: {count} > {MAX_CHARS}", file=sys.stderr)
        return 1
    branches = branch_summary(ENTRY)
    if not all(branches.values()):
        print(f"missing a branch: {branches}", file=sys.stderr)
        return 1
    written = write_entry(ENTRY)
    print(ENTRY)
    print(f"[{count} chars, {word_count(ENTRY)} words, written to {written}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
