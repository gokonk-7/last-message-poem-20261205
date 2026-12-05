# main.py — make.fun "A Poem for the Last Message You Never Sent" entry
# (Python 3.13, stdlib only).
#
# The entry is one original English poem, "The Draft", embedded below as a
# constant. This program writes it to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR/entry.txt) and nothing else: no network, no extra
# files, deterministic (two runs write byte-identical output).
#
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# Gate (sealed scorer): entry.txt must be UTF-8 text of 1 to 1000
# characters, not only whitespace. The poem is 738 characters, checked
# here as a local warning on stderr; the gate itself re-checks the file.
# The poem carries one image end to end: a draft typed at 2:14 a.m., a
# thumb resting on send, then delete, letter by letter. It is written
# plain, with no em-dashes, no not-X-but-Y contrasts, no forced triads
# and no dramatic one-line closer, so the feeling does the work.

import os
import sys
from pathlib import Path

POEM = """The Draft

2:14 a.m. The screen is the only light in the room.
Your name sits at the top of an empty box,
and under it, the words I already typed.

I miss you. I typed it twice.
The cursor blinks after the period,
patient as a held breath.

My thumb rests on send. It has rested there
for eleven minutes. The phone warms in my hand.
Outside, a motorbike passes, then nothing.

I read the sentence again. It sounds smaller now,
a coin dropped down a well I cannot hear land.
I press delete instead, letter by letter,

until the box is empty and your name
is only a name again. The screen goes dark.
In the morning the draft will still be there,

unsent, in a folder I never open,
still holding the one true thing I said all day to no one.
"""

DEST_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = DEST_DIR / "entry.txt"


def main() -> None:
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    DEST.write_text(POEM, encoding="utf-8", newline="\n")
    text = DEST.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"main.py: gate warning: entry.txt is {len(text)} characters "
              f"(must be 1-1000)", file=sys.stderr)
    if not text.strip():
        print("main.py: gate warning: entry.txt is only whitespace",
              file=sys.stderr)


if __name__ == "__main__":
    main()
