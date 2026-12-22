"""Write the original inspired-by perfume recipe deterministically."""

import os
import re
from decimal import Decimal
from pathlib import Path


ENTRY = """Good Girl-Inspired Kitchen Perfume | 50 g, 18%
Only Good Girl's 7 public notes, nothing added. Cosmetic fragrance oils, each within its supplier's skin limit; no food extracts or bitter almond oil. Perfumer's alcohol is only the carrier.

Weigh on a 0.1 g kitchen scale:
Bright floral heart (3.8 g): jasmine sambac 2.1 g, tuberose 1.7 g
Coffee and cacao middle (2.2 g): cacao 1.3 g, coffee 0.9 g
Sweet base (3.0 g): vanilla 1.4 g, tonka bean 1.0 g, almond 0.6 g
Perfumer's alcohol 41.0 g
Check: 3.8 + 2.2 + 3.0 = 9.0 g oils + 41.0 g alcohol = 50.0 g

1. Ventilate, wear gloves, no flames nearby: alcohol is flammable.
2. Tare a clean glass bottle. Weigh base, then middle, then heart oils, taring before each.
3. Add the alcohol, cap, shake 1 minute, date the label.
4. Macerate (cure) 4 weeks, cool and dark: shake daily in week 1, then weekly. Rest 2 days before use.
5. Patch test a drop inside the elbow; wait 48 hours. If red, itchy or burning, wash off; don't use. Avoid eyes and broken skin."""


def weights_are_valid(text):
    number = r"\d+\.\d+"
    groups = (
        ("Bright floral heart", ("jasmine sambac", "tuberose")),
        ("Coffee and cacao middle", ("cacao", "coffee")),
        ("Sweet base", ("vanilla", "tonka bean", "almond")),
    )
    subtotals = []
    for label, notes in groups:
        for note in notes:
            if len(re.findall(rf"\b{note} {number} g\b", text)) != 1:
                return False
        items = ", ".join(rf"{note} ({number}) g" for note in notes)
        matches = re.findall(
            rf"^{label} \(({number}) g\): {items}$", text, flags=re.MULTILINE
        )
        if len(matches) != 1:
            return False
        subtotal, *weights = map(Decimal, matches[0])
        if sum(weights) != subtotal:
            return False
        subtotals.append(subtotal)

    title = re.fullmatch(
        r"Good Girl-Inspired Kitchen Perfume \| (\d+) g, (\d+)%",
        text.splitlines()[0],
    )
    alcohol = re.findall(rf"^Perfumer's alcohol ({number}) g$", text, re.MULTILINE)
    checks = re.findall(
        rf"^Check: ({number}) \+ ({number}) \+ ({number}) = ({number}) g oils"
        rf" \+ ({number}) g alcohol = ({number}) g$", text, re.MULTILINE
    )
    if not title or len(alcohol) != 1 or len(checks) != 1:
        return False
    batch, percent = map(Decimal, title.groups())
    alcohol = Decimal(alcohol[0])
    oils = sum(subtotals)
    return (
        oils + alcohol == batch
        and oils * 100 == batch * percent
        and tuple(map(Decimal, checks[0])) == (*subtotals, oils, alcohol, batch)
    )


def main():
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip() or ENTRY.endswith(("\n", "\r")):
        raise SystemExit("Invalid entry text: length, whitespace or trailing newline.")

    if not weights_are_valid(ENTRY):
        raise SystemExit("Recipe weights do not match total.")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
