#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt: one routine per day, five minutes or less, no
equipment, covering stretches, eye rest, posture work and a breathing
reset. Every movement is gentle and safe for an ordinary office
worker at a desk. Deterministic: the same plan every run.
Pure standard library only.
"""

import os
import sys

PLAN = (
    "Seven-Day Desk-Break Plan \u2014 five minutes a day, no equipment.\n"
    "Day 1 \u2014 Neck & shoulders: slow neck rolls, 5 each way; shoulder rolls, "
    "10 backwards; chin tucks, 10 slow. Sit tall, feet flat.\n"
    "Day 2 \u2014 Eyes: 20-20-20 \u2014 every 20 minutes, look 20 feet away for "
    "20 seconds. Finish with 10 slow blinks and warm palms over closed eyes.\n"
    "Day 3 \u2014 Spine: seated twist, hold 15 seconds each side; slow seated "
    "cat-cow, 8 rounds; stand, reach both arms overhead, hold 10 seconds.\n"
    "Day 4 \u2014 Hands & wrists: wrist circles, 10 each way; finger spreads, "
    "10; prayer stretch, hold 15 seconds; shake your hands loose.\n"
    "Day 5 \u2014 Hips & legs: seated marches, 20; ankle circles, 10 each way; "
    "stand holding your desk, 10 slow calf raises.\n"
    "Day 6 \u2014 Posture: wall angels, 8 slow; shoulder-blade squeezes, "
    "10 holds of 5 seconds; chin tucks, 10.\n"
    "Day 7 \u2014 Breathing reset: box breathing \u2014 in for 4, hold for 4, "
    "out for 4, hold for 4, for 6 rounds. Finish with one long full-body "
    "stretch. Stop any move that hurts."
)

MAX_CHARS = 1000


def validate_plan(text: str) -> None:
    """Check the plan is 1 to 1000 characters and covers all seven days.

    The file on disk carries one trailing newline, so the check counts
    it too: the gate reads the file, not the bare string.

    Exits non-zero with a clear error if a check fails, so a bad
    plan never reaches the output file.
    """
    if not text.strip():
        print("error: plan must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(text) + 1 > MAX_CHARS:
        print(
            f"error: plan file must be at most {MAX_CHARS} characters "
            f"including its trailing newline, got {len(text) + 1}",
            file=sys.stderr,
        )
        sys.exit(1)
    for day in range(1, 8):
        if f"Day {day}" not in text:
            print(f"error: plan is missing Day {day}", file=sys.stderr)
            sys.exit(1)
    for keyword in ("Neck", "Eyes", "Spine", "Hands", "Hips", "Posture",
                    "Breathing"):
        if keyword not in text:
            print(f"error: plan is missing the {keyword} day", file=sys.stderr)
            sys.exit(1)


def main() -> None:
    validate_plan(PLAN)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
