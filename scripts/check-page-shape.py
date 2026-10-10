#!/usr/bin/env python3
"""Forward to MagicSpells-Workspace/scripts/wiki/check-page-shape.py."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

TARGET = (
    Path(__file__).resolve().parent.parent.parent / "scripts" / "wiki" / "check-page-shape.py"
)

if not TARGET.is_file():
    sys.stderr.write(f"Missing workspace linter: {TARGET}\n")
    raise SystemExit(2)

sys.argv[0] = str(TARGET)
runpy.run_path(str(TARGET), run_name="__main__")
