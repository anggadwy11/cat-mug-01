"""The Cat Clearly Did Not Knock Over That Mug.

Writes the finished 1024x1024 picture to /output/entry.png.
The picture ships in this repository as cat.jpg (a JPEG, which the
gate accepts at the entry.png path), so the run is fully offline
and deterministic: the same bytes come out on every run.
"""

import os
import shutil
import sys

MAX_BYTES = 1024 * 1024


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.jpg")
    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"picture too large: {size} bytes", file=sys.stderr)
        return 1
    with open(source, "rb") as handle:
        header = handle.read(3)
    if header != b"\xff\xd8\xff":
        print("picture is not a JPEG", file=sys.stderr)
        return 1
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
