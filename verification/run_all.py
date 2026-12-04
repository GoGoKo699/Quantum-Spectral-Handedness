#!/usr/bin/env python3
"""Run the scientific verifiers."""

from pathlib import Path
from subprocess import run
import sys


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for script in (
        "check_threshold.py",
        "check_qutrit.py",
        "verify_orthogonal_handedness.py",
        "verify_adaptive_root.py",
    ):
        run([sys.executable, str(folder / script)], check=True)
