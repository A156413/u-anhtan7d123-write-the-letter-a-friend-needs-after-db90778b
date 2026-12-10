#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os
import stat
from pathlib import Path

LETTER = """Dear friend,

I know that hollow refresh-the-chart feeling, as if the next candle might apologize. It won't. That sting doesn't make you foolish — it's your first tuition payment, painfully memorable.

Here's the lesson I'd tape above your desk: before you tap buy, write the amount you can lose without needing revenge, and the price where you'll admit you're wrong. If either is fuzzy, you're asking adrenaline to do arithmetic.

Tonight, close the app. Eat something warm. Tell me the ugly number if you want; I won't flinch or lecture. Tomorrow we'll look together, smaller and clearer. You're still in this — now you know what a plan is for.

— Your friend who has refreshed, too
"""

MAX_CHARS = 700


def output_path() -> Path:
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/"))
    # Accept either a root containing output/ or the output dir itself.
    if base.name == "output":
        return base / "entry.txt"
    return base / "output" / "entry.txt"


def verify(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text.strip(), "letter must not be only whitespace"
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    verify(LETTER)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(path.parent, 0o755)
    path.write_text(LETTER, encoding="utf-8", newline="\n")
    os.chmod(path, 0o644)

    written = path.read_text(encoding="utf-8")
    verify(written)
    assert written == LETTER, "written letter differs from source letter"
    mode = stat.S_IMODE(path.stat().st_mode)
    assert mode == 0o644, f"output mode {oct(mode)} != 0o644"
    print(f"wrote {path} ({len(written)} chars, mode {oct(mode)})")


if __name__ == "__main__":
    main()
