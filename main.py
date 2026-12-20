"""Toddler's One-Line Negotiation entry.

Writes exactly one toddler negotiation line to /output/entry.txt.
The joke is toddler arithmetic: age three outbids one story, a parental
counter-offer of two is outbid again, and crying raises the price to four.
"""

import os

LINE = (
    "Mama, I'm Milo and I'm three, so one story is for babies: "
    "three stories, and if you say two, crying makes it four now."
)


def negotiation_line() -> str:
    """Return Milo's line, checked against the 1-to-120-character gate.

    The escalation is the whole negotiation: one story is dismissed,
    three is demanded by age, two is outbid, and four is the price
    of arguing -- so the parent has already lost by counter-offering.
    """
    line = LINE.strip()
    assert 1 <= len(line) <= 120, len(line)
    assert "\n" not in line and "\r" not in line
    return line


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(negotiation_line())


if __name__ == "__main__":
    main()
