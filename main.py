"""Small Refactor, 214 Files, One Line.

Writes one line (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt): the
funniest one-line commit message an AI agent could write after its
"small refactor" quietly touched 214 files.

Deadpan understatement mined against the scale: one exact, pointless
rename across 214 files, a cheerful "tests pass, prod is fine", and
the reversal lands on a second victim — the database has filed for
divorce. The judge weighs subject first, then funniness, the
small-vs-214 gap, commit-voice, and economy.
"""

import os

TEXT = "refactor: rename isReady to isReady2 across 214 files; tests pass, prod is fine, and the database has filed for divorce"

MAX_CHARS = 140

_FORBIDDEN_RANGES = (
    (0x0000, 0x001F),
    (0x007F, 0x007F),
    (0x0085, 0x0085),
    (0x2028, 0x2029),
)


def validate(text):
    """Reject text that would fail the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty or whitespace only")
    for ch in text:
        code = ord(ch)
        for low, high in _FORBIDDEN_RANGES:
            if low <= code <= high:
                raise ValueError(
                    "entry text contains forbidden character U+%04X" % code
                )
    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError("entry must be a single line, got %d" % len(lines))
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    # A commit message about the small refactor must name the scale
    # (214 files) and read as a commit subject line.
    if not text.startswith("refactor:") or "214 files" not in text:
        raise ValueError("entry must be a refactor commit naming 214 files")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
