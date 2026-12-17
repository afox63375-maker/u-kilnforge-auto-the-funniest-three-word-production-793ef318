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


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ALERT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
