"""Reproduce round 008 and preserve actual calculation outputs.

This is not an official Physics Commons verifier. It uses no network access,
and a passing run establishes neither novelty nor a full landmark solution.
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
JOBS = [
    ("strong_cp_quantum_vacuum/verify_quantum_basin.py", ["quantum_basin_results.json"]),
    ("strong_cp_matching/verify_gaugeless_mass_phase.py", ["gaugeless_mass_phase_results.json"]),
    ("strong_cp_matching/verify_singlet_mass_phase.py", ["singlet_mass_phase_results.json"]),
    ("strong_cp_matching/verify_mixed_kernel_map.py", ["mixed_kernel_map_results.json"]),
    ("strong_cp_quantum_vacuum/verify_nested_resolvent_zero.py", ["nested_resolvent_zero_results.json"]),
    ("strong_cp_resolvent/verify_resolvent_certificate.py", ["resolvent_certificate_results.json"]),
    ("vacuum_quantum/verify_unimodular_hilbert.py", ["unimodular_hilbert_results.json"]),
    ("vacuum_quantum/verify_casimir_threshold.py", ["casimir_threshold_results.json"]),
    ("vacuum_quantum/verify_quantum_decoupling.py", ["quantum_decoupling_results.json"]),
]
AUDIT_JOB = ("strong_cp_quantum_vacuum/audit_quantum_basin.py", ["quantum_basin_audit_results.json"])
AUDIT_PREREQUISITE = "strong_cp_quantum_vacuum/verify_quantum_basin.py"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(job):
    relative, result_names = job
    path = ROOT / relative
    begin = time.monotonic()
    env = os.environ.copy()
    for key in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"]:
        env[key] = "1"
    env["MPLBACKEND"] = "Agg"
    output = ROOT / "verification" / (relative.replace("/", "__") + ".stdout.txt")
    try:
        proc = subprocess.run(
            [sys.executable, path.name], cwd=path.parent, env=env,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
            timeout=240,
        )
        output.write_text(proc.stdout)
        exit_code = proc.returncode
    except subprocess.TimeoutExpired as exc:
        captured = exc.stdout or b""
        if isinstance(captured, bytes):
            captured = captured.decode("utf-8", errors="replace")
        output.write_text(captured + "\nRUNNER: calculation exceeded 240 seconds.\n")
        exit_code = 124
    generated = []
    if exit_code == 0:
        for name in result_names:
            source = path.parent / name
            data = json.loads(source.read_text())
            destination = ROOT / "verification" / (relative.replace("/", "__") + "__" + name)
            destination.write_text(json.dumps(data, indent=2) + "\n")
            generated.append({
                "source": str(source.relative_to(ROOT)),
                "captured_file": str(destination.relative_to(ROOT)),
                "sha256": sha(destination),
            })
    return {
        "script": relative,
        "exit_code": exit_code,
        "elapsed_seconds": round(time.monotonic() - begin, 3),
        "script_sha256": sha(path),
        "stdout_file": str(output.relative_to(ROOT)),
        "stdout_sha256": sha(output),
        "generated_results": generated,
    }


def main():
    (ROOT / "verification").mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        records = list(pool.map(run, JOBS))
    # This independent audit reads the freshly reproduced quantum-basin JSON.
    # Sequence it after that calculation, never against a stale committed file.
    prerequisite = next(item for item in records if item["script"] == AUDIT_PREREQUISITE)
    if prerequisite["exit_code"] == 0:
        records.append(run(AUDIT_JOB))
    else:
        records.append({"script": AUDIT_JOB[0], "exit_code": 125,
                        "reason": "Prerequisite quantum-basin calculation failed; dependent audit skipped.",
                        "script_sha256": sha(ROOT / AUDIT_JOB[0]), "generated_results": []})
    passed = all(record["exit_code"] == 0 for record in records)
    result = {
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "status": "all included scripts passed" if passed else "failures present",
        "scope": "Reproduction of explicitly scoped calculations. No official verdict, full landmark solution, Lean certificate or novelty certification is implied.",
        "scripts": records,
    }
    (ROOT / "verification_summary.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
