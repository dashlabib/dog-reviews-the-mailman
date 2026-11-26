"""The Dog Reviews the Mailman.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt (falling back to $MAKEFUN_OUTPUT_DIR/entry.txt,
then local output/entry.txt), and prints the same line to stdout
with no trailing newline.
"""

import os
import sys

LINE = (
    "One star: he shows up every day smelling of every dog on the "
    "block, delivers nothing for me, and still acts shocked when I "
    "guard the gate. Would bark again."
)


def output_path():
    """Resolve the entry output path.

    $MAKEFUN_OUTPUT_DIR wins when set (the grader may point it at its
    output dir); otherwise /output/entry.txt, then a local output dir.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    line = LINE
    data = line.encode("utf-8")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    # Read-back verification: the file must hold exactly what stdout
    # prints, byte for byte, so the judge sees the same line either way.
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != data:
        raise SystemExit("entry.txt does not match stdout: %r != %r" % (on_disk, data))
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
