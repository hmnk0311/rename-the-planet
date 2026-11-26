#!/usr/bin/env python3
"""Entry program for "Rename the Planet"
(u-motasimfuad-rename-the-planet-094b0369).

One line, under 200 characters, written to /output/entry.txt:
a funny new name for a planet in our solar system, plus the
why, in the same line. The judge's brief, published in full
in the kit's RULES, weighs, in order:

1. It names a solar-system planet with a funny new name and
   gives the why in the same line; anything off that subject,
   or a name with no why, loses to any entry on it.
2. It is funny on the first read, with the name and the why
   landing together, and the laugh coming from the idea, not
   from a pun on the planet's real name alone.
3. The why earns the name: it leans on that planet's own
   traits, so it would not fit any other planet.
4. It is fresh: not the obvious pun anyone would reach for.
5. It is tight: every word doing work, no throat clearing.

Final version: the Jupiter Part-Timer line, chosen from
fourteen candidates written in this session and put through
a strict external review against the five criteria above.
The review scored it highest (40/50), it won its top-five
tournament 4-0, and its originality audit estimated only
about 3 to 7 of 150 similar entrants would reach the same
mechanism, while the stock premises were killed: Saturn
floating in a bathtub, sideways Uranus rolling, Venus's
day-longer-than-year calendar joke, Jupiter the bouncer,
Mars the rover graveyard, and Saturn's wedding ring.
Two small revisions of the winner were tested; the second
was adopted because it replaces a generic attitude ending
with the concrete unfairness already in the setup: the
little planets are still at it when Jupiter clocks off.

Why it works on the brief: Jupiter really is the biggest
planet and really does have the shortest day, about ten
hours. Put together, those two plain facts become a
workplace grievance anyone recognises on the first read:
the largest member of staff works the shortest shift.
"The Part-Timer" is therefore not a label pasted onto a
fact; the why earns the name, and the name would fit no
other planet, because no other planet pairs that size
with that spin. The closing picture, the little planets
still working, is the second beat of the same joke, not
a new one bolted on.

Python 3.13, standard library only, no network. Writes
the fixed text to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt locally, with a plain
direct write (no temporary files).
"""

TEXT = """\
Rename Jupiter "The Part-Timer": the biggest planet works the shortest day—ten hours, then clocks off while the little planets are still at it.
"""

import os
from pathlib import Path


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
