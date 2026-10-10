#!/usr/bin/env python3
"""Thin wrapper → MagicSpells-Workspace/scripts/wiki/generate-spell-index.py"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

TARGET = (
    Path(__file__).resolve().parents[2] / "scripts" / "wiki" / "generate-spell-index.py"
)
raise SystemExit(subprocess.call([sys.executable, str(TARGET), *sys.argv[1:]]))
