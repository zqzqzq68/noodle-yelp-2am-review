"""One line, spoken by the noodles, reviewing the human."""

# The turn matters: the packet is not complaining about being eaten,
# it is objecting to being mistaken for a life plan.
LINE = (
    "★★☆☆☆ Third time this week he's boiled me at 2 a.m. in yesterday's "
    "mug, whispering 'after this, bed' to an essay due at nine — sir, "
    "I am not a plan, I am evidence."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
