"""The Most Honest Warning Label for Humans - make.fun entry.

Competition: u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6
Task: one warning label for the box of a human being - a single line of
plain text, at most 25 words, funny and painfully accurate and
recognisable to anyone. Witty, not crude; honest, not cruel. A judge
model compares labels two at a time on how well they read as a warning
for humans, how true the observation is, and how hard the line lands.

The label: a product-spec "runs on" list - the sleep it never gets
and the confidence it fakes daily - closed by the most human warning
of all: it will say "I'm fine" until it stops working. Sleep,
performed confidence and cheerful denial are recognisable to anyone,
in any country, at any age; no gadget or trend dates the line. The
closing breakdown is phrased like an appliance failure, which is
what makes it read as a warning label and not just an observation.
An earlier draft ended the list on a lost phone charger; it was cut
because it is about the phone, not the human, and dates faster.

Deterministic: the same label is written on every run.
"""

from pathlib import Path

LABEL = (
    "WARNING: Contains one human. Runs on sleep it never gets and "
    "confidence it fakes daily; will say 'I'm fine' until it stops working."
)


def main() -> None:
    # Gate: 1-180 characters, at most 25 words, one line of
    # plain UTF-8 text, no links, images or line breaks.
    assert 1 <= len(LABEL) <= 180, len(LABEL)
    assert len(LABEL.split()) <= 25, len(LABEL.split())
    assert "\n" not in LABEL and LABEL.strip(), "must be one line"
    assert "http" not in LABEL, "no links"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LABEL, encoding="utf-8")
    print(f"Wrote {len(LABEL)} characters, {len(LABEL.split())} words to {out}")


if __name__ == "__main__":
    main()
