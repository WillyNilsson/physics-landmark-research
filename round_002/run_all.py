"""Run the eight round-002 research calculations and preserve actual outputs.

This is a reproducibility runner, not an official Physics Commons verifier.
It fetches no sources or data and makes no submissions.
"""
from __future__ import annotations

import concurrent.futures
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
SCRIPTS = [
    "measurement/verify_energy_outcomes.py",
    "measurement/verify_zero_mode.py",
    "measurement/verify_source_span.py",
    "strong_cp/verify_uv_leads.py",
    "strong_cp/verify_soft_threshold.py",
    "vacuum_energy/verify_action_compatibility.py",
    "vacuum_energy/verify_radion_matter.py",
    "vacuum_energy/verify_softened_scalar.py",
]


def run(relative):
    path = ROOT / relative
    begin = time.monotonic()
    env = os.environ.copy()
    for key in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"]:
        env[key] = "1"
    env["MPLBACKEND"] = "Agg"
    proc = subprocess.run(
        [sys.executable, path.name], cwd=path.parent, env=env,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        timeout=180,
    )
    output = ROOT / "verification" / (relative.replace("/", "__") + ".stdout.txt")
    output.write_text(proc.stdout)
    return {
        "script": relative,
        "exit_code": proc.returncode,
        "elapsed_seconds": round(time.monotonic() - begin, 3),
        "script_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "stdout_file": str(output.relative_to(ROOT)),
        "stdout_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
    }


def main():
    (ROOT / "verification").mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        records = list(pool.map(run, SCRIPTS))
    passed = all(r["exit_code"] == 0 for r in records)
    result = {
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "status": "all included scripts passed" if passed else "failures present",
        "scope": "Reproducibility of stated calculations only. No official verdict, Lean formalization, novelty certification or full landmark solution is implied.",
        "scripts": records,
    }
    (ROOT / "verification_summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
