"""Emit one line about the real pain of deploying on a Friday.

Running this module stores the sentence in the entry output file,
preferring the shared /output directory when it can be used.
"""

from pathlib import Path

LINE = (
    "Friday at 4:59, I saw one green check and closed my laptop "
    "like leaving the building defuses the bomb."
)


def output_candidates() -> tuple[Path, Path]:
    """Return output locations in order of preference."""
    return Path("/output/entry.txt"), Path("output/entry.txt")


def save_line() -> Path:
    """Write the line to the best available output location."""
    for candidate in output_candidates():
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        return candidate
    raise OSError("no writable output location found")


if __name__ == "__main__":
    save_line()
