#!/usr/bin/env python3
"""One Line, One Excuse — entry writer.

Writes a single-sentence studio delay excuse to /output/entry.txt
(or to a path given on the command line, for local checks).
"""

import sys
from pathlib import Path

# Final excuse: corporate studio voice that quietly falls apart —
# a specific, escalating absurdity instead of stock "polish" talk.
EXCUSE = (
    "We are delaying the launch to protect our creative vision, "
    "after playtesters beat the final boss in four minutes by "
    "complimenting his hat until he cried, quit, and mailed them the ending."
)

MAX_CHARS = 200
DEFAULT_OUTPUT = Path("/output/entry.txt")


def check_entry(text: str) -> list[str]:
    """Return a list of gate problems; empty means the entry passes."""
    problems: list[str] = []
    if not text.strip():
        problems.append("entry is blank or whitespace only")
    if len(text) < 1:
        problems.append("entry is empty")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8: {exc}")
    return problems


def resolve_destination(argv: list[str]) -> Path:
    if len(argv) > 1:
        return Path(argv[1])
    return DEFAULT_OUTPUT


def main(argv: list[str] | None = None) -> int:
    args = sys.argv if argv is None else argv
    destination = resolve_destination(args)

    problems = check_entry(EXCUSE)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} chars to {destination} (limit {MAX_CHARS})")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
