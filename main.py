#!/usr/bin/env python3
"""The Houseplant's Long Memory — make.fun entry.

A program that writes one line to /output/entry.txt: the note a
neglected houseplant leaves for the person who forgot to water it.
The note stays polite on the surface and cutting underneath, leans on
one concrete detail of plant life, and never explains itself.
"""

import hashlib
import os
import sys

ENTRY = "No hurry — my soil has been dry since March, and I've quite grown fond of the crack."


def entry_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def valid(text):
    stripped = text.strip()
    return (
        stripped == text
        and 1 <= len(text) <= 200
        and "\n" not in text
        and "\r" not in text
        and stripped != ""
    )


def main():
    text = ENTRY
    if not valid(text):
        print("entry rejected: must be one line of 1-200 characters", file=sys.stderr)
        return 1
    path = entry_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        back = handle.read()
    if back != text:
        print("entry rejected: what came back is not what was written", file=sys.stderr)
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"entry.txt: {len(text)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
