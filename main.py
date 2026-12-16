"""One-Liner Laughs: a beginner's joke bounty (gate: 200 chars).

Judge order: a real funny one-liner first, then how hard and
fast the laugh lands; light, nothing mean or dark.

Candidates:
1. Suitcase / emotional baggage - a classic, so half the field
   will send some version of it.
2. "I have a step ladder. I never knew my real ladder." - also
   a known joke; originality loses pairwise.
3. Houseplant agreement: the plant pretends the windowsill is
   a rainforest, I pretend I'm not the weather. Everyday,
   visual, two pretences mirroring each other, and the last
   three words reframe who holds the power in the house.
Pick 3. It needs no setup and the twist is in the final word.
"""

import os

# Revision: "houseplant" over "plant" (the domestic setting is
# the joke's stage) and the colon keeps both pretences in one
# breath. 123 of 200 characters.
LINE = (
    "My houseplant and I have an agreement: it pretends the "
    "windowsill is a rainforest, and I pretend I'm not the weather."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
