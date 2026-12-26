"""Battery at 12 Percent -- entry 2, rebuild: the battery clocks out.

Why the labor framing, and why this exact wording:

The judge brief ranks an entry first on being on-subject (the battery's
own excuse for dying at 12%), then wit, punchiness, the battery's
voice, and freshness. The obvious cluster for this prompt makes the
battery a victim: the charger was in another room, the brightness was
maxed, dozens of tabs were open, a flat "I warned you", or some stock
low-power-mode shrug. Victimhood is pleading, and pleading is the
weakest voice on the brief's list. This entry reverses the power
dynamic instead. The battery is not failing the user; the battery is
an employee who has already escalated, been ignored, and is now
walking out on schedule. Smug beats sorry.

Six drafts were built inside that one labor/union family, varying the
mechanism so the angle stayed exclusive while the joke machinery
changed: a resignation letter whose two weeks' notice was spent
sitting at thirteen percent; unpaid overtime, where eighty-eight
percent of the shift somehow never got approved; a union rep insisting
twelve percent is a walkout, not a shutdown, and telling management to
negotiate with the charger; a shift swap with a charger who was late,
leaving nobody to cover the screen; an HR complaint filed at twenty
percent that converts the death into an exit interview; and a notice
period in which the battery is technically still present but no longer
doing the job. Each was scored by hand against the brief's order.

The HR draft won on compression. It fits a whole workplace arc into
three clipped beats. Beat one plants a paper trail at twenty percent,
which retroactively explains the early, sudden end: this was reported
through proper channels. Beat two is two flat words recording that
nobody replied, and the flatness is the smugness -- the battery is not
angry, it is documented. Beat three reframes the shutdown itself, and
the final two words do the punching. An exit interview is the one
meeting management cannot skip, and this battery delivers it by going
dark mid-sentence. The paired numbers, twenty and twelve, weld the
line to the prompt so it cannot float off as a generic quitting joke,
while the denial "isn't a shutdown" gives the battery the last word
about what its own death means.

The runners-up each lost for a named reason. The resignation letter's
notice arithmetic needed one beat too many to land. The overtime draft
kept explaining itself after its own joke. The union walkout was the
closest rival, but sending management to negotiate with the charger
smuggled the charger cliche back through the side door. The shift
swap depended on a second character showing up late, which diluted
the battery's own agency. The notice-period draft was dry enough to
read as a caption rather than a voice.

Length is deliberate: three short sentences, 95 characters against
the 140-character gate, no trailing justification. The em dash before
the final clause is the pause where management finally looks up from
the inbox -- too late, and the battery knows it. An employee who has
already filed with HR does not attach a footnote to the resignation,
and this battery does not either. The excuse ends exactly where the
screen does.
"""

import os

LINE = "I filed with HR at 20%. Nobody replied. At 12%, this isn't a shutdown — it's my exit interview."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
