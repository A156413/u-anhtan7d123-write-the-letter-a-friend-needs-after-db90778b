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
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return Path("/output") / "entry.txt"
    base = Path(raw)
    # Accept either a root containing output/ or the output dir itself.
    if base.name == "output":
        return base / "entry.txt"
    return base / "output" / "entry.txt"


def _best_effort_chmod(path: Path, mode: int) -> None:
    """Chmod if permitted; never fail the run over permissions metadata.

    In the grader, /output may be owned by another user, so chmod can
    raise PermissionError even though writing the file succeeds.
    """
    try:
        os.chmod(path, mode)
    except OSError as exc:
        print(f"warning: could not chmod {path} to {oct(mode)}: {exc}")


def verify(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text.strip(), "letter must not be only whitespace"
    text.encode("utf-8")  # must be UTF-8 encodable


def main() -> None:
    verify(LETTER)
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        # The directory may already exist but be owned/read-only-ish in
        # the grader; only fail if it genuinely is not there afterwards.
        print(f"warning: mkdir {path.parent} failed: {exc}")
        if not path.parent.is_dir():
            raise
    _best_effort_chmod(path.parent, 0o755)
    path.write_text(LETTER, encoding="utf-8", newline="\n")
    _best_effort_chmod(path, 0o644)

    written = path.read_text(encoding="utf-8")
    verify(written)
    assert written == LETTER, "written letter differs from source letter"
    assert os.access(path, os.R_OK), "output file is not readable"
    try:
        mode = stat.S_IMODE(path.stat().st_mode)
        mode_str = oct(mode)
        if mode != 0o644:
            # Warn only: grader umask/filesystem may not honour 0644,
            # and that must not fail an otherwise correct entry.
            print(f"warning: output mode {mode_str} != 0o644 (continuing)")
    except OSError as exc:
        mode_str = f"unknown ({exc})"
    print(f"wrote {path} ({len(written)} chars, mode {mode_str})")


if __name__ == "__main__":
    main()
