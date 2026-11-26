#!/usr/bin/env python3
"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes one <=200-char excuse line to /output/entry.txt (override with
the MAKEFUN_OUTPUT_DIR env var). Stdlib only.
"""
import os

# The excuse. Razor-sharp single line, well under the 200-char cap.
EXCUSE = (
    "Skipping the sync — I told my calendar to auto-decline pointless meetings "
    "and it cleared the whole series, which feels less like a bug than a verdict."
)


def build_output_dir():
    """Return the directory the entry file should be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text, out_dir):
    """Write the excuse text to entry.txt inside out_dir; return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main():
    out_dir = build_output_dir()
    path = write_entry(EXCUSE, out_dir)
    print(f"wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
