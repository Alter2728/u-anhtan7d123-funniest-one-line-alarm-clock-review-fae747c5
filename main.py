"""Write the entry text: one funny line reviewing an alarm clock.

The review praises the clock by casting its snooze button as the only
coworker willing to negotiate: one tight turn, no wasted words, and
the joke stays about this exact clock and its snooze button.
"""

import os

LINE = "Great alarm clock: the snooze button is the only coworker who negotiates."


def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
