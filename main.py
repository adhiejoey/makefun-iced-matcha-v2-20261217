#!/usr/bin/env python3
"""75 Degrees, Not Boiling: iced matcha latte in grams. Stdlib only."""
import os
from pathlib import Path

ENTRY = """75 Degrees, Not Boiling: Iced Matcha in Grams

Weigh everything; spoons fib, grams don't. One tall glass:
- 4 g matcha, sifted so no bitter green pebbles survive
- 40 g water at 75°C (hot, never boiling: boiling scalds the leaves
  and turns the cup harsh and yellow-green)
- 8 g honey or sugar, plus one tiny pinch of salt
- 120 g cold milk
- 80 g ice

Whisk the matcha with the 40 g water in fast zigzags, not circles,
until the surface wears a fine foam. Stir in the sweetener and salt
while it is still warm. Fill a glass with the ice, pour the milk over
it, then float the matcha slowly on top so it falls in green ribbons
through the white. Stir once, drink cold, before the ice wins.

The two ratios to remember: 1:10 matcha to water for the whisk,
1:30 matcha to milk for the glass. Scale the grams, keep the ratios,
and keep the kettle off the boil.
"""


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
