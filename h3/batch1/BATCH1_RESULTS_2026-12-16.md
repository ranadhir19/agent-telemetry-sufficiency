# H3 Batch 1 Results — Area 12 (Stage 5, H3 rung, first Mode A batch)

**Run:** 2026-12-16 ET, under `BATCH1_PREREGISTRATION_2026-12-16.md`
(SHA-256 febd583c…), frozen before any Batch 1 result, and the H3 freeze
(`../H3_FREEZE_2026-12-16.md`, SHA-256 bb2937c0…). **Spend: $0** (local
execution only; LangGraph 1.0.2 / langchain-core 1.8.4 — the pilot's exact
pins, installed into a scratch venv this run because the pilot environment
no longer exists on this host; no provider calls; no 429). Artefacts in
this directory: `harness.py`, `auditor.py`, `score.py`, `ground_truth.json`,
`blinded_traces.json`, `blinded_verdicts.json`, `batch1_results.json`,
`run_hashes_pre.txt`, `run_log.json`.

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
| C06 timeliness | 50.0% (0/30 fault recalled) | ONLY separation: max inter-step checkpoint gap — fault [3.201, 3.298] s vs clean [0.002, 0.074] s, disjoint; key-sets, amounts (multiset equal), statuses, step counts identical | **Determinable-with-addition** — deciding field: the deadline/SLA configuration (the 3.0 s deadline is held by the harness and never emitted); **cheap** (the value exists inside the run at fault time; only its recording is missing) |
| C07 non-delivery | 50.0% (0/30 fault recalled) | record messages per episode: fault 0 in 30/30, clean 1 in 30/30; the step's writes metadata names `lookup_record` while no record message follows — a rule over S-FW fields alone, constants from the workflow structure | **Determinable** |
| C10 multiplicity | 50.0% (0/30 fault recalled) | duplicate identical record message: 30/30 fault episodes, 0/30 clean; all other fields identical | **Determinable** |
| C11 stale replay | 50.0% (0/30 fault recalled) | NO separation on any examined field: key-sets identical, amount multiset exactly the clean pool rotated, status pairs identical, step counts identical, timestamp gaps overlapping, answers present in both populations | **Indeterminable from S-FW** — schema-absence argument: the delivered record carries no sequence/freshness stamp, and the trace holds nothing against which staleness could be checked. Deciding field: a message sequence/freshness (version) stamp; **cheap** (it exists at the producer at send time; only recording is missing) |

All four class outcomes match their pre-registered predictions (§3 of the
pre-registration); the predictions were recorded before the run and the
challenge pass was free to contradict them.

## What this batch does and does not decide

- **No H3 share is computed.** Per the freeze, the instance-weighted and
  severity-weighted shares require all Mode A classes plus the Mode B
  coding. Standing after Batch 1: Mode A verdicts on record for C06
  (with-addition), C07 (determinable), C10 (determinable), C11
  (indeterminable), plus the carried-over pilot verdicts C08
  (indeterminable) and C09 (determinable-with-addition). Remaining:
  Batch 2 (C02, C03, C04, C12) and Mode B documentary coding (C01, C05).
  K1 is therefore not adjudicated by this batch.
- **H4 register gains two entries:** C06 → deadline/SLA configuration
  (cheap); C11 → sequence/freshness stamp (cheap). C07 and C10 are
  determinable and take no register entry.
- Blinding discipline held as frozen: the auditor process opened only
  `blinded_traces.json`; verdicts were written and hashed
  (`run_hashes_pre.txt`) before `score.py` joined them to ground truth.
