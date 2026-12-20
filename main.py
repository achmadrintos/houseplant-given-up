"""One Line From a Houseplant That Has Given Up entry.

The plant refuses the late watering, has made peace with the dust,
said goodbye to the sun, and bequeathed the windowsill to the cactus:
resignation stacked in one breath, no explanation needed. The comedy
is the timing: the owner finally remembers the watering can exactly
when the plant has finished grieving and moved on.
"""

from os import environ
from pathlib import Path

LINE = (
    "Don't water me now \u2014 I've already made peace with the dust, "
    "said goodbye to the sun, and left the windowsill to the cactus."
)
MAX_CHARS = 160


def entry_text() -> str:
    """Validate the line against the brief: one line, 1-160 chars."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars; gate is 1-{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-empty line")
    for needed in ("Don't water me now", "dust", "windowsill", "cactus"):
        if needed not in LINE:
            raise ValueError(f"line is missing its tell: {needed}")
    return f"{LINE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
