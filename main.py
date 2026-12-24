"""Write the Wi-Fi router's excuse for dropping a call.

The joke is assembled from three beats a router would actually know:
the microwave interfering on the 2.4 GHz band, the router's own
blinking lights, and a punchline that treats the interference as a
romance it chose over the call. The program checks the 160-character
gate before writing the single line to /output/entry.txt.
"""

import os

LIMIT = 160

SETUP = "Sorry I dropped your call: the microwave started "
SPARK = "flirting on my frequency, "
PUNCHLINE = "and honestly, the sparks were mutual."


def excuse() -> str:
    """Join the beats and verify the line fits the gate."""
    line = SETUP + SPARK + PUNCHLINE
    if not line.strip():
        raise ValueError("the router said nothing")
    if "\n" in line:
        raise ValueError("the excuse must be one line")
    if len(line) > LIMIT:
        raise ValueError(f"{len(line)} characters, over the {LIMIT} gate")
    for beat in ("dropped your call", "microwave", "frequency", "sparks"):
        if beat not in line:
            raise ValueError(f"the excuse lost its {beat!r} beat")
    return line


def main() -> None:
    line = excuse()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
