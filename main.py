"""Best Excuse Wins — make.fun entry.

Writes one line (a single sentence, 1-140 characters): the funniest excuse
for missing a deadline. Pure standard library only.
"""

import os

LINE = (
    "My calendar sent the deadline reminder to my 2019 self, "
    "and he's been ignoring me ever since."
)


def main() -> None:
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"line is {len(LINE)} characters, must be 1-140")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("line must be exactly one sentence")
    out_path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
