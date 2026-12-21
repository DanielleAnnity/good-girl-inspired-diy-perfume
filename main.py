"""Write the original inspired-by perfume recipe deterministically."""

import os
import re
from pathlib import Path


ENTRY = """Petal & Bean | Inspired by Carolina Herrera Good Girl | 50 g
Order clear dilutions by weight in 95% perfumer's ethanol. Use only if the supplier confirms the full recipe meets IFRA Category 4 skin perfume limits.

22 g plain 95% perfumer's ethanol
7 g jasmine sambac absolute 10%
4 g tuberose absolute 10%
1 g roasted coffee bean absolute 10%
5 g cacao absolute 10%
2 g tonka bean absolute 10%
6 g vanilla absolute 10%
3 g synthetic benzaldehyde 1% (cyanide-free almond)

Bright jasmine lifts creamy tuberose over coffee-dusted cacao. Tonka and vanilla echo the sweet almond opening.

Ventilate. Wear nitrile gloves. No heat, sparks or flames. Set a clean, dry glass bottle on a kitchen scale reading 0.1 g. Add in order, zeroing before each pour. Cap and swirl. Cure 3 weeks in a cool, dark cupboard, swirling daily. Don't wear if cloudy or separated.
Patch test a dab of finished perfume on intact inner arm. Wait 48 hours. If irritated, wash off at once and stop. Avoid eyes and broken skin."""


def main():
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip() or ENTRY.endswith(("\n", "\r")):
        raise SystemExit("Invalid entry text: length, whitespace or trailing newline.")

    weights = re.findall(r"^(\d+) g ", ENTRY, flags=re.MULTILINE)
    total = re.search(r"(\d+) g$", ENTRY.splitlines()[0])
    if not total or sum(map(int, weights)) != int(total.group(1)):
        raise SystemExit("Recipe weights do not match total.")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
