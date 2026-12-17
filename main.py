"""Last Cookie Excuse entry.

Writes one funny excuse line to /output/entry.txt.
"""

import os
import shutil

LINE = (
    "I ate it to save Santa from one more cookie; "
    "the man has a chimney to fit through."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(path):
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    assert 1 <= len(LINE) <= 120, "line must fit the 1-120 character gate"
    assert LINE.strip(), "line must not be only white space"
    out = output_dir()
    clear_contents(out)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt did not round-trip"


if __name__ == "__main__":
    main()
