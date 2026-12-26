#!/usr/bin/env python3
"""Copy the entry image to /output/entry.png.

The picture is a golden retriever sitting proudly in front of a sofa
whose cushion has exploded into white fluff, wearing a crown of that
fluff and a transparently innocent grin, as if nothing happened.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    destination = "/output/entry.png"
    os.makedirs("/output", exist_ok=True)
    # Clear only a stale copy of our own artifact. Never remove the
    # /output mount itself, and never let cleanup fail the run.
    try:
        if os.path.lexists(destination):
            os.remove(destination)
    except OSError:
        pass
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
