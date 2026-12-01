"""Sell ice to a penguin in one line.

The program writes exactly one pitch line to entry.txt in the output
directory the harness provides (MAKEFUN_OUTPUT_DIR, falling back to
/output). The line is a single line of at most 199 characters: it opens
by conceding the obvious objection (a penguin already stands on ice all
day), then gives three reasons to buy this particular cube -- a mirror
finish for checking its tuxedo, a lifetime warranty on something that
melts, and a story the whole colony will waddle over to hear -- so the
sale rests on vanity, an absurd guarantee and social proof instead of
the snow, cold and fish jokes every other pitch reaches for.
"""

import os

LINE = (
    "You stand on ice all day, sir \u2014 but this hand-cut cube has a mirror "
    "finish for your tuxedo, a lifetime warranty, and a story so good the "
    "whole colony will waddle over to ask where you bought it."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-199")
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no extra whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
