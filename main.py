# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 2).

Bounty: Restart Required to Update: The Honest One-Line Popup
(make.fun slug: u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Writes the exact approved one-line entry to /output/entry.txt.
The entry text is the draft presented to the account owner on 2026-12-11
19:39 CST and verified at 189 characters (limit 199). No trailing newline
is added, so the file is byte-identical to the approved line.
"""
import os

ENTRY = "We need to restart for this update. Not for your benefit \u2014 we broke something at 2 a.m., and turning it off and on again is the fix. Your unsaved work should be fine. Probably. Restart now?"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
