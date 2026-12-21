"""Write the original inspired-by perfume recipe deterministically."""

import os
import re
from pathlib import Path


ENTRY = """Petal & Bean | Inspired by Good Girl | 50 g
Buy clear dilutions in 95% perfumer's ethanol (% by weight). Use only if the supplier confirms the full mix meets IFRA Category 4 limits for skin perfume.

22 g plain 95% perfumer's ethanol
Heart | Bright jasmine over creamy tuberose
7 g jasmine sambac absolute 10%
4 g tuberose absolute 10%
Middle | Cacao over coffee
2 g roasted coffee bean absolute 10%
4 g cacao absolute 10%
Sweet base
2 g tonka bean absolute 10%
6 g vanilla absolute 10%
3 g almond note (cyanide-free synthetic benzaldehyde 1%)

1. Ventilate. Wear nitrile gloves and goggles. No heat, sparks or flames. Avoid eyes and broken skin.
2. Put a clean, dry 100 mL glass bottle on a 0.1 g kitchen scale. Add in order, slowly. Zero before each pour.
3. Cap and swirl. Cure 3 weeks in a cool, dark spot. Swirl daily. Don't wear if cloudy or separated.
4. Patch test a dab of finished perfume on intact inner arm. Wait 48 hours before wear. If irritated, wash off at once and stop."""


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
