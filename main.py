"""One-line grilled-cheese recipe (<=200 chars) written to entry.txt."""

import os

SANDWICH = (
    "Mayo outside 2 sourdough slices, butter inside; fill with sharp "
    "cheddar, Gruyère, a Dijon smear; cook low under a lid 3 min/side, "
    "rest 1 min, diagonal cut — crisp crust, lava center."
)


def main() -> None:
    assert "\n" not in SANDWICH and len(SANDWICH) <= 200, len(SANDWICH)
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SANDWICH + "\n")
    print(f"{len(SANDWICH)} chars: {SANDWICH}")


if __name__ == "__main__":
    main()
