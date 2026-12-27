#!/usr/bin/env python3
"""Write a one-line restaurant review in the voice of a smoke detector."""

import os
import sys

# Chosen from several drafts for an instant detector-voice hook, a vivid
# charcoal-chicken image, and the relatable detail of fanning the alarm.
REVIEW = (
    "BEEP BEEP: zero stars. The 'blackened' chicken was charcoal, "
    "my screaming was the dinner bell, and he fanned me with the menu "
    "instead of the smoking pan."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
