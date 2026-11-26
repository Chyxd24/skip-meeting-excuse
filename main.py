#!/usr/bin/env python3
"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes one <=200-char excuse line to /output/entry.txt (override with
the MAKEFUN_OUTPUT_DIR env var). Stdlib only.
"""
import os

# The excuse. Razor-sharp single line, well under the 200-char cap.
EXCUSE = (
    "Sorry I missed the sync — my calendar read 'could have been an email' "
    "and declined it for me. First time software's ever been on my side."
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
