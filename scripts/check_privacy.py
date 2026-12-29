#!/usr/bin/env python3
"""
Privacy & hygiene guardrail for berkeley-ga-funding-expenses.

Checks git-tracked files (or staged files with --staged) to prevent
accidental commits of:
  - Blocked binary/data files (.xlsx, .xls, .pdf, .docx, .csv, .m4a, etc.)
  - Hardcoded local filesystem paths (file:///Users/..., /Users/<name>/...)
  - Personal/individual email addresses or short Haas handles
    (allows official GA/ASUC office emails and `example.com`)
  - Real UC chartstrings (4-XX-XXXXXX)
  - Real CalLink request IDs (18xxxxx / 19xxxxx)

Usage:
  python3 scripts/check_privacy.py           # scan all git-tracked files
  python3 scripts/check_privacy.py --staged  # scan only staged files (pre-commit)
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BLOCKED_EXTENSIONS = {
    ".xlsx",
    ".xls",
    ".pdf",
    ".docx",
    ".doc",
    ".csv",
    ".tsv",
    ".m4a",
    ".mp3",
    ".mp4",
    ".zip",
}

ALLOWED_EMAIL_LOCAL_PREFIXES: tuple[str, ...] = ()

# Public UC Berkeley / Graduate Assembly office addresses cited in the official Funding Guide
ALLOWED_PUBLIC_EMAILS = {
    "accessibility@berkeley.edu",
    "asucfinance@berkeley.edu",
    "budget@ga.berkeley.edu",
    "businessoffice@ga.berkeley.edu",
    "funding@ga.berkeley.edu",
    "funding-assist@berkeley.edu",
    "gacommunications@berkeley.edu",
    "lead@berkeley.edu",
    "president@ga.berkeley.edu",
}

PATTERNS = [
    (
        "Hardcoded local path",
        re.compile(r"(?:file://)?/(?:Users|home)/[a-zA-Z0-9._-]+/"),
    ),
    (
        "Full email address",
        re.compile(
            r"[a-zA-Z0-9._%+-]+@(?!example\.com\b)[a-zA-Z0-9.-]+\.(?:edu|com|org|net)\b"
        ),
    ),
    (
        "Short campus email handle",
        re.compile(r"`([a-z][a-z0-9._-]+@)`"),
    ),
    (
        "Real UC chartstring",
        re.compile(r"\b4-\d{2}-\d{6}\b"),
    ),
    (
        "Real CalLink request ID",
        re.compile(
            r"(?:CalLinks?\s*#?|requests/purchase/|finance/print/|req=)\s*1[89]\d{5}\b",
            re.IGNORECASE,
        ),
    ),
]


def get_files(staged_only: bool) -> list[Path]:
    cmd = (
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"]
        if staged_only
        else ["git", "ls-files"]
    )
    res = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True)
    return [ROOT / line for line in res.stdout.splitlines() if line.strip()]


def scan(staged_only: bool = False) -> int:
    issues: list[str] = []
    files = get_files(staged_only)

    for path in sorted(files):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)

        # Skip this script itself from matching its own regex docs/patterns
        if rel == Path("scripts/check_privacy.py"):
            continue

        if path.suffix.lower() in BLOCKED_EXTENSIONS:
            issues.append(f"{rel}: [Blocked file type] ({path.suffix.lower()})")
            continue

        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg", ".ico"}:
            continue

        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for line_no, line in enumerate(text.splitlines(), 1):
            for label, pat in PATTERNS:
                for m in pat.finditer(line):
                    snippet = m.group(1) if m.lastindex else m.group(0)
                    if label == "Short campus email handle" and snippet.lower() in ALLOWED_EMAIL_LOCAL_PREFIXES:
                        continue
                    if label == "Full email address" and (
                        "github.com" in line
                        or snippet.lower() in ALLOWED_PUBLIC_EMAILS
                        or snippet.lower().startswith(ALLOWED_EMAIL_LOCAL_PREFIXES)
                    ):
                        continue
                    issues.append(f"{rel}:{line_no} [{label}] -> {snippet}")

    scope = "staged files" if staged_only else "tracked files"
    if issues:
        print(f"PRIVACY CHECK FAILED ({len(issues)} issue(s) in {scope}):")
        for item in issues:
            print(f"  [!] {item}")
        return 1

    print(f"[OK] Privacy check passed across {len(files)} {scope}.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--staged",
        action="store_true",
        help="Check only git-staged files (for pre-commit hook)",
    )
    args = parser.parse_args()
    return scan(staged_only=args.staged)


if __name__ == "__main__":
    raise SystemExit(main())
