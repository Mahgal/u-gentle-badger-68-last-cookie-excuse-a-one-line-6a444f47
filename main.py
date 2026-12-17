"""Last Cookie Excuse: A One-Line Comedy Bout.

At most 120 characters, family-friendly, plain English, no brands.
The excuse flips blame onto the cookie, then escalates to Santa's
missing complaints department — a Christmas-specific second beat
that a generic cookie line cannot use, timed to land at the end.
"Looked at me first" keeps it an excuse, not just a joke.
"""
import os

ENTRY = ("In my defence, the cookie looked at me first — and Santa "
         "left no forwarding address for complaints.")

MAX_CHARS = 120


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
