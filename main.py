"""A router confesses why the call dropped, in one line.

Three ingredients make the excuse land: a confession in the
router's own voice, a real piece of radio interference (a
microwave oven shares the 2.4 GHz band), and a punchline that
admits the interference was welcome. The candidate lines below
are scored against those beats and the 160-character gate, and
the best-scoring line is written to /output/entry.txt.
"""

import os

GATE = 160
REQUIRED_BEATS = ("dropped your call", "microwave", "frequency")

CANDIDATES = [
    " ".join([
        "Sorry I dropped your call:",
        "the microwave started flirting",
        "on my frequency, and honestly,",
        "the sparks were mutual.",
    ]),
    " ".join([
        "I dropped your call because",
        "the microwave winked at me",
        "on 2.4 GHz and I forgot",
        "everyone else in the house.",
    ]),
]


def score(line: str) -> int:
    """Reward the required beats and a crisp length; punish overflow."""
    points = sum(10 for beat in REQUIRED_BEATS if beat in line)
    points += 5 if "sparks" in line or "winked" in line else 0
    points -= max(0, len(line) - GATE)
    points -= 3 if "\n" in line else 0
    return points


def excuse() -> str:
    """Pick the best candidate and verify it against the gate."""
    line = max(CANDIDATES, key=score)
    if not line.strip():
        raise ValueError("the router stayed silent")
    if len(line) > GATE:
        raise ValueError(f"{len(line)} characters beats the {GATE} gate")
    missing = [beat for beat in REQUIRED_BEATS if beat not in line]
    if missing:
        raise ValueError(f"the excuse is missing {missing}")
    return line


def main() -> None:
    """Write the winning excuse, world-readable, as one line."""
    chosen = excuse()
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(chosen + "\n")
    os.chmod(target, 0o644)
    print(f"router excuse ({len(chosen)} chars) -> {target}")


if __name__ == "__main__":
    main()
