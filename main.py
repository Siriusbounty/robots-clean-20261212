"""No invasion, just a smart doorbell with opinions of its own.

Stdlib only and deterministic, so the joke lands the same way twice.
"""

from pathlib import Path

DOORBELL_JOKE = (
    "The robots never stormed the house; my doorbell now decides "
    "who's worth answering, and lately it lets the delivery guy in "
    "before it lets in me."
)


def ring_the_bell() -> None:
    out_file = Path("/output/entry.txt")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(DOORBELL_JOKE + "\n", encoding="utf-8")
    print(DOORBELL_JOKE)


if __name__ == "__main__":
    ring_the_bell()
