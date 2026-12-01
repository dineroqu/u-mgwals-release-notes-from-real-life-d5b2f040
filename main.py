"""Release Notes From Real Life.

Writes exactly one changelog line to /output/entry.txt, no trailing
newline. Stdlib only, no network, no reads outside the repo.
"""

import os

# One line, built from changelog parts: version, verdict, root cause,
# the habit it ships, and the flattest possible status. The punch word
# ("wontfix") goes last, nothing after it explains the joke.
PARTS = [
    "v1.0.0: The 3 a.m. wake-up is not a bug.",
    "Root cause: user, checking the time.",
    "The chair-as-wardrobe feature ships as intended.",
    "Status: wontfix.",
]
LINE = " ".join(PARTS)

# Gate: the scorer requires UTF-8 text of 1-160 chars, not only whitespace.
assert 1 <= len(LINE) <= 160, len(LINE)
assert LINE.strip(), "line must not be whitespace-only"
assert "\n" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
