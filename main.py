"""One-Line Office Jokes entry.

Writes a single original one-line office joke to /output/entry.txt.

The joke: the printer, the Wi-Fi and the coffee machine all break
on the same morning, and for one glorious hour the office has to
talk to each other. Three real office details up front, and the
laugh lands in the last few words — the catastrophe turns out to
be the cure.
"""

import os

JOKE = "The printer, the Wi-Fi and the coffee machine all broke on the same morning, and for one glorious hour the office had to talk to each other."


def main() -> None:
    # The gate requires 1-199 UTF-8 characters, not only whitespace.
    text = JOKE.strip()
    if not (1 <= len(text) <= 199) or not text.strip():
        raise ValueError("entry text fails the 1-199 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
