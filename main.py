#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

Entry for make.fun bounty u-pucuys-the-one-sentence-office-joke-off-58c79c87.
Stdlib only; no network.
"""

from pathlib import Path

JOKE = (
    "The office plant died, and HR sent a condolence email faster "
    "than they ever answered my raise request."
)

# Competition rules: exactly one sentence, 1-199 characters.
assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be a single sentence"

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(JOKE + "\n", encoding="utf-8")
    print(OUTPUT.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
