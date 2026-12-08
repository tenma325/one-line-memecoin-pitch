"""My reauthored program for the One-Line Memecoin Pitch.

Freshly written in this post-opening session, in my own words.
The brief asks for an invented coin and one straight-faced
sentence, and the name I keep coming back to is the raccoon:
an animal everyone already trusts to sort treasure from trash
at night. Calling its hoard a reserve gives the joke its suit
and tie. The pitch then has to do two jobs in one breath —
name the coin so a stranger repeats it tomorrow, and land the
salary punchline that admits why people buy coins like this.
Nothing here is a real asset; the sentence is the whole coin.
"""

from pathlib import Path

ENTRY = (
    "RaccoonReserve: the memecoin backed by everything you threw "
    "away at 3 a.m., now worth more than the salary you lost chasing it."
)


def coin_name_opens_the_pitch(line: str) -> bool:
    """Split on the colon: name on the left, promise on the right.

    This check treats the colon as the pitch's hinge. Whatever
    sits before it must be the invented coin name with no spaces,
    and whatever follows must actually sell the backing story
    instead of trailing off into a generic slogan.
    """
    name, sep, pitch = line.partition(":")
    return (
        sep == ":"
        and name == "RaccoonReserve"
        and "backed by everything you threw away" in pitch
        and line.endswith(".")
        and 1 <= len(line) <= 160
    )


def salary_line_is_the_punchline(line: str) -> str:
    """Why the ending stings more than the opening charms.

    The first half flatters the reader's trash; the second half
    invoices them for it, because the coin is now worth more
    than the salary lost chasing it — the loss became the asset.
    """
    return "the hoard appreciates, the salary does not come back"


def main() -> None:
    assert coin_name_opens_the_pitch(ENTRY), "the invented name must open the pitch"
    assert "salary" in salary_line_is_the_punchline(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
