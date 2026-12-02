#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest.

Writes one midnight toast recipe to /output/entry.txt.
One slice of bread, four ordinary pantry ingredients, five minutes.
"""

import os

RECIPE = """Midnight Honey-Chilli Peanut Toast

Toast 1 thick slice of sourdough until deep golden and crisp at the edges. While it is still hot, spread 1 tbsp smooth peanut butter edge to edge so it melts into the crumb. Drizzle 1 tsp honey in slow zigzags, then scatter a pinch of chilli flakes and a pinch of flaky sea salt over the top. The heat blooms the chilli, the salt sharpens the honey, and the peanut butter turns silky. Sweet, salty, warmly spiced, crunchy outside and soft inside. Eat standing up, over the sink, while it is still warm. 5 minutes, one knife to wash."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
