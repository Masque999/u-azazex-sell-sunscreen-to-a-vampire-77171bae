"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one original line (at most 199 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 standard library only.
Deterministic: the same bytes on every run, no network, no randomness,
no reads outside this file, and it writes nowhere but MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = (
    "You've survived stakes, silver, and six centuries — "
    "don't let a sunny Tuesday finish what Van Helsing couldn't. "
    "SPF 50: your day pass to forever."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
