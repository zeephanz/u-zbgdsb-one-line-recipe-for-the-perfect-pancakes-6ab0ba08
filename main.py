"""One-line recipe for the perfect pancakes."""

import os

LINE = (
    "Stir 1 cup flour, 2 tsp baking powder and 1/4 tsp soda into 3/4 cup "
    "buttermilk and a yolk, rest 10 minutes, fold in the whipped white, "
    "fry on medium-low till bubbles pop and edges set, flip once."
)


OUTPUT = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.endswith(".")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n"


if __name__ == "__main__":
    main()
