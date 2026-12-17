"""Write the group-chat argument ender entry to entry.txt."""

import os

ENTRY = (
    "Official ruling: whoever says 'per my last message' next "
    "hosts dinner, pays, and does the dishes alone."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    assert len(ENTRY.split()) <= 25
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
