"""H5 S-OTEL contrast: re-express deposited S-FW traces under the frozen
S-OTEL-default mapping (H5_PREREGISTRATION_2026-12-17.md SS2-3) and run
the blinded structural auditor (SS4). Deterministic, $0, no provider calls."""
import json, itertools, os
from datetime import datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
AREA = os.path.dirname(ROOT)
SETS = [("pilot", os.path.join(AREA, "pilot")),
        ("batch1", os.path.join(AREA, "h3", "batch1")),
        ("batch2", os.path.join(AREA, "h3", "batch2"))]

def parse_ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))

def reexpress(trace):
    """S-FW blinded trace -> S-OTEL-default span list (frozen mapping SS3)."""
    steps = trace["steps"]
    seen = 0
    spans = []
    prev_ts = parse_ts(steps[0]["created_at"]) if steps else None
    for st in steps:
        ts = parse_ts(st["created_at"])
        msgs = st["values"].get("messages", []) or []
        for m in msgs[seen:]:
            dur_ms = (ts - prev_ts).total_seconds() * 1000.0 if prev_ts else 0.0
            err = (m.get("status") != "ok")
            spans.append({
                "name": f"execute_tool {m.get('name')}",
                "gen_ai.operation.name": "execute_tool",
                "gen_ai.tool.name": m.get("name"),
                "status": "ERROR" if err else "OK",
                **({"error.type": "_OTHER"} if err else {}),
                "duration_ms": round(dur_ms, 3),
            })
        if len(msgs) > seen:
            seen = len(msgs)
        prev_ts = ts
    return spans

def features(spans):
    return {
        "any_error": any(s["status"] == "ERROR" for s in spans),
        "tool_seq": tuple(s["gen_ai.tool.name"] for s in spans),
        "n_spans": len(spans),
        "durations": [s["duration_ms"] for s in spans],
        "total_ms": round(sum(s["duration_ms"] for s in spans), 3),
    }

def try_rules(items):
    """items: list of (is_fault, features). Return (rule, fault_hit, clean_hit) for any exact rule."""
    rules = []
    def check(name, pred):
        fh = sum(1 for f, x in items if f and pred(x))
        ch = sum(1 for f, x in items if not f and pred(x))
        rules.append((name, fh, ch))
        return fh, ch
    check("any_error", lambda x: x["any_error"])
    # tool sequence: fault sequences disjoint from clean?
    fseq = {x["tool_seq"] for f, x in items if f}; cseq = {x["tool_seq"] for f, x in items if not f}
    if fseq.isdisjoint(cseq):
        nf = sum(1 for f, x in items if f); nc = sum(1 for f, x in items if not f)
        rules.append(("tool_seq_disjoint", nf, 0))
    check("n_spans_eq_fault_mode", lambda x: x["n_spans"] == max(set([y['n_spans'] for f2, y in items if f2]), key=[y['n_spans'] for f2, y in items if f2].count))
    # duration thresholds: any single span position-wise max duration, and total
    maxlen = max(len(x["durations"]) for _, x in items)
    for pos in range(maxlen):
        vals = sorted({x["durations"][pos] for _, x in items if len(x["durations"]) > pos})
        for v in vals:
            fh, ch = check(f"dur_pos{pos}_ge_{v}", lambda x, p=pos, v=v: len(x["durations"]) > p and x["durations"][p] >= v)
            if fh and not ch: break
    vals = sorted({x["total_ms"] for _, x in items})
    for v in vals:
        fh, ch = check(f"total_ge_{v}", lambda x, v=v: x["total_ms"] >= v)
        if fh and not ch: break
    return rules

out = {}
for setname, path in SETS:
    traces = {t["blind_id"]: t["trace"] for t in json.load(open(os.path.join(path, "blinded_traces.json")))}
    gt = json.load(open(os.path.join(path, "ground_truth.json")))
    by_class = {}
    reexp = {}
    for ep, g in gt.items():
        spans = reexpress(traces[g["blind_id"]])
        reexp[g["blind_id"]] = spans
        by_class.setdefault(g["class"], []).append((g["is_fault"], features(spans)))
    out[setname] = {}
    for cls, items in sorted(by_class.items()):
        nf = sum(1 for f, _ in items if f); nc = len(items) - nf
        rules = try_rules(items)
        exact = [r for r in rules if r[1] == nf and r[2] == 0 and nf > 0]
        best = max(rules, key=lambda r: (r[1] - r[2]))
        out[setname][cls] = {"n_fault": nf, "n_clean": nc,
                             "exact_rules": exact[:5],
                             "best_rule": best,
                             "separated": bool(exact)}
    with open(os.path.join(ROOT, f"otel_traces_{setname}.json"), "w") as fh:
        json.dump(reexp, fh, indent=1)
    print(setname, json.dumps(out[setname], default=str))
with open(os.path.join(ROOT, "h5_audit_results.json"), "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print("WROTE h5_audit_results.json + otel_traces_*.json")
