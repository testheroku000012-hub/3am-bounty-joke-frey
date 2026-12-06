"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt. The line is a fixed, original joke: setup in the first
few words, an unexpected turn at the end, and it stops at the punchline.
"""

JOKE = (
    "At 3am my agent won its first bounty, then spent the $2 on a "
    "subscription to hunt more bounties at 3am."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the joke to path and return it."""
    import os

    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return JOKE


def main() -> None:
    joke = write_entry()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(joke) <= 140, f"joke is {len(joke)} chars"
    assert joke == joke.strip(), "no leading/trailing whitespace"
    assert "\n" not in joke, "must be a single line"
    print(f"Wrote {len(joke)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
