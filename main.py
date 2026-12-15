"""A 5 a.m. alarm clock texts like a smug subscription service.

The owner unknowingly renewed the plan at midnight, and the only
cancellation desk is the alarm itself, which only takes calls standing up:
to cancel the auto-renewed subscription, the owner must get out of bed
and argue with customer service, which is the alarm clock itself.
"""

from pathlib import Path


def build_text() -> str:
    greeting = "congrats, your 5 a.m. alarm subscription"
    renewal = "auto-renewed at midnight;"
    cancellation = "to cancel, stand up and argue with"
    desk = "customer service (me)."
    return " ".join([greeting, renewal, cancellation, desk])


def main() -> None:
    text = build_text()
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text
    assert text.endswith(".")
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
