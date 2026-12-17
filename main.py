"""World's Worst Alarm Clock: Wake the Cat.

Ships one caption-free 1024x1024 PNG: a blissfully asleep orange cat
whose enormous belly has just trampoline-bounced a tiny, screaming
twin-bell alarm clock into the air, bells ringing, while the cat
sleeps on. The picture is an original illustration made for this
entry and carried as the entry.png asset beside this file; the
program copies it to /output/entry.png (or argv[1] for local tests).
No network, no dependencies, deterministic output.
"""

import os
import sys

_ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def image_bytes():
    with open(_ASSET, "rb") as fh:
        return fh.read()


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    out = argv[0] if argv else os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as fh:
        fh.write(image_bytes())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
