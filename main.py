"""World's worst alarm clock vs an impossibly sleepy orange cat.

Caption-free cartoon: the clock has tried the megaphone, the cymbals and
the feather; the cat, in pink earmuffs, muffles the megaphone in its sleep.
Writes the 1024x1024 PNG entry to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "cat.png")


def main():
    with open(ART, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "cat.png is not a PNG"
    assert len(data) <= 1048576, len(data)
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.png"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.png"
    shutil.copyfile(ART, path)
    print(len(data), path)


if __name__ == "__main__":
    main()
