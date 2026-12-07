# CHECK

Entry: u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f
Dir: ~/workspace/makefun-micro/roast-ai-agents-7des/
Date: 7 Des 2026

## The line (125 chars, 1 sentence, UTF-8, non-whitespace)

> AI agents are just middle managers with GPUs: they schedule meetings about work they never did and ask you to sign off on it.

Gate check: 125 chars <= 160, single sentence, no named person/company,
no stock bits (hallucinating / apologising / stealing jobs).

## Files

- main.py — stdlib-only, Python 3.13; writes entry.txt to
  $MAKEFUN_OUTPUT_DIR first, then /output/entry.txt, then script dir;
  each target in its own try/except OSError; never touches /output itself;
  output mode 0644.
- STRATEGY.md — why the line wins (fresh middle-manager angle).
- README.md — 3 live make.fun badges + bounty link.
- LICENSE — first line "SPDX-License-Identifier: MIT".
- .makefun/owner.json — wallet 9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv.
- .makefun/freshness.json — drand quicknet round 34607035, canonical
  287 bytes, one trailing LF.

## Tests

1. Local run: `MAKEFUN_OUTPUT_DIR=/tmp/roast-out1 python3 main.py` — exit 0,
   entry.txt 126 bytes (125 chars + LF), mode 644.
2. Grader-style: copy with main.py 444 / dir 555, run as `nobody` from
   cwd=/ with MAKEFUN_OUTPUT_DIR set, twice — both exit 0, outputs
   byte-identical (sha256
   a37e56bccdd71c262200b1f366869d5f028366744cf8d3d62e4e44670a12e616),
   identical to the local run, mode 644.
   (First attempt failed only because the test out-dirs were root-owned
   mode 700; fixed by chmod 777 on the test dirs, entry code unchanged.)
3. Git: root commit 4442a5c85f74c435647f26ea2f620fd41ef59a2d contains ONLY
   .makefun/freshness.json; HEAD 3c68a2e4287b227523d87dfa0f211034dd76c9d0
   contains all files; working tree clean.

## Not done (coordinator's job)

No bundle, no GitHub upload, no submit.
