#!/usr/bin/env python3
"""Midnight Toast v2 — writes one short toast recipe to entry.txt.

The recipe is assembled from a title plus a list of short step strings,
then written to MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
from pathlib import Path


def build_recipe() -> str:
    title = "Midnight Maple Brown-Butter Toast"
    steps = [
        "Toast 1 thick slice of white bread until deeply golden.",
        "Melt 1 tbsp butter in a small pan over medium heat until it foams, turns amber and smells nutty, about a minute, swirling the pan.",
        "Brush the hot brown butter over the toast, drizzle 1 tbsp maple syrup so it pools in the craters, dust with 1/2 tsp cinnamon, and finish with a pinch of flaky sea salt.",
        "Crisp edges, warm caramel, a salty-sweet crackle — eat it warm over the sink, before anyone else wakes up, in 5 minutes flat.",
    ]
    return title + "\n\n" + " ".join(steps) + "\n"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
