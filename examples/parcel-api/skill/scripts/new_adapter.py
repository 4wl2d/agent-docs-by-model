#!/usr/bin/env python3
"""Create the adapter of a new carrier and list the codes in its sample.

    new_adapter.py NAME      run in the project folder; needs fixtures/carriers/NAME.json

Runs `pnpm carrier:new NAME`, then `pnpm carrier:verify NAME` once. It does not
fill in codes.ts, because only the carrier's code list says what a code means.
"""
import re
import subprocess
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2 or not re.fullmatch(r"[a-z][a-z0-9-]*", sys.argv[1]):
        sys.exit("error: give one carrier name in lowercase")
    name = sys.argv[1]
    sample, folder = Path(f"fixtures/carriers/{name}.json"), Path(f"src/carriers/{name}")
    if not Path("package.json").is_file():
        sys.exit("error: wrong folder; run this in the project folder")
    if not sample.is_file():
        sys.exit(f"error: no sample at {sample}")
    if folder.exists():
        sys.exit(f"error: adapter exists at {folder}")
    if subprocess.run(["pnpm", "carrier:new", name]).returncode:
        sys.exit("error: pnpm carrier:new failed; its message is above")
    subprocess.run(["pnpm", "carrier:verify", name])    # codes are still unmapped here, so its exit code says nothing
    print(f"next: fill {folder}/codes.ts")
    return 0


if __name__ == "__main__":
    sys.exit(main())
