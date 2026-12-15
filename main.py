"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes one funny line about deploying code on a Friday to
/output/entry.txt. Angle: the cautious 1% rollout that somehow
finds the single worst person to receive it, at the single worst
moment, with a concrete broken checkout total as the receipt.
129 characters, inside the 1-140 character gate.
"""

import os

ENTRY = (
    # Setup: a careful Friday rollout at 4:59.
    "Rolled Friday's deploy to 1% at 4:59; "
    # Twist: the 1% is Dave from Sales, mid-demo.
    "the 1% was Dave from Sales, mid-demo, "
    # Receipt: the exact broken number the client saw.
    "showing our biggest client a checkout total of $0.00."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Gate guard: one line, 1-140 characters, never only whitespace.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
