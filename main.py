"""make.fun bounty: Sum up 3 December's world news in one image.

Deterministic entry program. It copies the pre-generated image
entry.png (bundled in this repo, next to this file) to
/output/entry.png. No network access, no randomness, no timestamps,
no image regeneration at runtime -- so two runs write identical bytes.
Python 3.13, standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"error: source image not found: {src}", file=sys.stderr)
        return 1
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
