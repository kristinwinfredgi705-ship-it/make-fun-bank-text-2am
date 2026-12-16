"""2 A.M. Bank Text: One Liner entry.

Writes one deterministic text message, in the bank account's own voice,
to /output/entry.txt. No network, no randomness, standard library only.
"""

from pathlib import Path

# Revision: keep the bank-alert format and the anxiety blanket, but make
# every detail earn its place — exact price, merchant, 2:07 a.m. timestamp,
# 20-lb weight, $4.12 left. The turn is a transfer, not just a shared
# sleepless night: the owner bought the calm, so the account inherited
# the anxiety, and the blanket now has to cover them both.
MESSAGE = (
    "ALERT: $189.00 to SleepHaven at 2:07 a.m. — 20-lb weighted blanket "
    "'for anxiety.' Balance: $4.12. You bought the calm. I got the "
    "anxiety. Hope it's big enough for both of us."
)


def main() -> None:
    text = MESSAGE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 179, f"entry must be 1-179 characters, got {len(text)}"

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
    except OSError:
        # Local runs outside the grading sandbox may not allow /output;
        # fall back to a local output directory so the run still produces
        # the exact same entry file.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
