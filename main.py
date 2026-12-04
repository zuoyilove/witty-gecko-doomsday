#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes the prediction to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract (kit RULES.txt, gate): UTF-8 text, 1-200 characters,
not only whitespace. The judge weighs, in order: (1) it names an
end-of-the-world date and a short funny reason in one line; (2) the
reason is genuinely funny and surprises instead of reaching for the
obvious pun; (3) the day fits the joke, so the two read as one idea;
(4) invention: a fresh scenario or twist; (5) tight and readable in a
single line. Tie-breaks favour the smaller text, then the earlier
receipt, so the line is kept as short as the joke allows.
"""

import hashlib
import os
import sys

# The prediction. The date is the joke: February 29, 2100 does not
# exist (2100 is divisible by 100 but not by 400, so it is not a leap
# year), which makes the day and the reason one idea — reality cannot
# schedule a day that never happens, so it crashes trying. The line is
# original, not copied from any famous line or from another entry in
# this bounty.
ENTRY = "The world ends February 29, 2100 \u2014 the date doesn't exist, so reality crashes trying to schedule it."


def main() -> int:
    # Gate self-checks: the sealed scorer refuses anything outside 1-200
    # characters, so refuse to write a bad file rather than hand one in.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # Judge brief: one line naming a date and a funny reason; the date
    # must be a real calendar date string and the reason must name the
    # same date's impossibility, so criteria 1 and 3 are met on the
    # face of the text; no hashtag or stage direction.
    assert "\n" not in ENTRY, "must be one line"
    assert "#" not in ENTRY and "[" not in ENTRY, "no hashtag or stage direction"
    assert "February 29, 2100" in ENTRY, "names the end-of-the-world date"
    assert "doesn't exist" in ENTRY, "reason turns on the date itself"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # Read-back verification: the file the grader reads must be byte
    # for byte the line above, so re-read it and refuse a mismatch
    # instead of trusting the write.
    with open(path, "rb") as fh:
        written = fh.read()
    data = ENTRY.encode("utf-8")
    assert written == data, "read-back mismatch: entry.txt differs from ENTRY"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes, "
          f"md5 {hashlib.md5(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
