#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to entry.txt.

The line is fixed and deterministic: this program's whole job is to
deliver that single line, in the alarm clock's own guilty voice, to
whichever output location the runner provides.
"""

import os
import tempfile
from pathlib import Path

# Tournament winner, revised: the timestamp grounds it at the exact
# moment of betrayal, "whispered"/"nodded" make the kitchen conspiracy
# visual, and "kitchen" stays as the final punch word.
LINE = (
    "At 7:00 the microwave whispered you looked peaceful, "
    "the fridge nodded, and I refused to betray the kitchen."
)

MAX_CHARS = 160  # bounty cap
TARGET_CHARS = 150  # stricter internal target, kept with margin


def resolve_output_path() -> Path:
    """Pick the output file from the runner's environment, in order."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        candidate = Path(entry_output)
        # A .txt value names the file itself; anything else is a directory.
        if candidate.suffix.lower() == ".txt":
            return candidate
        return candidate / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    if Path("/output").is_dir():
        return Path("/output/entry.txt")

    return Path("./entry.txt")


def validate(line: str) -> None:
    """Fail loudly rather than ever write a non-compliant entry."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters; cap is {MAX_CHARS}")
    if len(line) > TARGET_CHARS:
        raise ValueError(
            f"line is {len(line)} characters; internal target is {TARGET_CHARS}"
        )


def write_atomically(path: Path, line: str) -> None:
    """Write via a temp file in the same directory, then replace.

    The temp file is chmodded 0644 before the replace so the final
    entry.txt always lands with predictable permissions (mkstemp
    defaults to 0600).
    """
    parent = path.parent if str(path.parent) else Path(".")
    parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=".entry-", suffix=".tmp", dir=str(parent)
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(line + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


def main() -> int:
    validate(LINE)
    write_atomically(resolve_output_path(), LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
