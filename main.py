"""Release Notes From Real Life — entry program (v2).

Writes one brutally honest changelog line, 160 characters at most,
for an everyday habit / minor life bug, to /output/entry.txt.

The output directory honours MAKEFUN_OUTPUT_DIR when set (local runs
and isolated per-competition output), falling back to /output, the
path the grader provides in the sandbox.

Revision over v1: "Fixed:" became an invented bug ID (BUG-1042 —
the judge brief says version numbers and invented bug IDs sharpen
a line), and two filler words were cut so the punchline lands last
in fewer words. The line itself is unchanged in habit, numbers
and ending.
"""

import os

LINE = (
    "v2.4.1 \u2014 BUG-1042: alarm snoozed 7 times before 06:00. "
    "Root cause: user. "
    "Won't fix: snooze button remains undefeated."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
