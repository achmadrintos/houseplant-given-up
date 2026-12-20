"""A houseplant files its resignation in a single sentence.

Timing is the joke: the watering can finally shows up after the
plant has already finished mourning, settled its affairs, and
signed the sunny spot over to a hardier neighbour. Every clause
closes another door, so the refusal feels final rather than sulky.
"""

from os import environ
from pathlib import Path

RESIGNATION = (
    "Don't water me now \u2014 I've already made peace with the dust, "
    "said goodbye to the sun, and left the windowsill to the cactus."
)
LIMIT = 160
REQUIRED_TELLS = ("water me", "dust", "sun", "windowsill", "cactus")


def validate(text: str) -> str:
    """Enforce the brief: exactly one line, between 1 and 160 chars."""
    if text.count("\n") != 0:
        raise ValueError("the entry must stay on one line")
    if not text.strip():
        raise ValueError("the entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry runs {len(text)} chars, over {LIMIT}")
    missing = [tell for tell in REQUIRED_TELLS if tell not in text]
    if missing:
        raise ValueError(f"missing tells: {', '.join(missing)}")
    return text


def main() -> None:
    destination = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(
        validate(RESIGNATION) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
