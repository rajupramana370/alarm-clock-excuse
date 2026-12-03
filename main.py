"""I Hit Snooze on Myself - a make.fun entry.

The program writes one line to /output/entry.txt: the funniest
one-line excuse an alarm clock gives for failing to wake its owner.
The gate allows 1 to 100 characters of UTF-8 text.

The excuse is a self-deprecating twist on the snooze button: the
alarm clock admits it hit snooze on itself, because even clocks
need five more minutes. It is on subject (an alarm clock failing
to wake its owner), fresh (the clock is the one snoozing, not the
owner), and tight enough to land in one read. The line is also
guarded against non-printable characters, so control characters
can never slip into the judged text.
"""

import os

LINE = "I hit snooze on myself. Even clocks need five more minutes."
MAX_CHARS = 100


def write_entry() -> str:
    """Write LINE to entry.txt and return the path used."""
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            return path
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


def main() -> None:
    # The gate only judges lines of 1 to 100 characters; fail loudly
    # here rather than silently submitting an invalid entry.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate wants 1-{MAX_CHARS}"
    # The gate reads one text: a newline inside the line would split it,
    # so refuse one here rather than submitting a broken entry.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    # The judged text must contain only printable characters: a stray
    # control character would corrupt what the gate reads.
    assert LINE.isprintable(), "line must contain only printable characters"
    path = write_entry()
    # Read the file back and verify the gate sees exactly what we wrote:
    # one line, UTF-8, non-blank, within the 100-character limit, and the
    # same number of bytes as the line encodes to.
    with open(path, "r", encoding="utf-8") as fh:
        saved = fh.read()
    assert saved == LINE, "entry.txt content differs from LINE"
    assert saved.strip(), "entry.txt must not be only whitespace"
    assert len(saved.encode("utf-8")) == len(LINE.encode("utf-8")), "byte length mismatch"
    print(f"wrote {len(LINE)} chars to {path} (verified read-back)")
    print(LINE)


if __name__ == "__main__":
    main()
