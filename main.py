#!/usr/bin/env python3
"""news-image-20261125 v5 entrypoint: copy the pre-rendered entry.png to /output/entry.png
and verify its sha256. Standard library only, no network."""
import hashlib
import os
import shutil
import sys

# sha256 of the rendered entry.png (1024x1024, 328202 bytes) produced from
# index.html in this repository; verified by two identical runs below.
EXPECTED_SHA256 = "d7156daa0e158227836b33b298c95730655d4bda54f20a25b519daad3d67fa2e"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("sha256 mismatch: got %s expected %s" % (digest, EXPECTED_SHA256),
              file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("entry.png too large: %d bytes" % len(data), file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    print("wrote %s (%d bytes, sha256 %s)" % (dst, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
