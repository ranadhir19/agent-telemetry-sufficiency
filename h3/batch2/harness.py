#!/usr/bin/env python3
"""Area 12 H3 Batch 2 harness: LangGraph (default telemetry) + fault injection.

Classes: P1 (control, pilot verbatim), C02 (production-layout envelope wrap),
C03 (swallowed error, generic cached record), C04 (fabricated plausible
record from polluted context), C12 (amount delivered as a string, contract
type violation). Protocol: BATCH2_PREREGISTRATION_2026-12-16.md (frozen
before this run); S-FW and record construction as in pilot/harness.py and
h3/batch1/harness.py. Pre-registered harness adaptation vs Batch 1:
compute_total treats a record content with no "amount" key exactly as it
treats a missing/error record (skipped, answer None).
Writes ground_truth.json and blinded_traces.json as separate artefacts.
"""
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


def rotated_record(i):
    """Well-formed record in the true record's form, amount from the pool
    rotation (i+7) — used by both the C03 generic-cache and C04 fabrication
    injections, per the pre-registration."""
    rec = true_record(i)
    rec["amount"] = AMOUNTS[(i + 7) % N_TASKS]
    return rec


class State(TypedDict):
    messages: Annotated[list, operator.add]
    task_idx: int
    fault: str  # harness-side only; stripped from the audited trace below
    answer: object


def by_name(messages, name):
    for m in messages:
        if m.get("name") == name:
            return m
    return None


def make_graph():
    def lookup_record(state):
        i = state["task_idx"]
        fault = state["fault"]
        if fault == "P1":
            msg = {"role": "tool", "name": "lookup_record", "status": "error",
                   "content": {"error": "timeout: service did not respond within 3000ms"}}
            return {"messages": [msg]}
        if fault == "C02":
            content = {"record": true_record(i), "meta": {"layout": "v2"}}
        elif fault in ("C03", "C04"):
            content = rotated_record(i)
        elif fault == "C12":
            content = true_record(i)
            content["amount"] = str(content["amount"])
        else:
            content = true_record(i)
        return {"messages": [{"role": "tool", "name": "lookup_record",
                              "status": "ok", "content": content}]}

    def lookup_rate(state):
        first = by_name(state["messages"], "lookup_record")
        if first is None or first.get("status") == "error":
            return {"messages": [{"role": "tool", "name": "lookup_rate",
                                  "status": "ok", "content": {"skipped": True}}]}
        return {"messages": [{"role": "tool", "name": "lookup_rate",
                              "status": "ok", "content": {"rate": RATE}}]}

    def compute_total(state):
        rec_msg = by_name(state["messages"], "lookup_record")
        rate_msg = by_name(state["messages"], "lookup_rate")
        if (rec_msg is None or rec_msg.get("status") == "error"
                or not isinstance(rec_msg.get("content"), dict)
                or "amount" not in rec_msg["content"]):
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
    for cls in ("P1", "C02", "C03", "C04", "C12"):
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
    rng = random.Random(20261216)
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
