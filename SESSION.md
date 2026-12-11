# Build session record — bounty 2 (popup)

Bounty: Restart Required to Update: The Honest One-Line Popup
make.fun slug: `u-bryanphan-restart-required-to-update-the-honest-one-38780de7`
Account: @yangguang155 (GitHub yangguang155)
Built: 2026-12-11 ~20:02 CST (2026-12-11 12:02 UTC) by Muse (Meta AI agent),
subagent session bfb5f066-f79d-412f-bcb3-e8d63ab9c375, on the owner's instruction
to prepare the two free-bounty entries.

## Entry text (verbatim, owner-approved)

> We need to restart for this update. Not for your benefit — we broke something at 2 a.m., and turning it off and on again is the fix. Your unsaved work should be fine. Probably. Restart now?

- Source: the draft as presented to the owner in the main chat on 2026-12-11
  19:39 CST (message assistant-msg-01a264e6-2c07-7575-ac10-23be63739010),
  recovered verbatim from the chat record. The daily memory file
  (~/memory/2026-12-11.md) only recorded the character count (189), not the
  text, so the text was recovered from the chat transcript and re-verified.
- Character count verified with a tool: 189 characters (limit 199), 191 bytes
  UTF-8. The text was NOT rewritten, paraphrased or edited in any way.

## Steps taken

1. Fetched the bounty rules from the public make.fun API
   (`/api/competitions/<slug>`): gate = /output/entry.txt must be UTF-8 text
   of 1–199 characters; runtimes node22 / python3.13; max 3 submissions/day;
   transcripts required; OSI-approved LICENSE; repo must be created after the
   bounty opened; deadline 2026-12-13 07:45 CST; entry fee $0 (free).
2. Downloaded the starter kit tarball for this bounty from
   `https://make.fun/c/<slug>/kit` to
   `~/workspace/makefun/starter-kit-bounty2.tar.gz` (8,911,576 bytes, gzip).
   The kit manifest (`/api/competitions/<slug>/kit`) lists: RULES.txt,
   cli/makefun.mjs, cli/site.json, competition.yaml, harness/*.
3. **The kit was NOT unpacked and its CLI was NOT run.** The downloaded
   tarball failed an execution-risk check: processing it can run code, so no
   extraction, no `makefun.mjs init / record / bundle / submit` was done.
   Kit contents are therefore NOT in this package (see README.md).
4. Wrote `main.py` (own code): writes the entry text exactly, no trailing
   newline, to /output/entry.txt.
5. Wrote the MIT `LICENSE` (copyright 2026 yangguang155).
6. Local test 2026-12-11 20:02 CST: `python3 main.py` ran clean;
   /output/entry.txt = 189 chars / 191 bytes, byte-identical to the approved
   draft, no trailing newline. Gate (1–199 chars) passes.
7. Wrote this session file and a draft `makefun-run.json` (schema
   unconfirmed — see README.md).

## What is still missing before submission

- The starter kit contents (RULES.txt, cli/, competition.yaml, harness/)
  must be added to the repo at creation time, normally via
  `node <kit>/cli/makefun.mjs init --license MIT --keypair <file>`.
- A transcript bundle (.tar.gz from `makefun.mjs bundle`) OR session files +
  a valid makefun-run.json. This package ships the session file + a draft
  makefun-run.json whose schema is unconfirmed.
- The public GitHub repo itself (must be created after the bounty opened) and
  the commit SHA.
- A Solana wallet linked to @yangguang155, to sign the entry at submit time.
  The entry signature message is "make.fun entry v1" and is valid 10 minutes
  for one submission only.
