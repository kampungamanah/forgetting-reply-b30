#!/usr/bin/env python3
"""Pick the funniest one-line excuse for forgetting to reply to a text.

Eight original drafts are scored in-program on the winner benchmark for
short one-liners: concrete specifics (exact times, apps, objects, days),
a contrast turn in the final clause, economy (aim at most 75 chars),
and voice. The best-scoring line is written to /output/entry.txt.
"""

import os

# Each draft: (line, concrete specifics it contains, voice rating 1-5).
# Specifics are listed so the count is auditable, not guessed.
DRAFTS = [
    (
        "Sorry, 11pm TikTok ate my reply; I resurfaced Tuesday fluent in bee law.",
        ["11pm", "TikTok", "Tuesday", "bee law"],
        5,
    ),
    (
        "Your text hit with my 6am alarm, so I snoozed you both until Friday.",
        ["6am alarm", "snoozed", "Friday"],
        4,
    ),
    (
        "I read it at 8:15, nodded at the screen, and my brain filed that as replied.",
        ["8:15", "screen", "brain filed"],
        4,
    ),
    (
        "I opened it at 9:12, rehearsed 'lol same' in the shower, and called us even.",
        ["9:12", "lol same", "shower"],
        4,
    ),
    (
        "I charged my phone from 9%, made tea, and returned to this chat three days older.",
        ["9%", "tea", "three days"],
        3,
    ),
    (
        "I replied 'omw' in my head at 7:04 and have been waiting for myself ever since.",
        ["omw", "7:04", "in my head"],
        4,
    ),
    (
        "My phone died at 2%, I revived it, then needed three days to recover from that.",
        ["2%", "revived it", "three days"],
        3,
    ),
    (
        "I saw it during lunch, saved it for later, and later filed a missing-person report.",
        ["lunch", "saved it for later", "missing-person report"],
        3,
    ),
]

CONTRAST_MARKERS = (" and I ", " and my ", " so I ", " then ", " instead", "; I ")


def has_contrast_turn(line):
    """A turn in the final clause: a marker at or after the last comma.

    The first version required the marker past the line's midpoint, which
    missed turns that begin the final clause of a short line; anchoring on
    the final clause itself matches how the punchline actually lands.
    """
    final_clause_start = max(line.rfind(","), line.rfind(";"))
    if final_clause_start < 0:
        return False
    return any(
        line.find(marker) >= final_clause_start - 1
        for marker in CONTRAST_MARKERS
    )


def score(line, specifics, voice):
    """Benchmark score: specifics + contrast + economy + voice."""
    points = 3 * len(specifics)
    if has_contrast_turn(line):
        points += 4
    # Economy: full marks at or under the 75-char aim, fading after.
    points += 5 if len(line) <= 75 else max(0, 5 - (len(line) - 75) // 4)
    points += voice
    return points


def main():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (score(*draft), -len(draft[0])),
        reverse=True,
    )
    line, specifics, voice = ranked[0]

    assert 1 <= len(line) <= 200, "line must fit the 200-character cap"
    assert line.endswith("."), "one standalone sentence"
    assert len(specifics) >= 3, "benchmark: at least three concrete specifics"
    for specific in specifics:
        assert specific in line, f"specific not present in line: {specific}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"chars={len(line)} specifics={len(specifics)} {specifics}")


if __name__ == "__main__":
    main()
