"""One funny, realistic prediction about ordinary life in 2030.

The line bets on a small domestic moment rather than a grand sci-fi
leap: smart fridges already inventory their shelves and ping phones,
so by 2030 the natural next step is a fridge that notices the one
sad lemon left inside and checks in on its human, too. The humour
is gentle enough to read aloud to family, and the image is specific
enough to picture in a single breath.
"""

import os
from pathlib import Path

PREDICTION = (
    "In 2030, my fridge will text me a photo of the one sad lemon "
    "inside and ask how I'm holding up."
)


def output_path() -> Path:
    """Where the entry lands: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def check_gate(line: str) -> None:
    """Fail loudly rather than emit a line outside the 1-160 gate."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"prediction is {len(line)} characters, gate is 1-160")
    if line.strip() != line or "\n" in line:
        raise ValueError("prediction must be one trimmed line")


def main() -> None:
    check_gate(PREDICTION)
    target = output_path()
    # Create the output directory only when it is missing; never
    # remove it, and write entry.txt directly at its final path so
    # no temp or dot file ever appears beside it.
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
