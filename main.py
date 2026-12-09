#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

A tiny rubric engine. It holds a shortlist of original one-line excuses,
scores each against the judge's published brief (laugh first, believability
second, fresh wording third), and writes the winning line to
/output/entry.txt. The choice is deterministic: same input, same line.
"""

from __future__ import annotations

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140

# --- Rubric ---------------------------------------------------------------
# Weights follow the judge brief's order: the laugh matters most, then
# whether a real person could actually say it, then freshness. They sum
# to 1.0 so every total is a score out of 10.
WEIGHTS = {
    "laugh": 0.5,
    "believable": 0.3,
    "fresh": 0.2,
}
assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9

# Each candidate is (line, laugh 0-10, believable 0-10, fresh 0-10).
# Scores are the program's own judgement of the line against the brief.
CANDIDATES = [
    (
        "A goose claimed the zebra crossing outside my house, "
        "and I wasn't about to argue with it.",
        9, 8, 9,
    ),
    (
        "My dog buried my car keys in the garden, then sat on the "
        "spot like it was classified.",
        8, 9, 8,
    ),
    (
        "My lift broke down between floors with a man reheating fish, "
        "so I took the stairs and then a shower.",
        8, 7, 9,
    ),
    (
        "I left on time, but my neighbour's escaped parrot spent twenty "
        "minutes insulting me from the roof.",
        8, 6, 9,
    ),
    (
        "The bus came, saw me, and kept going - I think it recognised "
        "me from yesterday.",
        6, 8, 4,
    ),
    (
        "My alarm went off, my phone agreed with it, and then both of "
        "them went back to sleep.",
        6, 7, 5,
    ),
]


def score(candidate: tuple[str, int, int, int]) -> float:
    """Weighted rubric score for one candidate excuse."""
    _, laugh, believable, fresh = candidate
    marks = {"laugh": laugh, "believable": believable, "fresh": fresh}
    return sum(marks[key] * WEIGHTS[key] for key in WEIGHTS)


def pick_best(candidates: list[tuple[str, int, int, int]]) -> str:
    """Return the highest-scoring line; earliest wins any tie."""
    best_line, best_score = None, float("-inf")
    for candidate in candidates:
        total = score(candidate)
        if total > best_score:
            best_line, best_score = candidate[0], total
    assert best_line is not None
    return best_line


def validate(line: str) -> None:
    """Enforce the gate: 1-140 chars, one line, non-blank, UTF-8."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-blank with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable


def main() -> None:
    line = pick_best(CANDIDATES)
    validate(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
