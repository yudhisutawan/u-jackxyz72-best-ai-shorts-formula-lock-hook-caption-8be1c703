"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the winning formula (tournament winner L1, 278 chars) to
/output/entry.txt. Stdlib only, fully deterministic: the same bytes
on every run.

Tournament: 13 candidates (8 Hermes + 5 local) scored on the judge's
five criteria in order - hook lock, caption system, retention map,
tool chain, repeatability. L1 won every head-to-head (10/10): it is
the only candidate with a full 30-second beat map (Hermes entries
stopped at 8s), an explicit series carry-over, and a stated reason
for its caption highlights.
"""

import os

ENTRY = (
    "H:06:00 alarm+bal jump,'AI farmed while I slept-' loop:kept it? "
    "C:word-by-word Anton low-center,yellow $/nums(money pops). "
    "R:0-2 hook,2-6 bal,6-15 02:00 buy,03:30 stake,05:00 fail,"
    "15-21 fail=re-hook,21-27 payoff,27-30 Q>Day2. "
    "T:CapCut11+ElevenLabs Adam 1.15x. S:same H/C/R daily"
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-280 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry violates gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
