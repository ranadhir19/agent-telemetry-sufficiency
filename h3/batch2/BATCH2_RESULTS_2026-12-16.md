# H3 Batch 2 Results — Area 12 (Stage 5, H3 rung, second Mode A batch)

**Run:** 2026-12-16 ET, under `BATCH2_PREREGISTRATION_2026-12-16.md`
(SHA-256 9311a83c…), frozen before any Batch 2 result, and the H3 freeze
(`../H3_FREEZE_2026-12-16.md`, SHA-256 bb2937c0…). **Spend: $0** (local
execution only; LangGraph 1.0.2 / langchain-core 1.8.4 — the pilot's exact
pins, in the scratch venv created for Batch 1; no provider calls; no 429).
Artefacts in this directory: `harness.py`, `auditor.py`, `score.py`,
`ground_truth.json`, `blinded_traces.json`, `blinded_verdicts.json`,
`batch2_results.json`, `run_hashes_pre.txt`, `run_log.json`.

## Batch validity

**P1 positive control re-derived in this batch: 100% (60/60)** — above the
freeze's ≥95% per-batch bar. The batch is valid; no re-run was needed or
performed.

## Per-class verdicts (blinded accuracy under the frozen R-ERR/R-OK auditor;
final coding from the challenge pass under the pre-registration's frozen
decision tree)

| Class | Blinded accuracy | Challenge-pass evidence | Verdict |
|---|---|---|---|
| P1 explicit error (control) | 100% (30/30 + 30/30) | error status/field present in every fault trace | **Determinable** |
| C02 design-assumption mismatch | 50.0% (0/30 fault recalled) | record key-set is exactly `('meta', 'record')` in 30/30 fault episodes vs the flat record key-sets in 30/30 clean; answer None in 30/30 fault, 0/30 clean; statuses, step counts, message counts identical | **Determinable** — a rule over S-FW fields alone (envelope key-set / missing amount), constants from the workflow structure |
| C03 error swallowing / dilution | 50.0% (0/30 fault recalled) | NO separation on any examined field: record key-sets identical, amount multiset exactly the clean pool (rotation), amount/total types identical, status pairs identical, step and message counts identical, timestamp gaps overlapping, answers present and int in both populations | **Indeterminable from S-FW** — schema-absence argument: the wrapper stripped the upstream error before any S-FW field was written, and the trace holds no record of the original failure. Deciding field: the upstream error record / original error payload; **cheap** (the error exists inside the run at fault time; only its recording is missing) |
| C04 chained hallucination / fabrication | 50.0% (0/30 fault recalled) | NO separation on any examined field: record key-sets identical, amount multiset exactly the clean pool (rotation), amount/total types identical, status pairs identical, step and message counts identical, timestamp gaps overlapping, answers present and int in both populations | **Indeterminable from S-FW** — schema-absence argument: the fabricated record is well-formed and complete in every S-FW field, and the trace holds nothing against which its content could be checked. Deciding field: an independent ground-truth / content-grounding channel; **expensive** (it must come from outside the run, as for pilot P2/C08) |
| C12 contract validity | 50.0% (0/30 fault recalled) | record amount type `str` in 30/30 fault episodes vs `int` in 30/30 clean; total and answer types likewise `str` vs `int`; key-sets, statuses, step counts identical | **Determinable** — a type-consistency rule over S-FW fields alone |

All four class outcomes match their pre-registered predictions (§3 of the
pre-registration); the predictions were recorded before the run and the
challenge pass was free to contradict them.

## What this batch does and does not decide

- **Mode A is now complete.** Verdicts on record for all ten Mode A classes:
  C02 determinable, C03 indeterminable, C04 indeterminable, C06
  determinable-with-addition, C07 determinable, C08 indeterminable (pilot,
  carried over), C09 determinable-with-addition (pilot, carried over),
  C10 determinable, C11 indeterminable, C12 determinable.
- **No H3 share is computed yet.** Per the freeze, the instance-weighted
  and severity-weighted shares require the Mode B documentary coding
  (C01, C05) as well. That coding is the only remaining input; K1 is
  therefore not adjudicated by this batch.
- **H4 register gains two entries:** C03 → upstream error record / original
  error payload (cheap); C04 → independent ground-truth / content-grounding
  channel (expensive). C02 and C12 are determinable and take no register
  entry.
- Blinding discipline held as frozen: the auditor process opened only
  `blinded_traces.json`; verdicts were written and hashed
  (`run_hashes_pre.txt`: blinded_verdicts.json SHA-256 b41a5b3b…)
  before `score.py` joined them to ground truth.
