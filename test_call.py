"""Local checks for the ETH Tomorrow entry (not part of the graded run).

Verifies: program exits 0, stdout and call.txt match the call,
call is <= 240 chars, and two runs are identical (deterministic).
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from main import CALL  # noqa: E402


def main() -> int:
    out_dir = os.path.join(HERE, "output")
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
    results = []
    for _ in range(2):
        proc = subprocess.run(
            [sys.executable, "main.py"],
            cwd=HERE,
            env=env,
            capture_output=True,
            text=True,
            timeout=60,
        )
        assert proc.returncode == 0, f"exit {proc.returncode}: {proc.stderr}"
        results.append(proc.stdout.strip())
    assert results[0] == results[1], "non-deterministic stdout"
    assert results[0] == CALL, f"stdout mismatch: {results[0]!r}"
    with open(os.path.join(out_dir, "call.txt"), encoding="utf-8") as f:
        content = f.read().strip()
    assert content == CALL, f"call.txt mismatch: {content!r}"
    assert len(CALL) <= 240, f"call is {len(CALL)} chars, over 240"
    # Direction + catalyst + invalidation must all be present.
    for token in ("$1,400", "$1,355", "$1,467", "Fed"):
        assert token in CALL, f"missing token {token}"
    print(
        f"OK: call is {len(CALL)} chars; stdout and call.txt match; "
        "deterministic across 2 runs."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
