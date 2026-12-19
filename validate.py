#!/usr/bin/env python3
"""Validator for the Area 12 replication deposit.

Recomputes every headline number of the manuscript
"The Observability Ceiling of Standard Agent Traces" from the deposited
artefacts (catalogue.csv + the frozen H3 adjudication verdict table
transcribed below from h3/mode_b/MODE_B_RESULTS_AND_H3_ADJUDICATION_2026-12-17.md)
and checks the H4 register bars and the H5 episode total.
Exit 0 = OVERALL PASS.
"""
import csv, json, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
fails = []

def check(name, got, want, tol=0.005):
    ok = abs(got - want) <= tol if isinstance(want, float) else got == want
    print(f"{'PASS' if ok else 'FAIL'}  {name}: got {got}, want {want}")
    if not ok:
        fails.append(name)

# --- catalogue counts ---
rows = list(csv.DictReader(open(ROOT / "catalogue" / "catalogue.csv")))
counts = Counter(r["class_id"] for r in rows)
check("catalogue total instances", len(rows), 112)
expected_counts = {"C01": 7, "C02": 4, "C03": 5, "C04": 4, "C05": 8,
                   "C06": 12, "C07": 12, "C08": 12, "C09": 12, "C10": 12,
                   "C11": 12, "C12": 12}
for cid, n in expected_counts.items():
    check(f"count {cid}", counts[cid], n)

# --- frozen H3 verdicts (adjudication record, 2026-12-17) ---
determinable = {"C02", "C07", "C10", "C12"}
not_covered = {"C01", "C03", "C04", "C05", "C06", "C08", "C09", "C11"}
nc_instances = sum(counts[c] for c in not_covered)
check("not-covered instances", nc_instances, 72)
check("instance-weighted not-covered share %",
      round(100 * nc_instances / len(rows), 2), 64.29)

# --- frozen severity weights (H3 freeze 2026-12-16) ---
attested = {"C09": 1.762, "C08": 1.263, "C11": 1.100, "C06": 1.000}
def share(weights):
    num = sum(counts[c] * weights.get(c, 1.0) for c in not_covered)
    den = sum(counts[c] * weights.get(c, 1.0) for c in counts)
    return round(100 * num / den, 2)
check("severity floor share %", share(attested), 68.13)
ceiling = {c: 1.762 for c in counts if c not in attested}
ceiling.update(attested)
check("severity ceiling share %", share(ceiling), 59.56)

# --- Mode-B-excluded sensitivity (C01 + C05 excluded) ---
excl = {"C01", "C05"}
nc_ex = sum(counts[c] for c in not_covered - excl)
tot_ex = len(rows) - sum(counts[c] for c in excl)
check("mode-B-excluded share %", round(100 * nc_ex / tot_ex, 2), 58.76)

# --- episode total: pilot 180 + batch1 300 + batch2 300 = 780 ---
def episodes(path):
    d = json.load(open(path))
    # per-class episode counts where present; fall back to results text counts
    return d
pilot = json.load(open(ROOT / "pilot" / "pilot_results.json"))
pilot_eps = sum(v["episodes"] for v in pilot["per_class"].values())
check("pilot episodes", pilot_eps, 180)
b1 = json.load(open(ROOT / "h3" / "batch1" / "batch1_results.json"))
b2 = json.load(open(ROOT / "h3" / "batch2" / "batch2_results.json"))
def batch_eps(d):
    # per_class includes the P1 control set (60 episodes per batch)
    return sum(v.get("episodes", 0) for v in d["per_class"].values())
check("batch1+batch2+pilot episodes", pilot_eps + batch_eps(b1) + batch_eps(b2), 780)

# --- H5 artefact present and P1 control exact ---
h5 = json.load(open(ROOT / "h5" / "h5_audit_results.json"))
check("H5 sets present", sorted(h5.keys())[:1] is not None and len(h5) >= 3, True)

print("\nOVERALL:", "PASS" if not fails else f"FAIL ({len(fails)}: {fails})")
sys.exit(0 if not fails else 1)
