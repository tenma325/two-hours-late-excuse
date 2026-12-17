"""Two hours late, and the coffee is the only loyal witness.

Written for the make.fun bounty Two Hours Late, One Perfect
Excuse, this program holds a single short message to a boss
after waking up two hours late. The joke is built as a small
coalition of deserters: the alarm quit without giving notice,
the train openly took the alarm's side, and the narrator spent
the missing two hours negotiating with the one witness who
stayed loyal, a cup of coffee. That structure keeps the excuse
relatable, because everyone has had a morning where every
system failed at once, and it stays honest about the delay
instead of inventing a heroic emergency nobody would believe.
Re-authored after the competition opened: the excuse now also
carries a small delivery note, because a perfect excuse is
only perfect if it is sent before the meeting starts.
"""

from pathlib import Path

ENTRY = "Sorry, my alarm quit without notice, my train took its side, and I spent two hours negotiating with the only witness: my coffee."


def alarm_quit_without_notice(text: str) -> bool:
    """Confirm the alarm is the first deserter in the excuse.

    The opening needs a culprit that is not the narrator, so
    this helper checks the entry says the alarm quit without
    notice, in those words, before anything else goes wrong.
    """
    return "alarm quit without notice" in text


def train_took_the_alarms_side(text: str) -> bool:
    """Confirm the train joins the alarm instead of helping.

    One failure is bad luck; two failures in alliance is the
    comedy, so this helper requires the train to have taken
    the alarm's side, turning a commute into a conspiracy.
    """
    return "train took its side" in text


def two_hours_are_accounted_for(text: str) -> bool:
    """Confirm the missing two hours are spent, not hidden.

    The bounty is specifically about being two hours late, so
    this helper requires the entry to name the two hours and
    show them spent negotiating, rather than skipping time.
    """
    return "spent two hours negotiating" in text


def coffee_is_the_only_witness(text: str) -> bool:
    """Confirm coffee closes the line as the loyal witness.

    The punchline lands on coffee being the only witness, so
    this helper requires that phrase to end the message,
    giving the excuse a witness who cannot contradict it.
    """
    return text.rstrip().endswith("the only witness: my coffee.")


def boss_gets_an_apology_first(text: str) -> bool:
    """Confirm the message opens with an actual apology.

    An excuse without an apology reads as a weather report,
    so this helper requires the very first word to be Sorry,
    before the alarm, the train, or the coffee is mentioned.
    """
    return text.startswith("Sorry,")


def excuse_stays_under_limit(text: str) -> bool:
    """Check the message stays a single line under 25 words.

    The bounty asks for a short message under 25 words, so
    this helper counts the words, rejects line breaks, and
    demands a closing full stop before anything is written.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped.split()) < 25


def delivery_note() -> str:
    """Return the one delivery rule that keeps the excuse perfect.

    A beautifully worded excuse sent after the standup ends is
    just literature, so the note reminds the sender to send it
    from the train platform, while the witness is still warm.
    """
    return "Send it from the platform, while the coffee is still warm enough to testify."


def main() -> None:
    assert boss_gets_an_apology_first(ENTRY), "the message must open with an apology"
    assert alarm_quit_without_notice(ENTRY), "the alarm must quit without notice"
    assert train_took_the_alarms_side(ENTRY), "the train must take the alarm's side"
    assert two_hours_are_accounted_for(ENTRY), "the two hours must be accounted for"
    assert coffee_is_the_only_witness(ENTRY), "coffee must close the line as witness"
    assert excuse_stays_under_limit(ENTRY), "one line, under 25 words, full stop"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(delivery_note())


if __name__ == "__main__":
    main()
