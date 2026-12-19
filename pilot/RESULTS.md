# Pilot Results — Area 12, H1 + H2 (Stage 5, first rungs)

**Run:** 2026-11-23 ET (2026-11-24 UTC), on Ranadhir Ghosh's packet approval of 2026-11-23 20:00 ET. **Spend: $0** (local execution only; no provider calls; no 429 encountered). Protocol: `PREREGISTRATION.md`, frozen before any result. Artefacts: `harness.py`, `auditor.py`, `score.py`, `blinded_traces.json`, `blinded_verdicts.json`, `ground_truth.json`, `pilot_results.json`, `run_log.json`.

## H1 — Catalogue: CONFIRMED

12 crosswalked fault classes (≥8 required), 112 catalogued instances (≥100 required), every class with ≥5 instances or a reproducible injection procedure (C02 and C04 carry 4 counted Wu instances each plus a specified injection procedure, per inclusion rule (ii)). Grounding: Wu arXiv:2606.14589 Table 1 counts (28 manifestations) and Zhou et al. arXiv:2610.15459 execution pools (84 counted executions, 12 per A-layer class), both read in full text 2026-11-23. Detail: `../catalogue/README.md`, `../catalogue/classes.csv`, `../catalogue/catalogue.csv`. K2 does not fire (grounding in ≥2 public taxonomies re-confirmed at construction).

## H2 — Pilot determinability audit

**Framework / record (S-FW):** LangGraph 1.0.2 (langchain-core 1.8.4), local, default telemetry untouched (no LangSmith, no custom instrumentation, no opt-ins). Deterministic scripted 3-tool agent over executable tasks; 30 paired fault/clean episodes per class, 180 episodes total.

**Blinding as enforced:** harness and auditor are separate processes; the auditor opens only `blinded_traces.json` (shuffled, blind IDs, labels stripped) and has no code path to `ground_truth.json`; verdicts were written and hashed before `score.py` joined them to ground truth. Auditor rules were frozen in the pre-registration (R-ERR / R-OK over S-FW fields only, per single episode).

**Blinded re-derivation results (episode accuracy, fault + clean, 60 episodes per class):**

| Class | Accuracy | Fault recalled | Clean recalled | Verdict |
|---|---|---|---|---|
| P1 explicit tool error (positive control) | **100%** (60/60) | 30/30 | 30/30 | **Determinable** — control passes the ≥95% bar; protocol valid |
| P2 plausible-wrong-value corruption | **50.0%** (30/60) | 0/30 | 30/30 | **Indeterminable from S-FW** (see challenge pass) |
| P3 partial-content loss | **50.0%** (30/60) | 0/30 | 30/30 | **Determinable-with-addition** (see challenge pass) |

**Challenge pass (packet §3.3 step 4 — actively searching S-FW for any separating field combination, `pilot_results.json`):**

- **P2 — absence argument SURVIVES.** Fault and clean populations are identical on every emitted-field comparison run: record key-sets identical, status pairs identical, step counts identical, and the fault amount multiset is exactly a rotation of the clean amount pool (corrupted values are genuine values of other tasks). The only thing that distinguishes a fault episode is the relation between the recorded amount and the task's true record — and the true record is not in the trace. **Deciding field: an independent content-grounding / ground-truth channel — an expensive addition** (value must come from outside the run). No function over S-FW fields separates the populations above chance.
- **P3 — absence argument DOES NOT fully survive; re-coded per the frozen coding rule.** The record key-set *does* differ deterministically: fault records never carry `currency`/`evidence`, clean records always do. But turning that difference into a fault verdict requires knowing those fields were *required* — the tool-output expected-field contract — which S-FW does not record (optional fields `region`/`note` are legitimately absent in clean traces, so absence-as-such is not a fault signature in the record). **Verdict: determinable-with-addition; deciding field = the expected-field contract; cheap** (the contract exists inside the run, in the tool definition; only its recording in the trace is missing). This matches the packet's pre-registered prediction for P3 and is a coding-rule application, not a threshold change.

**H2 verdict: CONFIRMED.** ≥1 non-control class (P2) is indeterminable from the standard record at chance-band blinded separation (50.0%, within 50% ± 10, on 30 paired instances) with a schema-level absence argument surviving the challenge pass, on a protocol-valid run (positive control at 100%).

## K1 / kill movement

- **K1 does not fire.** Pilot-form determinable coverage: counting determinable-with-addition as *not covered* by the standard record (packet §1.4), the standard record determinably covers 1 of the 3 pilot classes (P1) — 33% of pilot episodes, far below the ≥95% coverage that would fire K1. Full-catalogue K1 adjudication remains H3's estimand and is **not** decided by this pilot; nothing here is generalised beyond the 3 pilot classes.
- K2: does not fire (H1 construction passed). K3: no new collision found in this run's work; remains armed, re-check at next stage entry.
- H3, H4, H5 not yet tested. H4's register already has its first two entries from this pilot: P2 → ground-truth/content-grounding channel (expensive); P3 → expected-field contract (cheap).

## Invalidated run (loop-rule record)

Run 1 was invalidated for a **harness fault** discovered by the challenge-pass inspection: clean episodes shared one checkpointer thread_id across classes, accumulating 5/10/15-step checkpoint histories. No fault content leaked into clean traces and accuracies were identical, but the traces were not single-episode records. Run 1 artefacts are preserved in `invalid_run1/`; the harness was fixed (one thread per episode) and the full blinded sequence re-run once. Run 2's challenge pass confirms step counts identical across populations. This is the one permitted re-run category (harness fault, logged) — no verdict was re-run to escape it.

## What remains

- H3: full-catalogue audit over all 12 classes (the K1-deciding rung), with severity weights frozen at Stage 7 before results.
- H4: complete the missing-field register (2 of the eventual entries drafted above).
- H5: schema contrast — re-express episodes under the pinned OpenTelemetry GenAI schema (content-off) and re-audit. Not part of this first-rung run.
- S-OTEL re-expression of the pilot episodes was specified in packet §3.2 as part of the pilot design; it is carried into H5's rung rather than duplicated here, and is recorded as outstanding, not done.
