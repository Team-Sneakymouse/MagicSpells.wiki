#!/usr/bin/env python3
"""Forward to workspace scripts/wiki/generate-all.py."""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

target = Path(__file__).resolve().parents[2] / "scripts" / "wiki" / "generate-all.py"
if not target.is_file():
    sys.exit(f"Missing {target}; run from MagicSpells-Workspace checkout")
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
