"""One-line entry: the funniest excuse for hitting snooze.

Tournament note: 18 candidates were drafted and pairwise-eliminated.
Crowd mechanisms (dream bomb defusal, lottery ticket, parole officer,
custody of the snooze button, ghosting Grandma's pie) were set aside.
The winner is alarm-specific: the named alarm Ruth has screamed every
morning for 900 mornings, which maps precisely onto a marriage, so the
snooze is reframed as a honeymoon in bed -- the final picture reversal.
Deleting the name weakens it: Ruth is the spouse, not a prop.
"""

import os

ENTRY = (
    "Five more minutes, Ruth \u2014 you've screamed at me 900 mornings "
    "straight, so legally we're married and this bed is our honeymoon."
)


def check(entry: str) -> str:
    """Gate self-check: one sentence, 1-200 chars, at most 25 words."""
    assert "\n" not in entry
    assert entry == entry.strip() and "  " not in entry
    assert entry.endswith(".") and entry.count(".") == 1
    assert 1 <= len(entry) <= 200, len(entry)
    assert len(entry.split()) <= 25, len(entry.split())
    return entry


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(ENTRY))


if __name__ == "__main__":
    main()
