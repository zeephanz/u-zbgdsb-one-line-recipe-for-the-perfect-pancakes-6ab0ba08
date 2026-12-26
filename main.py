import os
from pathlib import Path

ENTRY = (
    "1c flour,1T sugar,2t baking powder,½t soda,½t salt; fold ¾c "
    "buttermilk,1 egg,2T melted butter till lumpy;rest 10m;med-low pan, "
    "flip when bubbles pop/edges dull (~2m),1m more; never press—lumps lift."
)
LIMIT = 200


def validate(text: str) -> str:
    assert text == text.strip() + "\n"
    assert 1 <= len(text) <= LIMIT, len(text)
    return text


def main() -> None:
    text = validate(ENTRY + "\n")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
