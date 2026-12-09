#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one sharp git commit subject for a Friday 5 PM production hotfix.

The line names what broke (checkout returning 500s) and states plainly that
it is fixed, in the fewest hard words. Its only humour is the hour itself:
5pm on a Friday, fixed, going home. No ticket noise, no exclamation marks,
no explaining. Standard library only.
"""

import os

ENTRY = "hotfix: checkout 500s at 5pm Friday, fixed, going home"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
