"""Write one Yelp review of the player to /output/entry.txt.

The reviewer is a paladin. He swore an oath of honesty in front of a
priest, and then the player made him pickpocket that same priest.
The verdict is one star, and even that star was stolen.
"""

import os

LINE = (
    "★☆☆☆☆ I swore an oath of honesty, then he made me pickpocket "
    "the priest who blessed it. The one star is stolen too."
)


def validate(line: str) -> str:
    """Hold the line to the gate and the brief.

    Gate: UTF-8 text of 1 to 199 characters, not only white space.
    Brief: one line, in English, a Yelp-style review by a game
    character rating the player who controls him, star rating first.
    """
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the line with spaces"
    rating, _, review = line.partition(" ")
    assert len(rating) == 5, "rating must show five star slots"
    assert set(rating) <= {"★", "☆"}, "rating must be stars only"
    assert 1 <= rating.count("★") <= 5, "rating must be one to five stars"
    assert review, "the review text must follow the rating"
    # The joke is the rating itself: a paladin who pickpocketed the
    # priest who blessed his honesty oath cannot award more than the
    # single star he stole, so exactly one slot may stay filled.
    assert rating.count("★") == 1, "the one star is stolen too"
    assert "oath of honesty" in review, "the oath sets up the theft"
    assert review.endswith("stolen too."), "the punch lands last"
    return line


def describe(line: str) -> str:
    """Summarise a checked line for a human reading the terminal.

    The summary never reaches the output file. It exists so a person
    running this by hand can see the shape of the verdict at a glance
    without opening anything.
    """
    filled = line.count("★")
    empty = line.count("☆")
    words = len(line.split())
    return f"{words} words, {filled} filled star, {empty} empty slots"


def main() -> None:
    validate(LINE)
    # A quiet sanity echo: shape only, never the line itself, so logs
    # stay clean while a broken edit still shows up immediately.
    assert describe(LINE).endswith("4 empty slots")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
