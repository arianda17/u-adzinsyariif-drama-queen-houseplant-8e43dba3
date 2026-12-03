#!/usr/bin/env python3
"""
Drama Queen Houseplant entry for make.fun competition.
Writes a single dramatic line from an unwatered houseplant to /output/entry.txt.
"""
import os
import sys


def main() -> int:
    # Second draft: betrayal + absurd precision + sharper turn at end
    line = (
        "Thirty days dry. You gave the fern the good soil, the sunny spot, "
        "the daily mist. Fine. My last leaf is your funeral arrangement."
    )

    # Validate length
    assert 1 <= len(line) <= 140, f"Line length {len(line)} out of bounds"
    assert line.strip(), "Line is only whitespace"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)

    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
