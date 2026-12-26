"""Write the battery's one-line excuse to /output/entry.txt."""

import os

# The battery is not confessing to weakness here.
# It is claiming it took the fall for its owner:
# the screen-time report was about to expose them both,
# so dying early becomes an act of loyalty, and the
# final word turns that loyalty into the punchline.
EXCUSE = (
    "I died at 12% before your screen-time report "
    "could testify. I'm loyal, not immortal."
)


def main():
    # The harness judges exactly one short line, so the
    # program writes the excuse and nothing around it.
    # Stay inside the 1-140 character gate, always.
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
