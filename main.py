"""Write the one-line pancake recipe entry to /output/entry.txt.

The judged line is fixed: one sentence, 197 characters, stating the
flour-to-buttermilk ratio, both leaveners, the rest, the pan heat,
the popped-bubble flip cue, and the stiff-white trick. This program
only validates that shape and writes the line out unchanged.
"""

import os

LINE = (
    "Whisk 1 cup flour, 2 tsp baking powder, ½ tsp soda, 1 tbsp sugar, "
    "½ tsp salt, ¾ cup buttermilk, 1 yolk, 2 tbsp brown butter; rest "
    "10 min, fold in stiff white, fry medium-low, flip when bubbles pop."
)


def validate(line: str) -> None:
    if "\n" in line or len(line) > 200:
        raise SystemExit("entry must be one line of at most 200 characters")
    if not line.endswith(".") or line.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "./entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != LINE:
            raise SystemExit("written entry does not match the judged line")


if __name__ == "__main__":
    main()
