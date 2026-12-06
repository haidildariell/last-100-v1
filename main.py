"""Entry generator for the make.fun bounty
"What You'd Do With Your Last $100".

Writes one line (1-280 characters) to entry.txt inside OUTPUT_DIR
(default /output). Stdlib only, deterministic, no network access.
"""

import os

ENTRY = (
    "I'd spend $85 on a pair of New Balance 610s for my mom's swollen feet "
    "and $15 on a birthday card, since she's walked everywhere for forty "
    "years, then watch her try them on and notice she stuffs the toes with "
    "newspaper so they don't look too big."
)


def build_entry():
    """Return the validated entry line (1-280 chars, no blank)."""
    text = ENTRY.strip()
    if not text or len(text) > 280:
        raise SystemExit("entry must be 1-280 characters, got %d" % len(text))
    return text


def write_entry(out_dir, text):
    """Write the entry line to entry.txt inside out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    text = build_entry()
    path = write_entry(out_dir, text)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
