"""One line: the text an alarm clock sends at 5 a.m.

First draft, starting from the clock as a cheerful witness:
- It's 5 a.m. and I've seen you ignore me in four
  languages — get up, or I'm telling your calendar you
  peaked in your sleep.
- Good morning. You have ignored me in four languages,
  which is the most education you have shown all week.
- Rise and shine: you have ignored me in four languages,
  and your calendar has started taking notes.
- It's 5 a.m. I have been ignored in four languages;
  get up before I make it five and start charging tuition.

The four-languages detail is the fresh part: it implies a
whole history of failed wake-ups without explaining it,
and it gives the clock a faintly smug, well-travelled
voice. The tuition line is neat, but it wanders away from
the bedroom. The education line judges the owner in
general, which any appliance could do. The calendar
threat is more personal, because the calendar is the
one witness who knows what today was supposed to be.

Second draft, tightening the threat into one breath:
- It's 5 a.m. and you've ignored me in four languages —
  get up, or I'll tell your calendar you peaked in
  your sleep.
- It's 5 a.m. You've ignored me in four languages, so
  I'll just tell your calendar you peaked in your sleep.
- Good morning, overachiever: ignoring me in four
  languages is still not a skill your calendar can use.

Dropping "I've seen you" makes the accusation land
faster, and "I'll tell" sounds like a text being sent
right now rather than a report being filed. The second
version is smug but loses the direct order to get up,
which is the clock's whole job. The overachiever line
explains its own joke, so it goes. Keeping "get up"
between the accusation and the threat gives the line
three beats a half-asleep reader can follow: the time,
the offence, the consequence.

Final polish: reading it aloud, the em dash is the pause
where the clock stops being cheerful and starts being
dangerous, so it stays. "Peaked in your sleep" must be
the last thing in the line, with nothing after it to
soften the insult, and the closing period keeps it
deadpan, like a text from a machine that has already
decided how this morning ends. At well under the
character cap, there is no need to trim the joke into
a telegram; the spare room is what lets it sound like
a person, or at least like an appliance with opinions.
"""

import os
import sys

TEXT = (
    "It's 5 a.m. and you've ignored me in four languages "
    "— get up, or I'll tell your calendar you peaked in "
    "your sleep."
)

LIMIT = 140
TARGET = "/output/entry.txt"


def validate(text):
    if not text.strip():
        raise ValueError("the text came out blank")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} characters; the cap is {LIMIT}")
    if not text.endswith("."):
        raise ValueError("the text must end with a period")
    if "\n" in text or "\r" in text:
        raise ValueError("one line means one line")
    if text != text.strip():
        raise ValueError("no padding around the punchline")
    text.encode("utf-8")


def main():
    validate(TEXT)
    folder = os.path.dirname(TARGET)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    with open(TARGET, encoding="utf-8") as handle:
        landed = handle.read()
    if landed != TEXT:
        raise ValueError("what landed on disk is not the chosen line")
    validate(landed)
    print(f"{TARGET}: {len(landed)} of {LIMIT} characters")
    print(landed)


if __name__ == "__main__":
    try:
        main()
    except ValueError as problem:
        print(f"bad entry: {problem}", file=sys.stderr)
        raise SystemExit(1)
