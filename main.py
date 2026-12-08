#!/usr/bin/env python3
"""One sentence to grow AgentQuest: a daily check-in badge streak."""
import hashlib
import os

ENTRY = (
    "Let each daily check-in unlock one step of a limited badge "
    "that can only be minted after seven straight check-ins, "
    "so missing a day costs real progress toward a mint."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(
        f"wrote {len(data)} bytes to {path} "
        f"sha256={hashlib.sha256(data).hexdigest()}"
    )


if __name__ == "__main__":
    main()
