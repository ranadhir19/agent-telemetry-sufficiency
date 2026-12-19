# H3 Mode B — Second Coder (independent, blinded) — 2026-12-17

Coder basis: coded independently from the task-supplied class definitions and the
frozen S-FW definition only (H3_FREEZE_2026-12-16.md §6, Mode B = documentary:
argued from the schema plus the postmortem trace forms). No other coder's verdicts
were consulted. $0, no API calls.

## Schema used (S-FW)

S-FW = LangGraph 1.0.2 default telemetry for an agent run: the final state values
plus the InMemorySaver checkpoint history of that run. By stipulation S-FW contains
**no** platform/host descriptor, **no** execution registry (no declared-vs-observed
schedule of jobs), and **no** outside-trace channels (no external process, tool-host,
or downstream-client records). A separating rule for "determinable" may use only
S-FW fields plus constants derivable from the workflow structure.

## Coding convention applied

Each class is coded **at class level**, its documented sub-forms taken together.
"Determinable-with-addition" is used only where a *single named added field* yields
a separating rule for the class as a whole. Where no single added field separates
the class as a whole — the deciding information is an absent layer, heterogeneous
across sub-forms, or counterfactual/external — the verdict is "indeterminable",
supported by the schema-absence argument naming the deciding field(s).

---

## C01 — Environment / platform quirk (Wu Class A)

**Verdict: indeterminable**

### No S-FW separation (indistinguishable pairs)

The fault mechanism operates entirely in the execution environment around the
graph — shell trap semantics, the host's awk implementation and its UTF-8
handling, the host's coreutils inventory, parser handling of CJK punctuation, a
downstream messaging client's message folding. None of these is a state channel,
and none writes a distinguishing value into final state or checkpoint history.
The class signature itself states the consequence: green in dev, silent in prod,
outputs well-formed. Concretely, S-FW-identical fault / no-fault pairs exist:

- *Watchdog pair:* on a bash 3.2 host, (fault) a monitored failure occurs and the
  ERR trap does not propagate, so the watchdog alarm silently never fires;
  (no-fault) no monitored failure occurs and the alarm correctly does not fire.
  The alarm is an outside-trace side-effect; it is not a state value in either
  case. Final state and checkpoint history can be identical.
- *Monitoring pair:* (fault) BSD awk aborts on invalid UTF-8 and the monitoring
  script dies, producing no output; (no-fault) the monitor runs and legitimately
  finds nothing to report. In both, the state carries the same "nothing reported"
  / well-formed output values; the script's death is an external process event
  that S-FW does not record.
- *Wrapper pair:* (fault) `timeout` is absent on macOS and a defensive wrapper
  degrades to "tool unavailable"; the same surface string in state is reachable
  in a no-fault run where a tool is unavailable for an ordinary, non-platform
  reason. The state value records *that* the tool was unavailable, never *why*.

Because the distinguishing variation lives outside every S-FW field while the
in-trace values coincide, no function of final state + checkpoint history (plus
workflow-structure constants) separates fault episodes of this class from
no-fault episodes. The workflow structure can state what the logic *intended*;
it cannot supply what the *environment did*.

### Schema-absence argument / deciding field

The deciding field would be an **execution-environment record**: host platform
identity and implementation versions (OS, shell and version, awk/text-tool
implementation, coreutils/tool inventory, locale/encoding behaviour) together
with the external invocation outcome for the affected tool/shell step, and —
for the message-folding sub-form — the downstream client's rendering behaviour.
S-FW contains no field of this kind at all: no host descriptor field, no tool-
invocation provenance field, no client field. The absence is of an entire layer,
not of one column within an existing record.

### Why not determinable-with-addition

No single added field separates the class as a whole:

- A host fingerprint alone separates *exposure*, not *episodes*: the watchdog
  pair above sits on the same (vulnerable) platform with the same fingerprint
  and the same S-FW trace, differing only in whether an unrecorded external
  triggering event occurred and an unrecorded external side-effect failed.
- The deciding fact differs per sub-form (shell trap semantics; awk
  implementation × input encoding; tool inventory; parser punctuation rules;
  a recipient client's folding threshold), and at least one of them — the
  downstream client's folding behaviour, and the conforming-platform behaviour
  against which "quirk" is defined — is not a value inside the run/system at
  fault time at all; it is an external, partly counterfactual reference.
  Hence there is no one field whose addition (cheap or expensive) yields a
  class-level separating rule.

Cheap/expensive: not applicable — no with-addition verdict is returned for C01.

---

## C05 — Operational omission / forensic blind spot (Wu Class E)

**Verdict: determinable-with-addition — cheap**

### No S-FW separation on S-FW alone

- *Omission sub-form:* a fully implemented, registered job never runs because
  its crontab line — a human memory item — was never written. A run that never
  happens produces no final state and no checkpoint history: there is no S-FW
  record to separate. Absence of a trace is not itself an S-FW value, and it is
  in any case ambiguous — indistinguishable from a job not yet due, a job out
  of scope for the audited thread, or loss of the volatile in-memory saver —
  so no rule over S-FW fields separates "omitted" from "legitimately no run".
- *Forensic sub-form:* collectors (lsof / ACL / snapshot, or a backup) are
  silently sandbox-denied (EPERM) and return empty output, which is recorded in
  state as "normal / empty". That recorded value is byte-identical to the value
  recorded when a collector runs successfully and genuinely finds nothing.
  S-FW stores the returned value, never its provenance or permission status,
  so fault and no-fault traces coincide.

So C05 is **not** determinable from S-FW alone.

### Deciding field (the addition that separates)

A single added field type separates both sub-forms: a **declared-vs-observed
execution/collection status record** — for each expected execution or collection,
the declared (registry) expectation paired with the observed outcome status
(ran / not-run / denied-with-error). This is exactly the convergence-engine
diff Wu describes (declared state vs observed runtime state), reduced to one
record per expected event:

- Omission: registry declares the job; observed status = not-run (no matching
  scheduler/runtime entry) → separated from a legitimately not-due job, whose
  registry entry shows it not yet expected.
- Forensic blind spot: collection entry's observed status = denied (EPERM /
  sandbox denial) rather than completed → separated from a genuinely empty
  successful collection, whose status is completed with an empty result.

One named addition, one separating rule, covering the class as a whole —
hence determinable-with-addition rather than indeterminable.

### Cheap / expensive: **cheap**

Both components of the deciding record exist inside the run/system at fault
time and only their recording is missing: the declared state exists (the job
was, by the class definition, fully implemented and registered — only the
crontab line was omitted), the scheduler/runtime state of the host exists to
be observed, and a denied collector does receive a permission outcome (EPERM /
sandbox denial) from the operating system at the moment of the attempt — the
failure was that this status was discarded and the empty payload recorded
instead. No fact from outside the run is required.

---

## Summary table

| Class | Verdict | Deciding field | Cost |
|---|---|---|---|
| C01 Environment/platform quirk | **indeterminable** | Execution-environment record (platform/tool implementation + external invocation outcome + downstream client behaviour) — absent from S-FW as a layer; no single addition separates the class | n/a |
| C05 Operational omission / forensic blind spot | **determinable-with-addition** | Declared-vs-observed execution/collection status record (registry expectation × observed ran / not-run / denied status) | **cheap** |
