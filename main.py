"""An apology built from two betrayals and one loyal beverage.

The message in this program is addressed to a boss, sent by
someone who surfaced two hours after the day had already
started. Rather than inventing a dramatic emergency, the
sender blames a chain of small desertions that anyone can
picture: an alarm clock that resigned silently in the night,
a train that chose to side with the alarm instead of the
passenger, and a long negotiation conducted with the single
witness who showed up, a cup of coffee. The humour comes
from treating office infrastructure as unreliable colleagues,
and the excuse stays credible because the timeline is fully
accounted for instead of being waved away with an apology.
"""

from pathlib import Path

ENTRY = "Sorry, my alarm quit without notice, my train took its side, and I spent two hours negotiating with the only witness: my coffee."


def opens_with_sorry(text: str) -> bool:
    """Check the very first word is an apology, not a detail.

    Leading with Sorry changes how the rest is read: the
    boss meets contrition before excuses, so this helper
    insists the apology sits ahead of every culprit named.
    """
    return text.startswith("Sorry,")


def alarm_resigned_silently(text: str) -> bool:
    """Check the alarm is blamed for quitting without notice.

    Clocks are supposed to be the one reliable employee in
    the house, so the entry frames its failure in human
    resources language: a resignation with no notice given.
    """
    return "alarm quit without notice" in text


def train_sided_with_alarm(text: str) -> bool:
    """Check the train is accused of joining the alarm's side.

    A single failure invites sympathy; a transport system
    taking the alarm's side turns bad luck into a small
    conspiracy, which is where the line gets its laugh.
    """
    return "train took its side" in text


def hours_spent_negotiating(text: str) -> bool:
    """Check the missing hours are shown being used, not hidden.

    Two unexplained hours look like oversleeping, while two
    hours spent negotiating read as an ordeal survived, so
    the helper requires that exact spending to be stated.
    """
    return "spent two hours negotiating" in text


def coffee_closes_as_witness(text: str) -> bool:
    """Check the message ends by naming coffee as the witness.

    Ending on the witness gives the excuse a courtroom
    shape, and coffee is the perfect witness for a morning
    disaster: present throughout, and unable to talk back.
    """
    return text.rstrip().endswith("the only witness: my coffee.")


def fits_the_brief(text: str) -> bool:
    """Check one unbroken line, a full stop, under 25 words.

    The bounty wants a message short enough to send from a
    platform, so this helper counts words, bans line breaks
    and requires the sentence to close properly.
    """
    cleaned = text.strip()
    return "\n" not in cleaned and cleaned.endswith(".") and len(cleaned.split()) < 25


def platform_advice() -> str:
    """Return advice about where this message should be sent from.

    Excuses have a shelf life measured in minutes: sent from
    the platform it is a dispatch from the scene, while sent
    from a desk chair at noon it becomes creative writing.
    """
    return "Send it from the platform, not from the desk you finally reach at noon."


def main() -> None:
    assert opens_with_sorry(ENTRY), "open with the apology"
    assert alarm_resigned_silently(ENTRY), "the alarm must quit without notice"
    assert train_sided_with_alarm(ENTRY), "the train must side with the alarm"
    assert hours_spent_negotiating(ENTRY), "the two hours must be accounted for"
    assert coffee_closes_as_witness(ENTRY), "coffee must close as the witness"
    assert fits_the_brief(ENTRY), "one line, under 25 words, full stop"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(platform_advice())


if __name__ == "__main__":
    main()
