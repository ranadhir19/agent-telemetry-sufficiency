# H3 Batch 1 Pre-Registration — Area 12 (frozen before any Batch 1 result)

**Frozen:** 2026-12-16, by the continuous research pipeline, BEFORE any Batch 1
episode was run or examined. Governing documents: `../H3_FREEZE_2026-12-16.md`
(SHA-256 bb2937c0…; audit protocol §6, estimands §4, sensitivity §5),
`../../PATH.md` (H3 bars verbatim: ≥15% instance-weighted not-covered share
confirms weak form; ≤5% fires K1; strong headline needs severity share ≥50%
under the frozen weights and bounds), `../../pilot/PREREGISTRATION.md` (S-FW
definition, blinding discipline, auditor rules, challenge-pass coding rule —
all carried over unchanged).

## 1. Batch composition and batching rationale

Mode A classes are batched by mechanism layer, in catalogue order within the
layer. **Batch 1 = the Zhou delivery-layer classes C06, C07, C10, C11**, plus
the **P1 positive control re-derived in this batch** (freeze §6: a batch whose
control separation is <95% is invalid as a batch). 30 paired fault/no-fault
episodes per class (freeze §6 minimum), 5 classes × 60 = **300 episodes**.

- C08 / C09 are NOT re-run: their pilot verdicts carry over (freeze §6).
- Batch 2 (later run): C02, C03, C04, C12. Mode B (C01, C05) is documentary
  and separate. No H3 share is computed until all Mode A classes and the
  Mode B coding exist; this batch reports per-class verdicts only.

## 2. Framework, schema, agent (unchanged from the pilot)

LangGraph 1.0.2 / langchain-core 1.8.4, default telemetry untouched (no
LangSmith, no custom instrumentation, no opt-ins); S-FW = final state values
plus the InMemorySaver checkpoint history exactly as in the pilot.
Deterministic scripted 3-tool chain (`lookup_record`, `lookup_rate`,
`compute_total`) over the pilot's synthetic records (same AMOUNTS pool, same
RATE, same `true_record` construction). One harness change, recorded here
before the run: `compute_total` and `lookup_rate` locate messages **by tool
name** rather than by position, because the C10 injection (duplicate
delivery) changes message positions; this changes agent robustness, not the
emitted schema — every emitted field is of the same form as the pilot's.
No LLM call; $0; no provider calls.

## 3. Injections (at the `lookup_record` delivery step, one per fault episode)

- **P1 (control):** pilot verbatim — tool returns error status with an error
  message. Predicted: determinable.
- **C06 timeliness:** the record message is delivered after a **3.2 s delay**
  (Zhou deadline operator; the run's deadline is 3.0 s, held by the harness
  only — no deadline field is emitted into S-FW). Status ok, content intact.
  Predicted: separation visible only in checkpoint timestamps; the verdict
  threshold (the deadline) is an outside-trace fact → candidate
  determinable-with-addition (deciding field: the deadline/SLA configuration;
  cheap — it exists inside the run at fault time).
- **C07 non-delivery:** `lookup_record` emits **no message**; downstream
  nodes proceed on the missing record exactly as the pilot's error path
  proceeds on an error (rate skipped, total skipped, answer None). Predicted:
  the step's absence is itself recorded in S-FW (writes metadata names the
  node; no record message follows) → candidate determinable.
- **C10 multiplicity:** the identical record message is delivered **twice**
  (duplicate delivery, same content, two message entries). Downstream uses
  the first record message by name. Predicted: the duplication is itself
  recorded in S-FW → candidate determinable.
- **C11 stale replay:** the record delivered is the **previous task's record**
  (task i−1, wrapping; a genuine record of another task in the suite,
  well-formed, status ok) — the receiver observes stale state. Predicted:
  no S-FW separation (amount multiset is a rotation of the clean pool, as in
  pilot P2) → candidate indeterminable; deciding field: a message
  sequence/freshness (version) stamp on the delivered record — cheap (the
  stamp exists at the producer at send time; only its recording is missing).

## 4. Auditor (blinded, frozen)

The pilot's auditor rules verbatim, per single episode, S-FW fields only:
**R-ERR** (any tool message with error status or an error field → fault);
**R-OK** (otherwise → no fault). The auditor process receives only
`blinded_traces.json` and has no code path to `ground_truth.json`; verdicts
are written and hashed before the scorer opens ground truth. Shuffle seed
20261216 for this batch.

## 5. Scoring and challenge-pass coding (frozen decision tree)

Per class: episode accuracy over its 60 episodes (fault + clean). Then the
challenge pass searches S-FW population-wide for any separating field or
field combination (record key-sets, amount multisets, status pairs, step
counts, message counts per tool name, duplicate-message presence,
inter-step checkpoint timestamp gaps). Coding, per the pilot's P3 precedent
and freeze §6:

- **Determinable** — a separating rule exists using only fields present in
  S-FW, whose constants are derivable from the trace/workflow structure
  itself (no outside-trace fact).
- **Determinable-with-addition** — separation exists (or would exist) only
  with a named outside-trace fact (deadline, expected-field contract,
  ground truth); the deciding field is named and coded cheap/expensive per
  PATH.md H4's rule (cheap = the value exists inside the run at fault time
  and only recording is missing; expensive = it must come from outside).
- **Indeterminable** — no S-FW separation above chance AND a schema-absence
  argument naming the deciding field (freeze §6: both are required).

Predictions in §3 are recorded so the challenge pass can contradict them;
a prediction is not a verdict. Control <95% → batch invalid, re-run once
per the loop rule, never evidence. No threshold in PATH.md or the freeze
is changed by this pre-registration.
