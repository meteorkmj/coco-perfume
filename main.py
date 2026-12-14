"""make.fun entry: Coco Mademoiselle Copycat Perfume Recipe.

Writes one short DIY recipe (<=800 chars) to /output/entry.txt: an original
inspired-by blend rebuilding the Coco Mademoiselle scent from its public
notes (Sicilian orange and bergamot on top; May rose, jasmine and lychee in
the heart; patchouli, vetiver, vanilla and white musk at the base), with
drop-count quantities a beginner can mix in an afternoon, a short 48-hour
rest instead of long maceration, tweak guidance, and safety notes.
"""

import os

ENTRY = (
    "Paris Morning (inspired-by, not Chanel's formula): a 10ml spray to "
    "mix this afternoon. You need a 10ml spray bottle, funnel, 8.5ml "
    "perfumer's alcohol (or 190-proof vodka), and fragrance/essential "
    "oils, all easy to find. Add to the bottle, base first: 3 drops white musk, "
    "2 vanilla, 2 patchouli, 1 vetiver. Heart next: 5 May rose, 4 jasmine, "
    "3 lychee - the lychee is my bridge, linking the citrus sparkle to the "
    "flowers. Top last: 6 Sicilian orange, 4 bergamot (use FCF bergamot). "
    "Cap, shake 30 seconds, rest dark 48 hours, shaking daily, then spray: "
    "bright citrus, rose-jasmine bloom, warm musky "
    "drydown. Too sharp? Add 1 drop white musk. Too flat? Add 2 drops "
    "Sicilian orange. Patch-test inner elbow 24 hours, keep "
    "alcohol away from flame, and follow each oil supplier's IFRA "
    "skin-use limit."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
