"""Entry: Lemon-Zest Lumpy Stack.

Single-sentence recipe, 198 chars (gate: 1-200, single line).
Finisher revision: length guard + atomic write, line unchanged.
Tested by finisher: writes the exact 198-char line to /output/entry.txt.
"""
import os

LINE = 'Whisk 2c flour:1½c buttermilk, 2t baking powder, ½t soda, 1t salt, 2T sugar, 2 eggs, 3T butter, lemon zest, keep lumpy; rest 10min, fry medium-low in butter, flip when bubbles pop/edges matte, 1min.'


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.replace(tmp, out)


if __name__ == "__main__":
    main()
