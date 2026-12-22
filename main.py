"""Write one text from an empty desk mug begging for a 3 PM refill."""

import os

TEXT = (
    "hey. your mug. 3 PM, still empty on your desk, and I'm making "
    "eye contact with the kettle. Refill me before this becomes a "
    "love triangle."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
