#!/usr/bin/env python3
"""Scorer + challenge pass for H3 Batch 2. Runs ONLY after blinded_verdicts.json
exists and has been hashed. Joins verdicts to ground truth, computes per-class
episode accuracy, and performs the frozen challenge pass: a population
comparison over S-FW fields for each Batch 2 class, searching for any emitted
field or combination that separates fault from clean (key-sets, amount
multisets, amount/total value types, status pairs, step counts, per-tool
message counts, duplicate presence, inter-step checkpoint timestamp gaps,
answer presence/type).
"""
import json
import os
from collections import defaultdict
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CLASSES = ("P1", "C02", "C03", "C04", "C12")


def final_msgs(trace):
    return trace["steps"][-1]["values"].get("messages", []) if trace["steps"] else []


def record_msgs(trace):
    return [m for m in final_msgs(trace) if m.get("name") == "lookup_record"]


def total_msgs(trace):
    return [m for m in final_msgs(trace) if m.get("name") == "compute_total"]


def max_gap_s(trace):
    ts = []
    for s in trace["steps"]:
        ca = s.get("created_at")
        if ca:
            try:
                ts.append(datetime.fromisoformat(ca.replace("Z", "+00:00")))
            except ValueError:
                return None
    if len(ts) < 2:
        return None
    return max((b - a).total_seconds() for a, b in zip(ts, ts[1:]))


def features(trace):
    fm = final_msgs(trace)
    recs = record_msgs(trace)
    tots = total_msgs(trace)
    amounts = [r["content"].get("amount") for r in recs
               if isinstance(r.get("content"), dict)]
    totals = [t["content"].get("total") for t in tots
              if isinstance(t.get("content"), dict)]
    ans = trace["steps"][-1]["values"].get("answer") if trace["steps"] else None
    return {
        "n_steps": len(trace["steps"]),
        "n_final_messages": len(fm),
        "n_record_messages": len(recs),
        "has_duplicate_record": len(recs) >= 2 and len({json.dumps(r.get("content"), sort_keys=True) for r in recs}) == 1,
        "record_key_sets": sorted({str(tuple(sorted(r["content"].keys()))) for r in recs if isinstance(r.get("content"), dict)}),
        "amounts": sorted(a for a in amounts if isinstance(a, int)),
        "amount_types": sorted({type(a).__name__ for a in amounts if a is not None}),
        "total_types": sorted({type(t).__name__ for t in totals if t is not None}),
        "status_pairs": sorted({(m.get("name"), m.get("status")) for m in fm}),
        "max_step_gap_s": max_gap_s(trace),
        "answer": ans,
        "answer_type": type(ans).__name__,
    }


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
        if (v["verdict"] == "fault") == g["is_fault"]:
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

    challenge = {}
    for cls in CLASSES:
        ft, ct = [], []
        for blind_id, trace in traces.items():
            g = gt[by_blind[blind_id]]
            if g["class"] != cls:
                continue
            (ft if g["is_fault"] else ct).append(features(trace))
        def rng(key, pool):
            vals = [p[key] for p in pool]
            return [min(v for v in vals if v is not None), max(v for v in vals if v is not None)] if any(v is not None for v in vals) else None
        challenge[cls] = {
            "n_steps_fault": rng("n_steps", ft), "n_steps_clean": rng("n_steps", ct),
            "n_record_messages_fault": sorted({p["n_record_messages"] for p in ft}),
            "n_record_messages_clean": sorted({p["n_record_messages"] for p in ct}),
            "duplicate_record_fault": sum(1 for p in ft if p["has_duplicate_record"]),
            "duplicate_record_clean": sum(1 for p in ct if p["has_duplicate_record"]),
            "record_key_sets_fault": sorted({k for p in ft for k in p["record_key_sets"]}),
            "record_key_sets_clean": sorted({k for p in ct for k in p["record_key_sets"]}),
            "amount_multiset_fault_equals_clean": sorted(a for p in ft for a in p["amounts"]) == sorted(a for p in ct for a in p["amounts"]),
            "amount_types_fault": sorted({t for p in ft for t in p["amount_types"]}),
            "amount_types_clean": sorted({t for p in ct for t in p["amount_types"]}),
            "total_types_fault": sorted({t for p in ft for t in p["total_types"]}),
            "total_types_clean": sorted({t for p in ct for t in p["total_types"]}),
            "status_pairs_identical": sorted({tuple(x) for p in ft for x in p["status_pairs"]}) == sorted({tuple(x) for p in ct for x in p["status_pairs"]}),
            "max_step_gap_s_fault_range": rng("max_step_gap_s", ft),
            "max_step_gap_s_clean_range": rng("max_step_gap_s", ct),
            "answer_none_fault": sum(1 for p in ft if p["answer"] is None),
            "answer_none_clean": sum(1 for p in ct if p["answer"] is None),
            "answer_types_fault": sorted({p["answer_type"] for p in ft}),
            "answer_types_clean": sorted({p["answer_type"] for p in ct}),
        }
    results["challenge_pass"] = challenge
    with open(os.path.join(HERE, "batch2_results.json"), "w") as f:
        json.dump(results, f, indent=1)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    main()
