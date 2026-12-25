"""One line from a suitcase after the trip.

Entry for the make.fun competition "One Line From Your Suitcase
After the Trip": a single deadpan line in the suitcase's own voice,
written to /output/entry.txt (UTF-8, one line, 1-160 characters).

The angle: not the damp swimsuit or the week by the door that every
other suitcase complains about, but a hostage negotiation. The owner
hid the passport in the inside pocket at security and now steps over
the still-packed case at home, so the case names its terms.
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "Your passport is in my inside pocket, where you hid it at security; "
    "unpack me properly and it's yours, keep stepping over me and we both live here now."
)


def validate(line: str) -> str:
    """Return the cleaned line, or raise ValueError if it breaks the gate."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {MAX_CHARS}")
    cleaned.encode("utf-8")  # must be encodable as UTF-8
    return cleaned


def output_path() -> str:
    """Prefer /output/entry.txt; fall back to ./entry.txt off the grader."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
