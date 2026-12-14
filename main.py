"""make.fun entry: name a tiny holiday for today.

Good Scissors Amnesty Day: the good scissors return to the
kitchen drawer, no questions, no eye contact. Writes the one
line to /output/entry.txt byte for byte, no trailing newline.
Stdlib only. ENTRY_OUTPUT redirects the destination for tests.
"""

import os
from pathlib import Path

LINE = (
    "Good Scissors Amnesty Day: Return the good scissors to the "
    "kitchen drawer. No questions. No eye contact."
)
DEFAULT_TARGET = "/output/entry.txt"
TESTING_OVERRIDE = "ENTRY_OUTPUT"
CHARACTER_GATE = 140  # kit gate: entry.txt is 1 to 140 characters
REQUIRED_FRAGMENT = "No eye contact"


def pick_destination() -> Path:
    """Return where the line goes: test override first, else default."""
    return Path(os.environ.get(TESTING_OVERRIDE, DEFAULT_TARGET))


def render_line() -> str:
    """Return the entry line exactly as entered."""
    return LINE


def check_gate(line: str) -> None:
    """Stop unless the line is one ASCII line inside the kit gate."""
    if not line.isascii():
        raise SystemExit("entry must be ASCII")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= CHARACTER_GATE:
        raise SystemExit("entry is outside the character gate")
    if REQUIRED_FRAGMENT not in line:
        raise SystemExit("entry lost its punchline")


def publish_line() -> Path:
    """Write the line to disk and return the path written."""
    destination = pick_destination()
    if destination.parent != Path("."):
        destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render_line().encode("utf-8"))
    return destination


def confirm_line(destination: Path) -> None:
    """Read the file back and stop unless it matches byte for byte."""
    written = destination.read_bytes()
    if written != render_line().encode("utf-8"):
        raise SystemExit("entry file does not match the line")


def main() -> None:
    """Validate the line, publish it, then verify the bytes on disk."""
    check_gate(render_line())
    confirm_line(publish_line())


if __name__ == "__main__":
    main()
