#!/usr/bin/env python3
"""news-image-20261126 entry runner (account b262, bounty news-image-20261126).

Copies the pre-rendered entry.png from this repository into the output
directory the grader provides via MAKEFUN_OUTPUT_DIR.

Standard library only: os + shutil + sys. No PIL, no numpy, no tempfile,
no mkstemp, no os.replace — the copy goes straight to its final path with
shutil.copyfile so the output keeps mode 0644 and stays readable by the
scorer running as another user.
"""

import os
import shutil
import sys

ENTRY = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out_dir, ENTRY)
    if not os.path.isfile(src):
        sys.stderr.write("missing entry image: %s\n" % src)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != os.path.getsize(src):
        sys.stderr.write("copy size mismatch: %s\n" % dst)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
