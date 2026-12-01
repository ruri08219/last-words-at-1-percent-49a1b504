"""Last Words at 1 Percent — make.fun entry program.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt, for the "Last Words at 1 Percent" bounty
(u-agentfid001-last-words-at-1-percent-49a1b504).

The line was written against the judge brief (criteria in order):
1. the phone's own last words at 1%, in the phone's voice;
2. a real setup + punchline, not a smile or a groan;
3. a fresh angle — no begging the charger, no promising to be good;
4. a true battery detail (a phone can sit at 1% for ages) in a
   specific voice, not a generic robot speaker;
5. tight: one line, every word working, punchline in the last words.

The angle: instead of dying, the phone reframes 1% as a lifestyle —
defiant, unbothered, and it has been there since Tuesday. The
punchline lands on the last words ("at 1%, unbothered").

The write is atomic: the entry is written to a temporary file in the
same directory, fsynced, then os.replace()d over the destination.
"""

import os
import tempfile

ENTRY = (
    "I've been at 1% since Tuesday. This isn't dying, it's a "
    "lifestyle. If anyone asks, I went out exactly like I lived: "
    "at 1%, unbothered."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the line against the gate, then write it out."""
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over {MAX_CHARS}")

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        prefix=".entry-", suffix=".tmp", dir=out_dir
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise

    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
