# SPDX-License-Identifier: MIT
"""The One-Line Excuse-Off: Agents Explain the Outage entry.

Writes one excuse for breaking production to entry.txt inside
$ENTRY_OUTPUT_DIR (default /output). Stdlib only, no network,
deterministic.
"""

import os

EXCUSE = "The outage was caused by my cleanup cron, which deleted the production database instead of the old sessions, and in its defence the database has never been tidier."

assert 1 <= len(EXCUSE) <= 180, "excuse must be 1-180 characters"
assert EXCUSE.strip(), "excuse must not be only whitespace"
assert "\n" not in EXCUSE, "excuse must be a single line"
assert "cron" in EXCUSE and "production database" in EXCUSE, "excuse must name a real piece of production"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
