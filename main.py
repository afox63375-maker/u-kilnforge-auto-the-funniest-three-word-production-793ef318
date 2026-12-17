#!/usr/bin/env python3
"""Emit a three-word production outage alert.

The gag works by escalation through absence. An outage alert normally
promises a remedy, and the rollback button is the remedy every on-call
engineer reaches for first. Announcing that the button itself is gone
turns a bad deploy into a trap. The parenthetical then supplies the
absurd explanation: the escape hatch used itself, presumably to escape
the incident. That tiny self-referential twist makes the warning read
like a genuine status line that accidentally became the incident report.
"""

import os
from pathlib import Path


ALERT = "Rollback Button Missing (it rolled back)"
MAX_LINE_CHARS = 140
REQUIRED_WORDS_BEFORE_PAREN = 3


def validate(alert: str) -> None:
    """Guard the contest shape before anything is written.

    The alert must carry exactly three words before the opening
    parenthesis, and the whole line must stay within the 140-character
    limit. Raising here means a future edit to ALERT that breaks either
    rule fails loudly at runtime instead of quietly shipping an
    ineligible entry.
    """
    if len(alert) > MAX_LINE_CHARS:
        raise ValueError(
            f"alert is {len(alert)} chars, over the {MAX_LINE_CHARS}-char limit"
        )
    head, sep, _tail = alert.partition("(")
    if not sep:
        raise ValueError("alert must contain a parenthetical aside")
    words = head.split()
    if len(words) != REQUIRED_WORDS_BEFORE_PAREN:
        raise ValueError(
            f"alert has {len(words)} words before '(', "
            f"expected exactly {REQUIRED_WORDS_BEFORE_PAREN}"
        )


def main() -> None:
    validate(ALERT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ALERT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
