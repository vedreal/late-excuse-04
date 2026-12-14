"""Write the funniest one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late, the elevator stopped at every floor "
    "like it was campaigning for mayor."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, a single sentence.
    assert 1 <= len(LINE) <= 160
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
