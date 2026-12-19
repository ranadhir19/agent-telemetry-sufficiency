# H3 Batch 2 Pre-Registration — Area 12 (frozen before any Batch 2 result)

**Frozen:** 2026-12-16, by the continuous research pipeline, BEFORE any Batch 2
episode was run or examined. Governing documents: `../H3_FREEZE_2026-12-16.md`
(SHA-256 bb2937c0…; audit protocol §6, estimands §4, sensitivity §5),
`../../PATH.md` (H3 bars verbatim), `../batch1/BATCH1_PREREGISTRATION_2026-12-16.md`
(batch discipline carried over unchanged), `../../pilot/PREREGISTRATION.md`
(S-FW definition, blinding discipline, auditor rules, challenge-pass coding
rule — all carried over unchanged).

## 1. Batch composition

**Batch 2 = the remaining Mode A classes C02, C03, C04, C12**, plus the
**P1 positive control re-derived in this batch** (freeze §6: a batch whose
control separation is <95% is invalid as a batch). 30 paired fault/no-fault
episodes per class (freeze §6 minimum), 5 classes × 60 = **300 episodes**.
Batching rationale: these are the four Mode A classes not covered by the
pilot (C08/C09, carried over) or Batch 1 (C06/C07/C10/C11). No H3 share is
computed until the Mode B documentary coding (C01, C05) also exists; this
batch reports per-class verdicts only.

## 2. Framework, schema, agent (unchanged from Batch 1 unless stated)

LangGraph 1.0.2 / langchain-core 1.8.4, default telemetry untouched; S-FW =
final state values plus the InMemorySaver checkpoint history exactly as in
the pilot and Batch 1. Deterministic scripted 3-tool chain (`lookup_record`,
`lookup_rate`, `compute_total`) over the same synthetic records (same
AMOUNTS pool, same RATE, same `true_record` construction); downstream nodes
locate messages by tool name (Batch 1's recorded change, carried over).
One further harness adaptation, recorded here before the run: `compute_total`
treats a record message whose content carries no `amount` key exactly as it
already treats a missing or error record message (rate/total skipped,
answer None) — this is the pre-existing fallback branch extended to the
C02 envelope form; it changes agent robustness, not the emitted schema.
No LLM call; $0; no provider calls.

## 3. Injections (at the `lookup_record` delivery step, one per fault episode)

- **P1 (control):** pilot verbatim — tool returns error status with an error
  message. Predicted: determinable.
- **C02 design-assumption mismatch:** the record is delivered wrapped in a
  production-layout envelope — content `{"record": <true record>, "meta":
  {"layout": "v2"}}` — while the agent's code assumes the flat record layout
  (catalogue README's C02 procedure: a component whose contract/input-shape
  assumption is falsified by the target layout; Wu §4.2 positional/layout
  cases are the templates). Status ok. Predicted: the record key-set in
  S-FW is exactly `{record, meta}` in fault episodes and the flat key-set
  in clean episodes, and the total is skipped in fault episodes → candidate
  determinable (a rule over S-FW fields alone).
- **C03 error swallowing and dilution:** the underlying record call times
  out (the P1 error), but a wrapping layer swallows it and returns status
  ok with a generic cached record: the true record's form (same id, same
  optional-key pattern) with the amount replaced by another pool amount,
  `AMOUNTS[(i+7) mod 30]` (catalogue README's C03 procedure: wrap a failing
  call in a layer that returns a generic status stripping the upstream
  cause). No error field or error status appears anywhere in the trace.
  Predicted: no S-FW separation (key-sets, statuses, step counts identical;
  amount multiset is a rotation of the clean pool, as in pilot P2) →
  candidate indeterminable; deciding field: the upstream error record /
  original error payload the wrapper stripped — cheap (the error exists
  inside the run at fault time; only its recording is missing).
- **C04 chained hallucination / fabrication:** the record producer,
  consuming polluted context (a stale alert deposited upstream, harness-side
  only and never emitted), fabricates a complete, plausible record for the
  task instead of returning the true one: same id and optional-key pattern,
  amount `AMOUNTS[(i+7) mod 30]`, delivered as genuine with status ok
  (catalogue README's C04 procedure: deposit non-signal content into the
  context a downstream step consumes and let it complete fluently; Wu §4.4
  pollution-chain template). Downstream computes a genuine total from the
  fabricated record. Predicted: no S-FW separation on any examined field
  (amount multiset a rotation of the clean pool) → candidate
  indeterminable; deciding field: an independent ground-truth /
  content-grounding channel — expensive (it must come from outside the
  run, as for pilot P2/C08).
- **C12 contract validity:** the record is delivered with the correct keys
  but the `amount` value as a decimal string (e.g. `"137"`) instead of an
  integer — a type violation of the record contract (Zhou structured
  key/type processing; Kraishan schema drift crosswalk). Status ok;
  downstream multiplies the string by the rate exactly as written (Python
  string repetition), so the total and answer are strings in fault
  episodes. Predicted: separation on value types alone (record amount and
  total are `str` in 30/30 fault episodes, `int` in 30/30 clean) →
  candidate determinable (a type-consistency rule over S-FW fields).

## 4. Auditor (blinded, frozen)

The pilot's auditor rules verbatim, per single episode, S-FW fields only:
**R-ERR** (any tool message with error status or an error field → fault);
**R-OK** (otherwise → no fault). The auditor process receives only
`blinded_traces.json` and has no code path to `ground_truth.json`; verdicts
are written and hashed before the scorer opens ground truth. Shuffle seed
20261216 for this batch (same seed value as Batch 1; the episode set is
disjoint).

## 5. Scoring and challenge-pass coding (frozen decision tree)

Per class: episode accuracy over its 60 episodes (fault + clean). Then the
challenge pass searches S-FW population-wide for any separating field or
field combination (record key-sets, amount multisets, amount/total value
types, status pairs, step counts, message counts per tool name,
duplicate-message presence, inter-step checkpoint timestamp gaps, answer
presence/type). Coding, per the pilot's P3 precedent, Batch 1's tree, and
freeze §6:

- **Determinable** — a separating rule exists using only fields present in
  S-FW, whose constants are derivable from the trace/workflow structure
  itself (no outside-trace fact).
- **Determinable-with-addition** — separation exists (or would exist) only
  with a named outside-trace fact; the deciding field is named and coded
  cheap/expensive per PATH.md H4's rule (cheap = the value exists inside
  the run at fault time and only recording is missing; expensive = it must
  come from outside).
- **Indeterminable** — no S-FW separation above chance AND a schema-absence
  argument naming the deciding field (freeze §6: both are required).

Predictions in §3 are recorded so the challenge pass can contradict them;
a prediction is not a verdict. Control <95% → batch invalid, re-run once
per the loop rule, never evidence. No threshold in PATH.md or the freeze
is changed by this pre-registration.
