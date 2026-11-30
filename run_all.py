#!/usr/bin/env python3
"""
run_all.py
==========
Top-level reproducible orchestrator for:
"Multiscale Thalamocortical CPEB4 Microexon Vulnerability Unifies Non-Invasive Brain
Stimulation Efficacy Across Autism Spectrum Severity"

Usage:
  python run_all.py --from-processed   # Offline execution from cached raw/processed datasets
  python run_all.py                    # Full re-curation + modeling + figures + math audit
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"

PIPELINE = [
    ("01_fetch_and_curate_data.py", True),
    ("02_epidemiology_umbrella_nma.py", True),
    ("03_thalamocortical_biophysical_model.py", True),
    ("03b_sensitivity_and_robustness.py", True),
    ("04_generate_figures.py", False),
    ("05_independent_math_audit.py", False),
    ("07_audit_all.py", False),
]


def main() -> None:
    ap = argparse.ArgumentParser(description="Execute full TCM-NIBS reproducibility pipeline.")
    ap.add_argument("--from-processed", action="store_true", help="Run offline using cached processed files.")
    args = ap.parse_args()

    t0 = time.time()
    for script, accepts_flag in PIPELINE:
        cmd = [sys.executable, str(SRC / script)]
        if args.from_processed and accepts_flag:
            cmd.append("--from-processed")
        print(f"\n>>> Running: {' '.join(cmd)}")
        res = subprocess.run(cmd, cwd=str(ROOT), check=False)
        if res.returncode != 0:
            raise SystemExit(f"Pipeline failed at {script} with exit code {res.returncode}")

    dt = time.time() - t0
    print(f"\n=== ALL PIPELINE STAGES COMPLETED SUCCESSFULLY in {dt:.1f} s ===")


if __name__ == "__main__":
    main()
