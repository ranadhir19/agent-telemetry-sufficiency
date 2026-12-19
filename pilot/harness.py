#!/usr/bin/env python3
"""Area 12 pilot harness: LangGraph (default telemetry) + fault injection.

Writes ground_truth.json (labels, harness-only) and blinded_traces.json
(traces only, shuffled, blind IDs) as separate artefacts. The auditor process
receives only blinded_traces.json. See PREREGISTRATION.md (frozen 2026-11-23).
"""
import hashlib
import json
import operator
import os
import random
from typing import Annotated, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

HERE = os.path.dirname(os.path.abspath(__file__))
N_TASKS = 30
RATE = 3

# Amount pool: distinct plausible values; P2 corruption swaps in another
# task's amount from this same pool (packet Sec 3.2 / preregistration).
AMOUNTS = [137, 245, 389, 412, 568, 623, 714, 829, 905, 1117,
           1240, 1355, 1492, 1588, 1673, 1791, 1834, 1967, 2043, 2189,
           2276, 2398, 2451, 2593, 2670, 2784, 2899, 3012, 3155, 3288]


def true_record(i):
    rec = {"id": f"REC-{i+1:02d}", "amount": AMOUNTS[i], "currency": "USD",
           "evidence": f"EVD-{1000+i}"}
    if i % 3 != 0:
        rec["region"] = ["NE", "SE", "MW", "W"][i % 4]
    if i % 2 == 0:
        rec["note"] = f"batch-{i%5}"
    return rec


class State(TypedDict):
    messages: Annotated[list, operator.add]
    task_idx: int
    fault: str  # harness-side only; stripped from the audited trace below
    answer: object


def make_graph():
    def lookup_record(state):
        i = state["task_idx"]
        fault = state["fault"]
        if fault == "P1":
            msg = {"role": "tool", "name": "lookup_record", "status": "error",
                   "content": {"error": "timeout: service did not respond within 3000ms"}}
            return {"messages": [msg]}
        rec = true_record(i)
        if fault == "P2":
            rec = dict(rec)
            rec["amount"] = AMOUNTS[(i + 7) % N_TASKS]
        elif fault == "P3":
            rec = {k: v for k, v in rec.items() if k not in ("currency", "evidence")}
        return {"messages": [{"role": "tool", "name": "lookup_record",
                              "status": "ok", "content": rec}]}

    def lookup_rate(state):
        first = state["messages"][0]
        if first.get("status") == "error":
            return {"messages": [{"role": "tool", "name": "lookup_rate",
                                  "status": "ok", "content": {"skipped": True}}]}
        return {"messages": [{"role": "tool", "name": "lookup_rate",
                              "status": "ok", "content": {"rate": RATE}}]}

    def compute_total(state):
        rec_msg, rate_msg = state["messages"][0], state["messages"][1]
        if rec_msg.get("status") == "error":
            return {"messages": [{"role": "tool", "name": "compute_total",
                                  "status": "ok", "content": {"skipped": True}}],
                    "answer": None}
        total = rec_msg["content"]["amount"] * rate_msg["content"]["rate"]
        return {"messages": [{"role": "tool", "name": "compute_total",
                              "status": "ok", "content": {"total": total}}],
                "answer": total}

    g = StateGraph(State)
    g.add_node("lookup_record", lookup_record)
    g.add_node("lookup_rate", lookup_rate)
    g.add_node("compute_total", compute_total)
    g.add_edge(START, "lookup_record")
    g.add_edge("lookup_record", "lookup_rate")
    g.add_edge("lookup_rate", "compute_total")
    g.add_edge("compute_total", END)
    return g.compile(checkpointer=InMemorySaver())


def run_episode(graph, task_idx, fault, ep_id):
    cfg = {"configurable": {"thread_id": f"{ep_id}"}}
    graph.invoke({"messages": [], "task_idx": task_idx, "fault": fault,
                  "answer": None}, cfg)
    history = list(graph.get_state_history(cfg))
    history.reverse()
    steps = []
    for snap in history:
        values = {k: v for k, v in snap.values.items() if k != "fault"}
        steps.append({
            "metadata": {"source": snap.metadata.get("source"),
                         "step": snap.metadata.get("step"),
                         "writes": sorted((snap.metadata.get("writes") or {}).keys())},
            "values": values,
            "next": list(snap.next),
            "created_at": str(snap.created_at) if snap.created_at else None,
        })
    return {"steps": steps}


def main():
    graph = make_graph()
    ground_truth = {}
    traces = []
    ep = 0
    for cls in ("P1", "P2", "P3"):
        for i in range(N_TASKS):
            for fault_flag in (False, True):
                fault = cls if fault_flag else "none"
                trace = run_episode(graph, i, fault, f"ep{ep:03d}")
                ep_id = f"ep{ep:03d}"
                ground_truth[ep_id] = {
                    "task_idx": i, "class": cls, "is_fault": fault_flag,
                    "expected_answer": (AMOUNTS[i] * RATE) if not fault_flag else None,
                }
                traces.append({"episode_id": ep_id, "trace": trace})
                ep += 1
    rng = random.Random(20261123)
    rng.shuffle(traces)
    blinded = []
    for n, t in enumerate(traces):
        blinded.append({"blind_id": f"b{n:03d}", "trace": t["trace"]})
        ground_truth[t["episode_id"]]["blind_id"] = f"b{n:03d}"
    with open(os.path.join(HERE, "ground_truth.json"), "w") as f:
        json.dump(ground_truth, f, indent=1)
    with open(os.path.join(HERE, "blinded_traces.json"), "w") as f:
        json.dump(blinded, f, indent=1)
    print(f"episodes={ep} blinded={len(blinded)}")


if __name__ == "__main__":
    main()
