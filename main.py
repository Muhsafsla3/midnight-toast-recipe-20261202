#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest.

Writes one short toast recipe to /output/entry.txt:
one slice of bread, four ordinary pantry ingredients, steps a
first-time cook can follow in three minutes.
"""
import os

ENTRY = """Midnight Brown-Butter Cinnamon Toast

One thick slice of white bread. Spread 1 tbsp soft butter over it, edge to edge. Mix 1 tsp sugar with 1/4 tsp cinnamon and a pinch of flaky sea salt, then sprinkle it all over. Toast butter-side down in a hot dry pan for 2 minutes, until the edges turn golden and crisp and the kitchen smells like a bakery at midnight. Flip for 30 seconds to warm the top. Eat it hot, straight from the pan - sugar crackling, butter pooling, cinnamon glowing. The simplest midnight hug - ready in 3 minutes, gone in one."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
