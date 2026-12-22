# SPDX-License-Identifier: MIT
import os

# Golden Seventy Decigram: 70g, 14.0g fragrance + 56g alcohol.
# Vanilla heaviest 2.4g, bergamot smallest 0.1g. Checkpoints 5.6/11.9/14.0.
RECIPE = (
    "Golden Seventy Decigram, a J'adore-inspired perfume for one "
    "70g bottle, cosmetic-grade oils only, never food extracts. "
    "Weigh on a 0.1g scale into 56g perfumer's alcohol, base "
    "first: vanilla 2.4g, musk 1.5g, cedar 1.0g, blackberry 0.7g; "
    "scale checkpoint 5.6g, reweigh if it misses. Heart next: "
    "jasmine 1.7g, rose 1.4g, lily-of-the-valley 0.9g, tuberose "
    "0.6g, freesia 0.5g, plum 0.5g, orchid 0.4g, violet 0.3g; "
    "checkpoint 11.9g. Top last: pear 0.7g, magnolia 0.4g, melon "
    "0.3g, peach 0.3g, mandarin 0.3g, bergamot 0.1g, smallest "
    "because it shouts; checkpoint 14.0g fragrance. If any "
    "supplier IFRA limit is lower, cut that note to the limit and "
    "top up with alcohol. Cap, shake daily the first week, cure "
    "cool and dark 28 days; paper-test day 7 and 21, pear first, "
    "jasmine-rose heart, vanilla-musk trail. Patch test one spray "
    "on your inner forearm, wait 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
