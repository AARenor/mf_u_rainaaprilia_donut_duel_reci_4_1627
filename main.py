#!/usr/bin/env python3
"""Write the donut-duel entry text to the configured output directory."""

import os
import sys
from pathlib import Path

TEXT = "200 g flour, 100 g sugar, 2 tsp baking powder, ½ tsp salt, 1 egg, 120 ml buttermilk, 30 g melted butter. Fry at 175°C 90 s a side. Toss in 50 g sugar, 1 tsp cinnamon. That's the donut. The cinnamon is there because I once used the wrong tin."

assert 1 <= len(TEXT) <= 280


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
