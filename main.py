#!/usr/bin/env python3
"""Copy the bundled entry.png to the output directory.

Stdlib only. Verifies the copy byte-for-byte with SHA-256 and enforces
the 1 MiB size limit. Never deletes the output folder; only writes the
file inside it.
"""
import hashlib
import os
import shutil
import sys

MAX_BYTES = 1024 * 1024


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the 1 MiB limit" % size,
              file=sys.stderr)
        return 1

    shutil.copyfile(src, dst)
    src_hash = sha256_of(src)
    dst_hash = sha256_of(dst)
    if src_hash != dst_hash:
        print("copy verification failed: sha256 mismatch", file=sys.stderr)
        return 1
    dst_size = os.path.getsize(dst)
    if dst_size > MAX_BYTES:
        print("copied entry.png is over the 1 MiB limit", file=sys.stderr)
        return 1
    print("sha256: %s" % dst_hash)
    print("size: %d bytes" % dst_size)
    print("wrote %s" % dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
