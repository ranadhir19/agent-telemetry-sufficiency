# H3 Mode B Pre-Registration — Area 12 (documentary coding, C01 + C05)

**Frozen:** 2026-12-17, by the continuous research pipeline, BEFORE any Mode B
verdict was recorded. Governing documents: `../H3_FREEZE_2026-12-16.md`
(SHA-256 bb2937c0…; §6 Mode B: classes grounded only in postmortem instances
with no injection procedure in the catalogue — C01, C05 — argued from the
schema plus the postmortem trace forms; a Mode B verdict counts in both
shares but is flagged, and a sensitivity share excluding Mode B classes is
reported alongside), `../../PATH.md` (H3 bars verbatim: instance-weighted
not-covered share ≥15% confirms H3 weak form; ≤5% fires K1; strong headline
additionally requires severity-weighted share ≥50% under the freeze §3
weights AND the §5 floor/ceiling bounds), `../../pilot/PREREGISTRATION.md`
(S-FW definition).

## 1. Unit and evidence

- Audit unit: class × S-FW (LangGraph 1.0.2 default telemetry: final state
  values plus InMemorySaver checkpoint history), as frozen.
- Evidence: (i) the S-FW schema as exercised in the pilot and H3 Batches
  1–2; (ii) the postmortem trace forms in Wu arXiv:2606.14589 §4.1 (Class A
  → C01) and §4.5 (Class E → C05), re-read in full text 2026-12-17
  (arXiv HTML v1): C01 sub-forms — bash 3.2 ERR-trap non-propagation
  disarming a watchdog, BSD awk UTF-8 abort killing the monitoring script,
  missing GNU timeout turning a wrapper into "tool unavailable", CJK
  punctuation parsing, a messaging client folding long messages at ~4,000
  chars; class signature "green dev, silent prod". C05 sub-forms — a fully
  implemented, registry-declared job that never ran because its crontab
  line was a human memory item (absence produced no log); a reserved-file
  incident; forensic collectors (lsof, ACL, snapshot) silently
  sandbox-denied, returning empty output recorded as "normal/empty" over a
  60-day EPERM backup failure.
- Instance counts (catalogue, verified 2026-12-17): C01 = 7, C05 = 8;
  catalogue total 112.

## 2. Coding discipline (frozen decision tree, as Batches 1–2)

- **Determinable** — a separating rule exists using only S-FW fields,
  constants derivable from the trace/workflow structure itself.
- **Determinable-with-addition** — separation exists (or would exist) only
  with a named outside-trace fact; deciding field named; cheap/expensive
  per PATH.md H4's rule (cheap = the value exists inside the run/system at
  fault time, only recording is missing; expensive = it must come from
  outside the run).
- **Indeterminable** — no S-FW separation AND a schema-absence argument
  naming the deciding field. For Mode B, the freeze substitutes the
  postmortem trace forms for Mode A's blinded-audit evidence.
- Not-covered (packet §1.4, for the H3 shares) = indeterminable +
  determinable-with-addition.
- A second, independent blinded coding pass is run in parallel (coder
  given the class forms and categories only, not this file's hypotheses);
  disagreements are reported as a coding-reliability limit, not averaged
  away (freeze §6).

## 3. Coding hypotheses (recorded so the coding can contradict them)

- **C01:** candidate determinable-with-addition — S-FW carries no
  platform/host descriptor, so a trace whose logic ran correctly under a
  defeating environment is field-identical to a clean trace; the deciding
  field is a per-run runtime-environment descriptor (OS, shell + version,
  userland, sandbox entitlements) joined to the environment the code
  assumes. Caveat recorded in advance: the messaging-client folding
  sub-form acts downstream of the run and may remain uncovered even with
  that addition.
- **C05:** candidate determinable-with-addition — the omission sub-form
  produces no run and therefore no S-FW record at all (a trace-only audit
  cannot cover an absent trace); the deciding field is the
  declared-execution registry (declared jobs/schedules) joined to observed
  execution records — the convergence record Wu's own fix constructs. The
  forensic sub-form's deciding field is the collector stderr /
  sandbox-denial tag.

## 4. What is computed after coding

Per the freeze: instance-weighted not-covered share over all 112
instances; severity-weighted share under §3 weights; §5 floor/ceiling
sensitivity (SIGNAL-MISSING classes at 1.000 / 1.762); Mode-B-excluded
sensitivity share; attested-only severity variant (descriptive only).
Then H3 and K1 are adjudicated against PATH.md's frozen bars. No
threshold is changed by this pre-registration. Spend $0; no model calls
(G4: no role filled by this coding).
