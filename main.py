"""The Funniest Gym Excuse - make.fun bounty u-ronigrv-the-funniest-gym-excuse-59c7324c.

Writes a single funny excuse line to <output>/entry.txt, where <output>
is MAKEFUN_OUTPUT_DIR (default /output). Stdlib only, no network, no
chmod on the output directory or file (the grader runs as uid 65534).

Selected line (V2-airpod-monk, 116 chars): the only variant scoring a
full 5/5 on criterion 1 (explicit "I can't go to the gym today") and
4/4 in local pairwise judging; see variants.json for all 5 variants.
"""

import os

LINE = (
    "I can't go to the gym today: my left AirPod died halfway there, "
    "and I refuse to lift weights in silence like a monk."
)


def validate_line(line):
    """Return True only if line is a single valid excuse line.

    Rules: non-empty after stripping, 1-200 characters, no newline
    inside, pure ASCII (bytes == characters), no double space.
    """
    stripped = line.strip()
    if not stripped:
        return False
    if len(stripped) > 200:
        return False
    if "\n" in stripped or "\r" in stripped:
        return False
    if not stripped.isascii():
        return False
    if "  " in stripped:
        return False
    return True


def main():
    if not validate_line(LINE):
        raise ValueError("LINE failed validation")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE.strip())


if __name__ == "__main__":
    main()
