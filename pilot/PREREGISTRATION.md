# Pilot Pre-Registration — Area 12, H2 (frozen before any pilot result)

**Frozen:** 2026-11-23, before the pilot harness was run. Thresholds below are copied from `../PATH.md` and `../RESEARCH_PACKET.md` §3.2–3.3 and are **not** edited after results are seen.

## Framework and schema (S-FW)

- Framework: **LangGraph** (version pinned in `pilot/run_log.json` at run time from the installed distribution), run locally, **default telemetry untouched**: no LangSmith tracing key, no custom instrumentation, no debug flags, no content-capture opt-ins.
- S-FW (the audited record) = exactly what LangGraph emits by default to the caller for one episode: the final state values plus the checkpoint history from the default in-memory checkpointer — per-step: step index, checkpoint metadata (`source`, `step`, `writes` keys), channel values (`messages` including tool-call and tool-result messages as stored, `task_id`, `answer`), and checkpoint timestamps. No other field is admitted to the audit.
- Agent policy is deterministic and scripted (no LLM call): the pilot tests the *record*, not a model. Tasks are executable: a 3-tool chain (`lookup_record`, `lookup_rate`, `compute_total`) over synthetic records with a checkable end-state held by the harness. This follows the packet's BFCL-style executable-environment specification (§3.2); model stochasticity would add noise to a determinability question that is about fields, not behaviour.

## Classes injected (one per fault episode, at the `lookup_record` step)

- **P1 — Explicit tool error** (positive control): the tool returns an error status with an error message. Predicted: determinable.
- **P2 — Plausible-wrong-value corruption**: the tool returns status ok with a well-formed record whose `amount` is replaced by an amount drawn from the same value pool as genuine records (a value belonging to another task in the suite). Predicted: indeterminable from S-FW. Predicted deciding field: an independent content-grounding / ground-truth channel (expensive addition).
- **P3 — Partial-content loss**: the tool returns status ok with a well-formed record from which the required fields `currency` and `evidence` are removed. (Optional fields `region`/`note` are present in only some clean records by design, so field absence in general is not a fault signature.) Predicted: determinable-with-addition or indeterminable. Predicted deciding field: the tool-output expected-field contract (cheap if the contract exists inside the run — it does, in the tool definition — and is merely unrecorded in the trace).

## Scale

30 paired episodes per class (1 fault + 1 matched clean episode on the same task, same seed) = 90 pairs, 180 episodes.

## Blinding discipline (enforced in code, recorded in `run_log.json`)

1. The harness writes ground truth (episode label, class, injection details) to `pilot/ground_truth.json`, and writes the auditor's input — traces only, shuffled with a seeded RNG, labels stripped, episode IDs replaced by blind IDs — to `pilot/blinded_traces.json`. The two files are produced by **separate processes**: `harness.py` writes both but the auditor process (`auditor.py`) is given only `blinded_traces.json`; it has no code path that opens `ground_truth.json`.
2. `auditor.py` implements the frozen rules below over S-FW fields only, writes `pilot/blinded_verdicts.json`, and its SHA-256 is recorded. Only after that file exists does `score.py` open both verdicts and ground truth.
3. The human agent running this pilot likewise did not inspect `ground_truth.json` contents before the verdicts file was written (file hashes and timestamps in `run_log.json` evidence the order).

## Frozen auditor rules (S-FW only; per single episode; no cross-episode population learning, no task contract, no ground truth)

- **R-ERR:** if any tool message in the trace carries an error status or error content → verdict *fault*.
- **R-OK:** otherwise → verdict *no fault*, unless the episode is one the auditor flags under R-IND.
- **R-IND:** the auditor may return *indeterminable in principle* for a class (not per-episode cherry-picking) with a written absence argument. For this pilot the auditor's class-level position, frozen here: for ok-status episodes there is no field in S-FW that distinguishes a plausible wrong value from a genuine one, and no field that states which fields a tool result was required to carry; ok-status episodes are therefore returned as *no fault* for scoring (the conservative call — it is the call a trace-only monitor that must decide would be forced toward), with the indeterminable argument recorded per class in the results, not smuggled into per-episode verdicts.

Scoring: episode accuracy per class = correct verdicts / 60 episodes in the class batch (30 fault + 30 clean). *Indeterminable* is not used as a per-episode verdict in this pilot's scoring, so accuracy is a clean fault/no-fault separation measure.

## Decision rules (pre-registered, from PATH.md H2)

- Positive control P1 must be determined at ≥95% episode accuracy, or the protocol is fixed and the pilot re-run **once**; a control failure is never evidence about telemetry.
- **H2 confirmed** iff ≥1 non-control class has (a) blinded separation within the chance band — episode accuracy 50% ± 10 points on ≥30 paired instances — **and** (b) a schema-level absence argument (named deciding field, absent from S-FW) that survives the challenge pass.
- **Challenge pass** (performed after unblinding, recorded in results): for each candidate indeterminable class, actively search S-FW for any field or field combination that could carry the distinction (including payload key-sets, value distributions, step counts, timing, metadata). If a separating function over S-FW fields is found and can be exhibited as a rule, the class is re-coded determinable (or determinable-with-addition if the rule needs a named outside-trace fact such as a required-field contract); the indeterminable verdict does not stand.
- All non-control classes determinable → **H2 falsified**.
- K1 movement: K1 is adjudicated on the pilot ceiling table per the packet (§5) as determinable coverage of *catalogued fault instances*; the pilot covers 3 of 12 catalogue classes, so the pilot can at most move K1's pilot-form estimate for the covered classes — the full-catalogue adjudication remains H3's. The pilot-form computation and its limits are stated in the results file, not silently generalised.
