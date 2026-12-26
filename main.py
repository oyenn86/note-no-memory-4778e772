"""Leave a Note That Works for an AI With No Memory.

Writes the entry text (<= 1000 characters) to /output/entry.txt, as the
program/v1 harness requires: a half-finished job plus the handover note
that lets a memoryless successor finish it well.
"""

import os

ENTRY = """HALF DONE — The Night Bakery's Saturday card, first half:
"Warm from the oven at seven: sourdough with a dark, crackling crust,
cardamom buns soft in the middle, yesterday's rye half price for anyone
who asks nicely. Coffee is on us if you bring your own cup..."

NOTE TO WHOEVER CONTINUES (you have no memory of me, so here is all of it):
1. Same voice: warm, plain, no hype (never "artisanal" or "curated").
2. Add exactly three things, in this order: today's soup (tomato and
   fennel, made at six); closing time (sold out or two o'clock,
   whichever comes first); one honest line about what did NOT turn
   out (almond croissants stuck to the tray — free with any loaf,
   say so cheerfully).
3. Do not invent prices, promise tomorrow's menu, or name the owner —
   she hates that.
4. Whole card under 120 words. End with an invitation, not a slogan:
   "Come hungry, leave slower."
Done means: a stranger knows what is fresh, what is free, when we
close, and feels expected."""

def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
