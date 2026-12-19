# H3 Mode B Primary Coding — Area 12 (C01 + C05, documentary)

**Coded:** 2026-12-17, under `MODE_B_PREREGISTRATION_2026-12-17.md`
(SHA-256 53b28862…) and the H3 freeze (`../H3_FREEZE_2026-12-16.md`,
SHA-256 bb2937c0…). Evidence: the S-FW schema as exercised in the pilot
and H3 Batches 1–2 (LangGraph 1.0.2 default telemetry = final state
values + InMemorySaver checkpoint history), and Wu arXiv:2606.14589
§4.1 / §4.5 postmortem trace forms, re-read in full text 2026-12-17.
Spend $0; no model calls.

## C01 — Environment / platform quirk (7 instances): DETERMINABLE-WITH-ADDITION

- **Separation over S-FW alone: none.** S-FW records what the run's nodes
  wrote — message contents, state values, checkpoint sequence. It carries
  no field for the executing platform: no OS, no shell or userland
  version, no sandbox/entitlement state. In every documented C01
  sub-form the agent's logic executed as written and the emitted values
  are well-formed: a watchdog whose ERR trap the host's bash 3.2 silently
  did not propagate emits the same trace as a watchdog that was never
  triggered; a monitoring script killed by BSD awk's UTF-8 abort leaves
  no S-FW record of its own death (it is outside the run); a defensive
  wrapper degraded by the absence of GNU timeout produces ordinary
  "tool unavailable" values indistinguishable in form from a genuine
  tool absence. Fault and clean traces are therefore not separable by
  any rule over S-FW fields — the distinguishing fact (what the host
  platform actually does with this code) is nowhere in the record.
- **Deciding field:** a per-run runtime-environment descriptor (OS,
  shell + version, userland, sandbox entitlements) joined to the
  environment the code assumes. With it, the documented sub-forms become
  mechanically checkable mismatches — this is exactly the form of Wu's
  own mechanised defence (a cross-OS quirk scanner encoding the known
  quirk patterns as checks, plus target-environment validation).
- **Cheap:** the descriptor is queryable from inside the run at fault
  time (the process runs on that host); only its recording is missing.
- **Within-class caveat (recorded, does not change the class verdict):**
  the messaging-client folding sub-form acts in a downstream client,
  outside the executing host; an environment descriptor of the host
  would not by itself cover it. The class verdict rests on the host-quirk
  sub-forms, which are the class's documented centre.

## C05 — Operational omission / forensic blind spot (8 instances): DETERMINABLE-WITH-ADDITION

- **Separation over S-FW alone: none — structurally.** The omission
  sub-form's fault is that a declared job never ran: there is no run,
  hence no final state and no checkpoint history for it at all. A
  trace-only audit over existing runs cannot separate "job correctly
  absent because undeclared" from "job silently absent because its
  install step was skipped" — the record contains nothing about the job
  in either case (Wu: "the job's absence produced no log to scan"). The
  forensic sub-form is the same shape one level down: the collectors
  (lsof, ACL listing, snapshot enumeration) were sandbox-denied and
  returned empty output that the pipeline recorded as "normal/empty" —
  in S-FW terms, an empty result value identical in form to a true
  empty result; the denial itself is in no field.
- **Deciding fields:** (i) omission — the declared-execution registry
  (declared jobs/schedules) joined to observed execution records, i.e.
  the declared-vs-observed convergence record; with it, a declared job
  with no execution record separates deterministically (this is the
  defence Wu's system actually adopted, and it works on exactly this
  addition). (ii) forensic — the collector stderr / sandbox-denial tag,
  captured separately from collector stdout.
- **Cheap (both):** the registry declaration is written into the system
  at deployment time and the denial is produced inside the diagnostic
  run at fault time; in both cases the value exists in the system at
  fault time and only its recording/joining to the telemetry is missing.
  No outside-world query is required.

## Coding summary

| Class | Instances | Verdict | Deciding field | Cost |
|---|---|---|---|---|
| C01 | 7 | Determinable-with-addition | Per-run runtime-environment descriptor joined to assumed environment | Cheap |
| C05 | 8 | Determinable-with-addition | Declared-execution registry joined to observed execution records; collector stderr / sandbox-denial tag | Cheap |

Both classes are therefore **not covered** by S-FW alone under packet
§1.4 (not-covered = indeterminable + determinable-with-addition). H4
register gains two entries: C01 → runtime-environment descriptor
(cheap); C05 → declared-execution registry / convergence record and
collector stderr/sandbox-denial tag (cheap). Share computation and the
H3/K1 adjudication follow in the Mode B results record, after the
independent second coding pass is compared (freeze §6 disagreement
rule).
