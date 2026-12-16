#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 heavydms.
"""Pre-publish privacy scan. Run from the repository root: python3 tools/check_publish.py

Fails (exit 1) on:
  - JPEG files with EXIF/XMP/maker-note (APP1..APP15) or comment segments, PNGs with eXIf/tEXt/iTXt
    chunks other than matplotlib's Software tag, and HEIC/MOV/MP4 originals anywhere in the tree;
  - private-range IPv4 addresses, MAC addresses, and home-directory paths in text files;
  - any string listed in .publish-denylist (one per line, case-insensitive; the file is untracked,
    so the strings you are guarding against are never themselves published).
Scans tracked and untracked files, skipping .git and anything .gitignore excludes.
"""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEXT_EXT = {".md", ".csv", ".py", ".sh", ".ino", ".html", ".txt", ".json", ""}
BANNED_EXT = {".heic", ".mov", ".mp4", ".sr", ".bin", ".vcd"}
PATTERNS = {
    "private IPv4": re.compile(r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}\b"),
    "MAC address": re.compile(r"\b[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}\b"),
    "home path": re.compile(r"(/Users/[^/\s]+|/home/[^/\s]+|[A-Za-z]:\\Users\\[^\\\s]+)"),
}


def files():
    out = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    return [ROOT / p for p in out.splitlines() if p and (ROOT / p).is_file()]


def jpeg_problems(b):
    i, bad = 2, []
    while i + 4 <= len(b) and b[i] == 0xFF:
        m = b[i + 1]
        if m == 0xDA:
            break
        n = int.from_bytes(b[i + 2:i + 4], "big")
        if m == 0xFE or 0xE1 <= m <= 0xEF:
            bad.append(f"segment 0x{m:02X}")
        i += 2 + n
    return bad


def png_problems(b):
    i, bad = 8, []
    while i + 8 <= len(b):
        n = int.from_bytes(b[i:i + 4], "big"); t = b[i + 4:i + 8]; data = b[i + 8:i + 8 + n]
        if t == b"eXIf" or (t in (b"tEXt", b"iTXt", b"zTXt") and not data.startswith(b"Software\x00Matplotlib")):
            bad.append(f"chunk {t.decode()}")
        i += 12 + n
    return bad


def main():
    deny_file = ROOT / ".publish-denylist"
    deny = [l.strip().lower() for l in deny_file.read_text().splitlines()
            if l.strip() and not l.startswith("#")] if deny_file.exists() else []
    problems = []
    for f in files():
        rel = f.relative_to(ROOT); ext = f.suffix.lower()
        if rel.name in ("LICENSE", "LICENSE-docs", ".publish-denylist") or rel == pathlib.Path("tools/check_publish.py"):
            continue
        b = f.read_bytes()
        if ext in BANNED_EXT:
            problems.append(f"{rel}: file type {ext} is not published"); continue
        if ext in (".jpg", ".jpeg"):
            problems += [f"{rel}: {p}" for p in jpeg_problems(b)]
        elif ext == ".png":
            problems += [f"{rel}: {p}" for p in png_problems(b)]
        if ext in TEXT_EXT or ext in (".jpg", ".jpeg", ".png"):
            text = b.decode("utf-8", "replace")
            if ext in TEXT_EXT:
                for name, rx in PATTERNS.items():
                    for m in rx.finditer(text):
                        problems.append(f"{rel}: {name}: {m.group(0)}")
            low = text.lower()
            for d in deny:
                if d in low:
                    problems.append(f"{rel}: denylisted string (line {deny.index(d) + 1} of .publish-denylist)")
    for p in problems:
        print(p)
    print(f"{len(problems)} problem(s)" if problems else "clean")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
