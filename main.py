#!/usr/bin/env python3
"""The One Percent Excuse — make.fun bounty entry.

Writes the laptop's excuse for dying at one percent battery to
/output/entry.txt: one line, 1-200 UTF-8 characters, no trailing newline.
"""
import os
import stat

EXCUSE = (
    "I stretched one percent into forty minutes so you could hit save "
    "\u2014 you opened another tab instead, so I\u2019m taking your unsaved "
    "document with me."
)


def main() -> None:
    text = EXCUSE
    if not (1 <= len(text.encode("utf-8")) <= 200):
        raise SystemExit("excuse must be 1-200 UTF-8 characters")
    if not text.strip():
        raise SystemExit("excuse must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back verification: what the judge reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise SystemExit("read-back mismatch")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit("entry.txt must be mode 0644, got %o" % mode)
    if len(back.encode("utf-8")) != len(text.encode("utf-8")):
        raise SystemExit("byte length changed on write")


if __name__ == "__main__":
    main()
