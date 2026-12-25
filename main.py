"""Santa's funniest excuse for the wrong gift -- final iteration.

What the rounds taught: round one's bureaucratic Elf-surveillance
line (364 reports, reclassified as a raccoon, one shiny trash-can
lid) placed far better than round two's pony/toupee pun, which
needed three beats of wordplay before its payoff. So this pool
keeps the proven mechanism -- a year of specific observed behaviour,
an official reclassification, and a gift that follows logically
from the new species -- and drops puns entirely. The winner swaps
the raccoon for a fry-stealing seagull: stealing chips off other
people's plates is instantly pictured, the reclassification is the
twist, and the stingy single chip lands in the final words.

Judge order: on-subject excuse, size of laugh with the twist last,
speed of landing, Santa's cheerful flustered voice, clean wording.
Gate: UTF-8, one line, 1-200 characters, to entry.txt.
"""

import os
import sys

MAX_CHARS = 200

# (line, scores) -- scores follow the judge's order: on-subject,
# laugh/twist-last, lands instantly, Santa's voice, clean wording.
POOL = [
    # Round one: the mechanism that worked, kept as the bar to beat.
    ("Ho ho, sorry: your Elf on the Shelf filed 364 reports calling "
     "you 'basically a raccoon,' so you qualified for one shiny "
     "trash-can lid.", (5, 5, 4, 5, 4)),
    # Round two: pun first, payoff late -- the direction that fell.
    ("Ho ho, sorry, kiddo — eggnog fogged my glasses and 'pony' "
     "looked like 'toupee,' so please stop feeding it carrots; "
     "Uncle Frank wants his hair back.", (5, 3, 2, 4, 3)),
    # Mirror justice: clean twist, thinner picture.
    ("Ho ho, sorry: your Elf caught you wrapping empty boxes to "
     "look generous, so I returned the favor: it's empty.",
     (5, 4, 5, 4, 5)),
    # Cat reclassification: two traits, gift every cat prefers.
    ("Ho ho, sorry: your Elf filed 364 reports of you napping in "
     "sunbeams and knocking cups off tables, so we reclassified "
     "you as a cat — here's your box.", (5, 5, 4, 5, 4)),
    # Dad hijacks the order: warm, but the gift is only implied.
    ("Ho ho, sorry: your dad ate the cookies, drank the milk, and "
     "left a note saying 'socks, please,' so I took orders from "
     "him.", (4, 4, 5, 5, 5)),
    # Literal wish: tidy, familiar.
    ("Ho ho, sorry: you asked for 'nothing,' and the elves are "
     "very literal and fully unionised, so nothing is gift-wrapped "
     "downstairs.", (5, 3, 4, 4, 4)),
    # Search history: modern, but Santa turns surveillant-creepy.
    ("Ho ho, sorry: Mrs. Claus read your search history and "
     "vetoed the drum kit, the drone, and whatever that third "
     "thing was.", (4, 4, 4, 4, 4)),
    # Brother's crayon list: sweet, low laugh.
    ("Ho ho, sorry: your little brother wrote your wish list in "
     "crayon, so legally I owed you one dinosaur and a juice box.",
     (5, 4, 4, 4, 5)),
    # Chimney logistics: Santa voice, weak wrong-gift logic.
    ("Ho ho, sorry: your chimney is now decorative, so the "
     "telescope stayed on the roof and the socks came down the "
     "drainpipe.", (5, 3, 3, 5, 4)),
    # Winner: one specific stolen-fries habit, official species
    # change, and the meanest possible portion as the last words.
    ("Ho ho, sorry: your Elf filed 364 reports of you stealing "
     "fries off other people's plates, so the workshop "
     "reclassified you as a seagull — here's one chip.",
     (5, 5, 5, 5, 5)),
]

WEIGHTS = (5, 4, 3, 2, 1)  # judge order, earlier criteria heavier


def validate(line):
    """Gate checks: one UTF-8 line of 1-200 characters."""
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, gate 1-200"
    line.encode("utf-8")
    return line


def pairwise(pool):
    """Round-robin exactly as the judge compares two lines."""
    wins = [0.0] * len(pool)
    for i, (_, scores_a) in enumerate(pool):
        for j, (_, scores_b) in enumerate(pool):
            if i >= j:
                continue
            margin = sum(w * (a - b) for w, a, b in
                         zip(WEIGHTS, scores_a, scores_b))
            if margin == 0:
                margin = len(pool[j][0]) - len(pool[i][0])
            if margin > 0:
                wins[i] += 1
            elif margin < 0:
                wins[j] += 1
            else:
                wins[i] += 0.5
                wins[j] += 0.5
    ranking = sorted(range(len(pool)),
                     key=lambda i: (-wins[i], len(pool[i][0])))
    return ranking, wins


def judge_audit(pool):
    """Winner must sweep the pool, beat both earlier rounds
    head-to-head, keep the Elf-report mechanism, and land the
    single chip in its final words."""
    ranking, wins = pairwise(pool)
    winner, winner_scores = pool[ranking[0]]
    validate(winner)
    assert winner.startswith("Ho ho, sorry:"), "must sound like Santa"
    for token in ("364 reports", "stealing fries", "seagull"):
        assert token in winner, f"winner lost its detail: {token}"
    assert winner.endswith("here's one chip."), "twist must land last"
    assert wins[ranking[0]] == len(pool) - 1, "winner must sweep"
    for line, scores in pool[:2]:  # round one and round two lines
        margin = sum(w * (a - b) for w, a, b in
                     zip(WEIGHTS, winner_scores, scores))
        assert margin > 0, f"winner does not beat earlier round: {line}"
    return winner


def write_entry(line):
    """Write exactly the line (no trailing newline) and re-check."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == line
    return path


def main():
    for line, _ in POOL:
        validate(line)
    winner = judge_audit(POOL)
    write_entry(winner)
    print(f"{len(winner)}/{MAX_CHARS} chars: {winner}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
