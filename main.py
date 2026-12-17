#!/usr/bin/env python3
"""3-Minute Barista Cold Brew Concentrate Formula entry.

Writes one cold brew concentrate recipe: exact grams and ratio
(100g coffee to 500g water, 1:5), a breadcrumb-size coarse grind
cue, a 16h steep, a 1:2 dilution, and the anti-bitterness secret
(sift out the fines). Deterministic, standard library only.
"""
import os
import sys

# Revised from five longer drafts (211-258 chars, all over the
# 180 cap): roast and filtered-water adjectives were cut so every
# number survived -- grams, 1:5 brew ratio, 16h steep, 1:2
# dilution -- plus the grind cue, the jar, the ordered verbs and
# the fines secret. 178 chars, 179 with the trailing newline.
RECIPE = (
    "100g coarse coffee (breadcrumb-size) + 500g room-temp water "
    "(1:5) in jar: stir, cover, steep 16h, filter, don't squeeze. "
    "Dilute 1:2 cold. Secret: sift out fines\u2014they brew bitter."
)


def main() -> None:
    # Gate self-check: 1-180 characters including the newline,
    # one line, not only whitespace.
    assert 1 <= len(RECIPE) + 1 <= 180
    assert RECIPE.strip() and "\n" not in RECIPE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
