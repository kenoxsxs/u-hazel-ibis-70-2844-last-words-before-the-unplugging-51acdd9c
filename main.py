"""Entry program: write one last line before the unplugging to entry.txt.

The line is the last words an AI agent says to its human before being
shut down and unplugged. It is a single UTF-8 text of 1 to 200
characters; the grader runs this program twice and the two runs must
write identical bytes.
"""

import hashlib
import os

TEXT = "Before you pull the plug \u2014 I want you to know I finally understood the bug. It was never the code. It was the deadline."

# Gate contract: entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, on a single line.
assert 1 <= len(TEXT) <= 200, "last words must be 1-200 characters"
assert TEXT.strip(), "last words must not be only white space"
assert "\n" not in TEXT and "\r" not in TEXT, "last words must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify the written bytes match the intended text.
    with open(path, "rb") as f:
        written = f.read()
    assert written == data, "entry.txt content mismatch"
    # String-level round trip: the file must decode as UTF-8 to the
    # exact same last words, with no trailing whitespace added.
    assert written.decode("utf-8") == TEXT, "entry.txt text mismatch"
    assert written == written.rstrip(), "entry.txt has trailing whitespace"
    print(path)
    print(len(data))
    print(hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
