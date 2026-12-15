"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe to /output/entry.txt, built
only from the public notes: blackcurrant and pear on top; iris,
jasmine and orange blossom in the heart; praline, vanilla,
patchouli and tonka bean in the base. It is an original
inspired-by blend, not the proprietary formula. The amounts are
chosen so a beginner can weigh them on a 0.1 g kitchen scale and
check the maths: 6.0 g of fragrance oils plus 24.0 g of
perfumer's alcohol makes a 30.0 g batch (a 20% strength blend).
"""

import os

# The recipe itself, kept under the 800-character gate. Every
# ingredient is given in grams, the steps run in mixing order,
# and it closes with exactly one patch-test safety note.
ENTRY = (
    "Kitchen Perfumery - inspired by La Vie Est Belle (not the "
    "original formula), 30.0g batch. You need fragrance oils, "
    "perfumer's alcohol, a 0.1g scale, a clean glass bottle.\n"
    "Top: blackcurrant 0.6g, pear 0.9g.\n"
    "Heart: iris 0.8g, jasmine 0.7g, orange blossom 0.6g.\n"
    "Base: praline accord 1.0g, vanilla 0.8g, patchouli 0.3g, "
    "tonka bean 0.3g.\n"
    "Perfumer's alcohol 24.0g (fragrance 6.0g + alcohol 24.0g "
    "= 30.0g).\n"
    "1. Tare the bottle on the scale; add base oils, then heart, "
    "then top, checking the weight after each.\n"
    "2. Swirl 30 seconds, pour in the alcohol slowly, cap, "
    "shake gently 1 minute.\n"
    "3. Macerate 14 days in a dark cupboard, shaking daily for "
    "the first 7 days; sniff on paper before bottling.\n"
    "Patch test: dab one drop on your inner elbow, wait 24 "
    "hours, and do not wear it if skin itches or reddens."
)

# Gate sanity: 1..800 characters, not only white space.
assert 1 <= len(ENTRY) <= 800 and ENTRY.strip()


def main() -> None:
    # The grader runs this in a sandbox (cwd /) and reads
    # /output/entry.txt as user 65534, so write the file
    # directly (no tempfile.mkstemp, whose 0600 mode the
    # grader cannot read) and chmod it world-readable.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
