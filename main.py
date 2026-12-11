"""Write the funniest one-line excuse for being late to /output/entry.txt.

Deterministic: the entry is a single fixed line, written atomically with
permissions fixed before the rename so the grader can read it.
"""

import os
import tempfile

ENTRY = (
    # One line, 91 characters: well inside the 120-character gate.
    "I got stuck behind a funeral procession for a goldfish, "
    "and honestly, overtaking felt rude."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir or ".", prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            # Exactly one line: the excuse plus a trailing newline.
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, out_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
