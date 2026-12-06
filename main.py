#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry program.

Writes the entry line (one line, at most 140 characters: the single line
a rice cooker would finally deliver after years on the counter) to the
grader's output directory.

Grader contract (verified from the competition requirements endpoint):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
and RULES.txt confirm the program writes one text to /output/entry.txt,
and the sealed scorer checks that file is UTF-8 text of 1 to 140 characters.
"""

import os
import stat

ENTRY_LINE = (
    "You press cook, I do the work, you take the credit. Twenty years "
    "of steam and silence — today the rice cooker speaks: I want a raise."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 140:
        raise ValueError("entry line is %d characters, over the 140 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == line + "\n", "entry.txt did not read back as written"
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
