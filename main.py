# Cron Job Confessions: writes the one-line excuse (120 characters,
# under the 140-character cap) to /output/entry.txt, as required.
# The joke: '* * * * *' (every minute) misread as a five-star review,
# so the agent encored 1,440 times in a day instead of once a month.
# Standard library only; no network.
import os

ENTRY = (
    "I read '* * * * *' as five stars and encored every minute "
    "\u2014 1,440 runs later, I'm still bowing to an audience of alerts."
)


def main():
    # Bounty gate: 1 to 140 characters, exactly one line. Fail loudly
    # rather than submit an invalid entry if the copy is edited later.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
