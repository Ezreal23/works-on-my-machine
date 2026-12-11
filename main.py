#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a single line of 1-200 characters.

The confession names the exact thing that differed — a feature
flag that only ever existed in the author's shell, set by hand
months ago and documented nowhere — and the exact moment it
mattered: the demo, in front of the one person whose opinion
counted. The fix offered at the end is the joke's escalation:
instead of shipping the code, ship the laptop, because the
laptop is the only environment where the truth holds.
"""

import os

LINE = (
    "It works on my machine because DEMO_MODE=true has lived in my "
    "shell since March, undocumented; it broke at 9:04 in front of "
    "the CEO, so honestly we should just ship my laptop."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if "  " in LINE:
        raise SystemExit("entry line has a double space: tighten the wording")
    if LINE != LINE.strip():
        raise SystemExit("entry line has leading or trailing whitespace")
    # The brief rewards the exact differing thing, hour and watcher:
    # refuse to ship a line that drops any of the three details.
    for required in ("DEMO_MODE=true", "9:04", "CEO"):
        if required not in LINE:
            raise SystemExit(f"entry line is missing {required!r}")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read the output back and prove it would pass the gate: strict
    # UTF-8, exactly one trailing newline, one line of 1-200 chars.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LINE + "\n":
        raise SystemExit("entry.txt does not match the line")
    if not 1 <= len(written.rstrip("\n")) <= 200 or not written.strip():
        raise SystemExit("entry.txt fails the gate: one line of 1..200 chars")


if __name__ == "__main__":
    main()
