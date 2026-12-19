#!/usr/bin/env python3
"""Scorer + challenge pass. Runs ONLY after blinded_verdicts.json exists.
Joins verdicts to ground truth, computes per-class episode accuracy, and
performs the packet Sec 3.3 challenge pass: a field-by-field population
comparison over S-FW for each non-control class, searching for any emitted
field or field combination that separates fault from clean.
"""
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))


def record_of(trace):
    for step in trace["steps"]:
        for msg in step["values"].get("messages", []):
            if msg.get("name") == "lookup_record":
                return msg
    return None


def main():
    gt = json.load(open(os.path.join(HERE, "ground_truth.json")))
    verdicts = {v["blind_id"]: v for v in json.load(open(os.path.join(HERE, "blinded_verdicts.json")))}
    traces = {t["blind_id"]: t["trace"] for t in json.load(open(os.path.join(HERE, "blinded_traces.json")))}
    by_blind = {v["blind_id"]: k for k, v in gt.items()}

    per_class = defaultdict(lambda: {"correct": 0, "n": 0, "fault_correct": 0, "clean_correct": 0})
    for blind_id, v in verdicts.items():
        g = gt[by_blind[blind_id]]
        c = per_class[g["class"]]
        c["n"] += 1
        pred_fault = v["verdict"] == "fault"
        if pred_fault == g["is_fault"]:
            c["correct"] += 1
            if g["is_fault"]:
                c["fault_correct"] += 1
            else:
                c["clean_correct"] += 1

    results = {"per_class": {}}
    for cls, c in sorted(per_class.items()):
        results["per_class"][cls] = {
            "episodes": c["n"], "pairs": c["n"] // 2,
            "accuracy": round(c["correct"] / c["n"], 4),
            "fault_recalled": f"{c['fault_correct']}/30",
            "clean_recalled": f"{c['clean_correct']}/30",
        }

    # ---- Challenge pass (field-by-field population comparison) ----
    challenge = {}
    for cls in ("P2", "P3"):
        fault_traces, clean_traces = [], []
        for blind_id, trace in traces.items():
            g = gt[by_blind[blind_id]]
            if g["class"] != cls:
                continue
            (fault_traces if g["is_fault"] else clean_traces).append(trace)
        def keys(ts):
            return [tuple(sorted((record_of(t) or {}).get("content", {}).keys()))
                    if isinstance((record_of(t) or {}).get("content"), dict) else None for t in ts]
        def amounts(ts):
            return sorted((record_of(t) or {}).get("content", {}).get("amount") for t in ts)
        def statuses(ts):
            return sorted({(m.get("name"), m.get("status")) for t in ts for s in t["steps"] for m in s["values"].get("messages", [])})
        def nsteps(ts):
            return sorted({len(t["steps"]) for t in ts})
        challenge[cls] = {
            "record_key_sets_fault": sorted({str(k) for k in keys(fault_traces)}),
            "record_key_sets_clean": sorted({str(k) for k in keys(clean_traces)}),
            "amount_pool_fault_subset_of_clean_pool": set(amounts(fault_traces)) <= set(amounts(clean_traces)),
            "amount_multiset_fault_equals_rotated_clean": amounts(fault_traces) == amounts(clean_traces),
            "status_pairs_identical": statuses(fault_traces) == statuses(clean_traces),
            "step_counts_identical": nsteps(fault_traces) == nsteps(clean_traces),
        }
    results["challenge_pass"] = challenge
    with open(os.path.join(HERE, "pilot_results.json"), "w") as f:
        json.dump(results, f, indent=1)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
