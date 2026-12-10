#!/usr/bin/env python3
"""Entry for make.fun 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes one line (<=199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os
import sys

LINE = (
    "Your session expired: the website forgot everything you wrote "
    "but remembers, with total confidence, that your password is wrong."
)


def resolve_output_dir() -> str:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def write_entry(path: str) -> None:
    if os.path.exists(path):
        os.chmod(path, 0o600)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


def verify_entry(path: str) -> bool:
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    checks = []
    checks.append(1 <= len(written) <= 199)
    checks.append(written == LINE)
    checks.append("\n" not in written)
    for passed in checks:
        if not passed:
            return False
    print("wrote %d chars to %s" % (len(written), path), file=sys.stderr)
    return True


def main() -> int:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    if verify_entry(path):
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
