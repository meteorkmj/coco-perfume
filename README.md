# Coco Mademoiselle Copycat Perfume Recipe

- Bounty: https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186
- Prize: $2 (1st $0.80 / 2nd $0.50 / 3rd $0.32 / 4th $0.22 / 5th $0.16, top 5)
- Deadline (Beijing): 2026-12-15 08:30
- Entry fee: $0 (free)
- Entry character limit: 800 (gate: 1–800 chars, UTF-8, non-blank)
- Entry length: 792 chars / 792 bytes — local gate PASS
- Rules source: kit `kits/coco-perfume/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186-kit/`
  (`RULES.txt` + `competition.yaml`). No local scorer: the server grades;
  pairwise AI judge (z-ai/glm-5.3-flash) on, in order: (1) on-subject DIY
  recipe recreating the scent from public notes; (2) clear ordered steps +
  simple quantities, mixable in an afternoon; (3) public notes used as
  described — Sicilian orange + bergamot top, May rose + jasmine + lychee
  heart, patchouli + vetiver + vanilla + white musk base; (4) ordinary
  easy-to-find ingredients, household equipment, no lab gear, no long
  maceration; (5) distinct inspired-by idea, not a rewritten commercial
  formula. Length alone does not count; exact ties go to the smaller text.

## Design choices vs. the judge brief

- Own name "Paris Morning" + explicit "inspired-by, not Chanel's formula"
  (trademark-safe, criterion 5).
- All 9 public notes named exactly, in top/heart/base order (criterion 3).
- Drop counts only (30 drops ≈ 1.5ml in 8.5ml alcohol ≈ 15% in a 10ml
  spray), base→heart→top build order, funnel + spray bottle only
  (criteria 2, 4).
- Fresh idea: lychee as the "bridge" between citrus top and floral heart,
  plus two beginner tweak fixes (too sharp / too flat) (criterion 5).
- 48-hour rest, explicitly not a long maceration (criterion 4).
- Safety in one line: FCF (non-phototoxic) bergamot, 24h inner-elbow patch
  test, alcohol away from flame, follow supplier IFRA skin-use limits.

## Entry text

> Paris Morning (inspired-by, not Chanel's formula): a 10ml spray to mix this afternoon. You need a 10ml spray bottle, funnel, 8.5ml perfumer's alcohol (or 190-proof vodka), and fragrance/essential oils, all easy to find. Add to the bottle, base first: 3 drops white musk, 2 vanilla, 2 patchouli, 1 vetiver. Heart next: 5 May rose, 4 jasmine, 3 lychee - the lychee is my bridge, linking the citrus sparkle to the flowers. Top last: 6 Sicilian orange, 4 bergamot (use FCF bergamot). Cap, shake 30 seconds, rest dark 48 hours, shaking daily, then spray: bright citrus, rose-jasmine bloom, warm musky drydown. Too sharp? Add 1 drop white musk. Too flat? Add 2 drops Sicilian orange. Patch-test inner elbow 24 hours, keep alcohol away from flame, and follow each oil supplier's IFRA skin-use limit.

## Status

Local draft only. NOT submitted. No public GitHub repo created, no signing,
no payment — submission needs the user's confirmation first.

## Local check

`main.py` writes the entry text to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints it. Verified 2026-12-14:

```
MAKEFUN_OUTPUT_DIR=/tmp/mf-coco-perfume python3 -P -s main.py
# entry.txt: 792 chars / 792 bytes, gate (1–800, non-blank) PASS,
# all 9 public notes present
```

No local judge/score exists for this bounty (server-side pairwise judge);
the only local check is the gate above.

[![make.fun](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/meteorkmj/coco-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/meteorkmj/coco-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
