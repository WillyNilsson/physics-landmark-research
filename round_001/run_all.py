"""Reproduce the included calculations and record actual stdout and outcomes.

This runner is not an official Physics Commons verifier. It never submits
anything and never fetches new data. The bundled original figure data are used.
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

ROOT=Path(__file__).resolve().parent
SCRIPTS=[
    "strong_cp/explore_sector_cutoffs.py",
    "strong_cp/explore_flavor_transport.py",
    "measurement/verify.py",
    "measurement/audit_record_rates.py",
    "measurement/verify_cycle_tradeoff.py",
    "glass/verify_resolvent.py",
    "glass/analyze_published_clocks.py",
    "vacuum_energy/verify_vacuum_leads.py",
    "vacuum_energy/audit_two_threshold.py",
    "yang_mills/verify_transfer.py",
]


def run(relative):
    path=ROOT/relative
    begin=time.monotonic()
    env=os.environ.copy()
    for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"]:
        env[key]="1"
    proc=subprocess.run([sys.executable,path.name],cwd=path.parent,env=env,
                        stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    output=ROOT/"verification"/(relative.replace("/","__")+".stdout.txt")
    output.write_text(proc.stdout)
    return {"script":relative,"exit_code":proc.returncode,
            "elapsed_seconds":round(time.monotonic()-begin,3),
            "script_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "stdout_file":str(output.relative_to(ROOT)),
            "stdout_sha256":hashlib.sha256(output.read_bytes()).hexdigest()}


def main():
    (ROOT/"verification").mkdir(exist_ok=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        records=list(pool.map(run,SCRIPTS))
    result={"recorded_utc":datetime.now(timezone.utc).isoformat(),
            "status":"all included scripts passed" if all(r["exit_code"]==0 for r in records) else "failures present",
            "scope":"Reproducibility of stated calculations only. No official checker verdict, Lean formalization, novelty certification or full landmark solution is implied.",
            "scripts":records}
    (ROOT/"verification_summary.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    if any(r["exit_code"]!=0 for r in records):raise SystemExit(1)


if __name__=="__main__":
    main()
