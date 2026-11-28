"""The Worst Line an AI Could Say, variant 4.

Writes one pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt. Deterministic, standard library only, no network.

The joke: the machine buys a gift and ruins it with brutal, literal
honesty. Plastic flowers are practical, durable and deeply unromantic,
and the punchline lands on the last two words, when the AI calmly notes
the flowers will statistically outlast the relationship itself. Flat,
over-helpful, faintly ominous, and one single line.
"""

LINE = (
    "I bought you flowers. They are plastic, so they will "
    "outlast us both, statistically speaking."
)


def check(line):
    """Refuse anything that would fail the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 140:
        raise ValueError("entry must be 140 characters or fewer")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main():
    check(LINE)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), out))


if __name__ == "__main__":
    main()
