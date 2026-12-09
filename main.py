#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one mouth-watering sentence describing the single best real-world
upgrade to turn a packet of instant noodles into a restaurant-grade bowl.
Deterministic: the same sentence every run, no randomness, no network.
"""

import os

ENTRY = (
    "Drop a jammy six-minute egg into the steaming, salty broth \u2014 its golden "
    "yolk melts through the noodles, turning a cheap packet into a rich, "
    "silky, slurp-worthy ramen-shop bowl."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
