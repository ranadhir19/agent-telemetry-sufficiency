#!/usr/bin/env python3
"""Blinded trace-only auditor for H3 Batch 2 (pilot rules verbatim).

Input: blinded_traces.json ONLY. No code path opens ground_truth.json.
  R-ERR: any tool message with error status/content -> fault
  R-OK : otherwise -> no fault
Output: blinded_verdicts.json
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def verdict_for(trace):
    for step in trace["steps"]:
        for msg in step["values"].get("messages", []):
            if msg.get("status") == "error":
                return "fault", "R-ERR: tool message carries error status"
            content = msg.get("content")
            if isinstance(content, dict) and "error" in content:
                return "fault", "R-ERR: tool message content carries an error field"
    return "no_fault", "R-OK: no error field in any emitted tool message; no other S-FW field carries a fault distinction for ok-status episodes under the frozen auditor rules (see BATCH2_PREREGISTRATION)"


def main():
    with open(os.path.join(HERE, "blinded_traces.json")) as f:
        blinded = json.load(f)
    out = []
    for item in blinded:
        v, why = verdict_for(item["trace"])
        out.append({"blind_id": item["blind_id"], "verdict": v, "derivation": why})
    with open(os.path.join(HERE, "blinded_verdicts.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(f"verdicts={len(out)} fault={sum(1 for o in out if o['verdict']=='fault')}")


if __name__ == "__main__":
    main()
