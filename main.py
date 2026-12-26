#!/usr/bin/env python3
"""Write the one-line post-mortem entry to /output/entry.txt."""

import os

ENTRY = (
    "At 17:58 on Friday we set every Redis TTL to zero for freshness; "
    "400 pods stampeded Postgres, drained its 200 connections, and prod "
    "died of enthusiasm."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
