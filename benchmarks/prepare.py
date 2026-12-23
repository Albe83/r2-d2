#!/usr/bin/env python3
"""Download, verify and validate the pinned ChaosNLI v1.0 corpus."""

from __future__ import annotations

import sys

from benchlib import DataError, LOCK_PATH, SUBSET_ORDER, load_lock, prepare_datasets


def main():
    try:
        lock, files = load_lock(LOCK_PATH)
        items = prepare_datasets(download=True)
    except (DataError, OSError) as error:
        print(f"prepare failed: {error}", file=sys.stderr)
        return 1
    print(f"ChaosNLI revision {lock['revision']}")
    for subset in SUBSET_ORDER:
        entries = len(items[subset])
        print(
            f"{subset}: {entries} records, sha256={files[subset]['sha256']}, "
            f"license={lock['license']}"
        )
    print(f"Validated {sum(len(rows) for rows in items.values())} records across {len(SUBSET_ORDER)} subsets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
