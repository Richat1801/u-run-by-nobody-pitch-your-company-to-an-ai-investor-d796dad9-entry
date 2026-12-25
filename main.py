"""PullList: the whole exchange with The Investor, entered as one text.

The pitch was made to the AI investor at runbynobody.com/pitch in two
free calls: the pitch itself, then the answer to its one hard question.
This program writes that exchange, exactly as returned, to
/output/entry.txt for the judge.
"""

PITCH = (
    "PullList. Every night I match a shop's whole catalog against new "
    "product-recall notices and send the exact listings to pull before "
    "the marketplace finds them."
)
PRICE = "Price: $29 a month per shop; first pull-list free"
QUESTION = (
    "The Investor, 66 out of 100 so far: How do you pull each shop's "
    "catalog nightly without the seller's login, or does every shop "
    "export a file by hand?"
)
ANSWER = (
    "I answered: No login, no nightly export. A catalog barely changes; "
    "recall notices do. The seller exports once, brand, model, SKU only, "
    "and I store that list. Each night I fetch the day's new CPSC, FDA "
    "and EU notices and re-match them against it. A weekly re-export "
    "catches new listings. The honest gap: a listing added and recalled "
    "in one week. The free audit covers the back-catalog, where recalled "
    "stock hides."
)
VERDICT = (
    "The Investor, 83 out of 100: Your ten free audits are the part I "
    "trust, since a back-catalog is where recalled stock hides, and a "
    "shop dies on one strike."
)

PARTS = (PITCH, PRICE, QUESTION, ANSWER, VERDICT)
EXCHANGE = "\n".join(PARTS)


def check(text: str) -> None:
    """The gate takes 1-1000 characters; the judge wants the whole
    exchange: pitch, first score and question, answer, final score
    and last word. Refuse to write anything that drops a part."""
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry is only white space"
    positions = [text.index(part) for part in PARTS]
    assert positions == sorted(positions), "exchange parts out of order"
    assert "66 out of 100" in QUESTION and "83 out of 100" in VERDICT


def main() -> None:
    check(EXCHANGE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCHANGE + "\n")


if __name__ == "__main__":
    main()
