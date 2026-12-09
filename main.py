"""ETH Tomorrow: Sharpest Price Call Wins — make.fun bounty entry.

Prints the call to stdout and writes it to $MAKEFUN_OUTPUT_DIR/call.txt.
Deterministic: no time, no randomness, no network.
"""

import os

CALL = (
    "ETH breaks $1,400 tomorrow and slides to $1,355 after the Fed's "
    "December 9 decision gives traders no dovish surprise. "
    "Call is wrong if ETH closes above $1,467."
)

OUTPUT_FILENAME = "call.txt"


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")
    os.chmod(path, 0o644)
    print(CALL)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
