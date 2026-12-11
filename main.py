# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 2).

Bounty: Restart Required to Update: The Honest One-Line Popup
(make.fun slug: u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Writes the exact approved one-line entry to /output/entry.txt.
The entry text is the draft presented to the account owner on 2026-12-11
19:39 CST and verified at 189 characters (limit 199). No trailing newline
is added, so the file is byte-identical to the approved line.

Character-limit rule (from the bounty gate): /output/entry.txt must be
UTF-8 text of 1-199 characters. This program asserts that bound before
writing, so a miscounted draft fails loudly here instead of at grading.
"""
import os

# The approved entry line, verbatim. Never edit this string: it is the
# owner's exact draft (189 chars). Any change here changes the judged text.
ENTRY = "We need to restart for this update. Not for your benefit \u2014 we broke something at 2 a.m., and turning it off and on again is the fix. Your unsaved work should be fine. Probably. Restart now?"
MAX_CHARS = 199  # bounty gate: 1-199 characters

def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the write byte-exact: no platform newline translation,
    # and no trailing newline is appended, so the file holds exactly ENTRY.
    # Note the \u2014 escape in ENTRY is the em dash in the approved draft;
    # writing with encoding="utf-8" reproduces its 3-byte form (191 bytes total).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
