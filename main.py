"""Fortune in One Breath.

Writes one fortune-cookie sentence for a human living in 2026 to
entry.txt. Pure standard library, fully deterministic, no network,
no clock, no randomness, no file reads outside this repository.
"""

import os

FORTUNE = "When the screen dims, look up and let one quiet hour remind you who you are."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(FORTUNE)


if __name__ == "__main__":
    main()
