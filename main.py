"""Entry for make.fun bounty: "Your Job in 2027: The Sharpest Line".

Writes a single one-line prediction/roast (1-140 characters) about what AI
does to one specific job by 2027 to /output/entry.txt. Deterministic:
no network, no randomness, no model call.
"""

import os

ENTRY_LINE = (
    "By 2027, the paralegal's whole job is apologising for the AI's "
    "perfectly formatted, completely invented case citation."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY_LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty or whitespace-only")
    if len(line) > 140:
        raise ValueError(f"entry line is {len(line)} chars, over the 140 limit")
    if line.count(".") > 1 or line.count("!") > 0 or line.count("?") > 0:
        raise ValueError("entry must be a single sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
