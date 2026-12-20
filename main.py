"""Entry: funniest one-line alarm clock review.

One line, at most 140 characters, written to entry.txt in
the output directory. The review blurb for the snooze
button: a product that works exactly as promised, framed
as a personal betrayal.
"""
import os

# Revised twice: 'personal betrayal' is the half-awake
# verdict after the one-star opener (97 chars).
TEXT = (
    "One star. It wakes me exactly when I told it to, and "
    "somehow that feels like a personal betrayal."
)


def check_line(line):
    # Review voice first, then the unreasonable complaint:
    # it did its job, and that is the offence.
    assert line.startswith("One star.")
    assert line.endswith("betrayal.")
    assert len(line.split()) >= 12
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 140, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
