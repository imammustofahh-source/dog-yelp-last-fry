"""Your Dog's One-Line Yelp Review of Living With You.

A Yelp review from floor level: star rating first, one exact household
complaint (the 6:40 a.m. stare that earns an ear scratch, not breakfast),
then the reason the dog keeps coming back — the chef shares the last fry.
Specific time, specific object, turn in the last words.
"""
import os
from pathlib import Path

ENTRY = (
    "★★★★☆ Great nose-level seating, terrible policy: my 6:40 a.m. "
    "staring earns one ear scratch, not breakfast. Still, the chef "
    "cries into my fur and shares the last fry, so I renew nightly."
)

assert len(ENTRY) <= 199, len(ENTRY)
assert "\n" not in ENTRY  # one line only
# Revision pass after running it: rating, complaint and return reason
# must all survive; the last fry is the turn, so it stays verbatim.
assert ENTRY.startswith("★★★★☆")
assert "6:40" in ENTRY and "last fry" in ENTRY

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
