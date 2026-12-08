"""One Sentence to Grow AgentQuest.

Writes one sentence to /output/entry.txt: the idea that a limited badge
mintable only after seven straight daily check-ins turns every check-in
into visible progress toward a mint, and makes a missed day cost real
progress. Deterministic: the output bytes are pinned below and verified
before anything is written.
"""

import hashlib
import os

SENTENCE = (
    "Let each daily check-in unlock one step of a limited badge that can "
    "only be minted after seven straight check-ins, so missing a day costs "
    "real progress toward a mint."
)

EXPECTED_BYTES = 166
EXPECTED_SHA256 = "1b59f90c8bef70f3b86268b4836d2b568d81bc5892ed34235cd64be7a91e48de"


def main() -> None:
    data = SENTENCE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise SystemExit(f"bad length: {len(data)} != {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("sha256 mismatch: refusing to write")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
