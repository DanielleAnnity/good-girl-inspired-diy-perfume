"""Write the original inspired-by perfume recipe deterministically."""

import os
import re
from pathlib import Path


ENTRY = """Good Girl-inspired, my own light perfume; not the original formula. Makes 50g.
Buy skin-safe, alcohol-soluble absolutes, all at 10% by weight in perfumer's alcohol; almond: prussic-acid-free bitter almond oil at 10%.
1. Make 1% almond: mix 1g almond 10% + 9g perfumer's alcohol; save surplus.
2. Use a kitchen scale; weigh into a clean glass bottle, zeroing each time:
Bright floral heart:
7g jasmine sambac 10%
4g tuberose 10%
Coffee and cacao middle:
2g coffee 10%
4g cacao 10%
Sweet almond, tonka and vanilla base:
3g almond 1%
2g tonka bean 10%
6g vanilla 10%
22g perfumer's alcohol. Total 50g. Potent tuberose, coffee and almond are kept low.
3. Cap, shake, label and date. Cure (macerate) 3 weeks cool and dark; shake daily.
4. Chill capped 1 hour; filter through a paper coffee filter into a spray bottle.
Wear gloves; ventilate; no flames (alcohol burns). Keep from eyes, kids and pets. Patch test: dab inner forearm; wait 48 hours before wider use. If red or itchy, stop and wash off."""


def main():
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip() or ENTRY.endswith(("\n", "\r")):
        raise SystemExit("Invalid entry text: length, whitespace or trailing newline.")

    _, _, weighing = ENTRY.partition("Bright floral heart:")
    weighing, _, stated_total = weighing.partition("Total ")
    weights = re.findall(r"^(\d+)g\b", weighing, flags=re.MULTILINE)
    total = re.match(r"(\d+)g\b", stated_total)
    if not total or sum(map(int, weights)) != int(total.group(1)):
        raise SystemExit("Recipe weights do not match total.")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
