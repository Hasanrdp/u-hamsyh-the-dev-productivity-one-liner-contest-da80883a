#!/usr/bin/env python3
"""Entry for The Dev Productivity One-Liner Contest.

Writes one short line about developer productivity to /output/entry.txt.
The line is pinned by its SHA-256 and exact byte count: the program checks
both before it writes anything, so a changed line can never slip through.
"""
import hashlib
import os
import sys

LINE = "I renamed the variable and the bug moved with it, like it had tenure."

# The gate counts every byte of entry.txt (1 to 140), so the file holds the
# line alone: no trailing newline, no extra whitespace, exactly 69 bytes.

EXPECTED_SHA256 = "077673beff90c8bca559936e31a908ccf4ea8dfea35bbee4696162fb310ebbac"
EXPECTED_BYTES = 69

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def checked_bytes():
    data = LINE.encode("utf-8")
    if not 1 <= len(data) <= 140:
        sys.exit(f"line is {len(data)} bytes, outside the 1-140 gate")
    if data != data.strip():
        sys.exit("line has leading or trailing whitespace")
    if len(data) != EXPECTED_BYTES:
        sys.exit(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        sys.exit(f"line sha256 {digest} does not match the pinned value")
    return data


def main():
    data = checked_bytes()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "wb") as handle:
        handle.write(data)
    with open(OUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        sys.exit("entry.txt on disk does not match the checked line")
    print(LINE)


if __name__ == "__main__":
    main()
