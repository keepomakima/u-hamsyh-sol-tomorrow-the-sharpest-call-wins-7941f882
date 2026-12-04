import os
import sys

ENTRY = "SOL closes Sat 5 Dec at $66.94. The Dec 3 quantum flush ran $71.53 to $62.35, no attack shown, Solana's Mar 2027 post-quantum roadmap answered it, and relief topped at $69.90 on flat ETF flows after Nov's $63.2M outflows, so the bounce stalls at half the $9.18 drop; a close below $62.35 voids it."


ENTRY_FILENAME = "entry.txt"
OUTPUT_DIR = "/output"


def write_entry(text):
    """Write the entry text to the output file (UTF-8, no newline translation)."""
    out_dir = os.environ.get("OUTPUT_DIR", OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, ENTRY_FILENAME), "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    text = ENTRY
    assert 1 <= len(text) <= 300, "entry must be 1-300 characters"
    assert text.strip(), "entry must not be only whitespace"
    write_entry(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
