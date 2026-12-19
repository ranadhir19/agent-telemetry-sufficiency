# H4 Missing-Field Register + Adjudication — Area 12 (Stage 5, H4 rung)

**Run:** 2026-12-17 ET, research-pipeline-continuous. **Spend: $0** (local
documentary compilation from deposited audit records only; no provider
calls; no 429; no new episodes run). Sources, all read this run:
`pilot/RESULTS.md` (C08/C09, as P2/P3), `h3/batch1/BATCH1_RESULTS_2026-12-16.md`
(C06, C11), `h3/batch2/BATCH2_RESULTS_2026-12-16.md` (C03, C04),
`h3/mode_b/MODE_B_RESULTS_AND_H3_ADJUDICATION_2026-12-17.md` (C01, C05).
Schema: S-FW = LangGraph 1.0.2 default telemetry, as frozen.

**Frozen rule (PATH.md H4, unchanged):** cheap = the deciding value exists
inside the run at fault time and only its recording is missing; expensive =
the value must be obtained from outside the run/system (e.g. an independent
ground-truth source). **Frozen bars:** 100% of indeterminable classes name a
deciding field; ≥50% of them are cheap-field classes.

## The register — every not-covered class (8 of 12)

| Class | Verdict (source rung) | Deciding field (as named in the source record) | Primary cost code |
|---|---|---|---|
| C01 environment / platform quirk | Determinable-with-addition — **coding disagreement on record** (primary with-addition; second coder indeterminable, no single field separates the class as a whole) | Per-run runtime-environment descriptor joined to the assumed environment (primary form; second-coder form: per-sub-form deciding facts required) | Cheap (primary form) |
| C03 error swallowing / dilution | Indeterminable (Batch 2) | Upstream error record / original error payload | Cheap |
| C04 chained hallucination / fabrication | Indeterminable (Batch 2) | Independent ground-truth / content-grounding channel | Expensive |
| C05 operational omission / forensic blind spot | Determinable-with-addition (Mode B, both codings agree) | Declared-vs-observed execution/collection status record (declared-execution registry joined to observed execution records; collector stderr / sandbox-denial tag) | Cheap |
| C06 message timeliness | Determinable-with-addition (Batch 1) | Deadline / SLA configuration | Cheap |
| C08 semantic integrity (pilot P2) | Indeterminable (pilot) | Independent content-grounding / ground-truth channel | Expensive |
| C09 parseability / completeness (pilot P3) | Determinable-with-addition (pilot) | Tool-output expected-field contract | Cheap |
| C11 ordering / freshness | Indeterminable (Batch 1) | Message sequence / freshness (version) stamp | Cheap |

Determinable classes C02, C07, C10, C12 take no register entry (no missing
field — the deciding information is already in S-FW).

## Second cost-coding pass (PATH.md H4 revision move, applied)

The register's cost codes were re-derived independently in this run from
each deciding field's description alone, under the frozen rule, without
copying the source records' cost labels, then compared: **agreement 8/8**
(C01 cheap under its primary form — the descriptor is queryable from inside
the run; C03 cheap — the upstream error exists inside the run at fault time;
C04 expensive — ground truth is outside the run; C05 cheap — the registry
declaration is written inside the system; C06 cheap — the deadline is held
in run configuration; C08 expensive — outside ground truth; C09 cheap — the
contract exists in the tool definition inside the run; C11 cheap — the stamp
exists at the producer at send time). No cost-code disagreement arose, so
no coding-reliability limit attaches to the cost codes. The one standing
disagreement is C01's *separability* form (Mode B record), which is about
whether one field lifts the class, not about the field's cost; it is
carried on the register entry above, not averaged away.

## H4 adjudication (frozen bars applied verbatim)

**Strict reading — indeterminable classes only (the PATH.md H4 wording):**
C03, C04, C08, C11 = 4 classes. Deciding field named: **4/4 = 100%** (bar
100% — met). Cheap: C03, C11 = **2/4 = 50.0%** (bar ≥50% — met exactly,
margin 0.0 points).

**Full-register reading — all 8 not-covered classes:** deciding field named
8/8 = 100% under the primary codings; cheap 6/8 = 75.0%. Sensitivity: if
C01 is counted under its second-coder form (no single separating field),
named-field completeness on the full register is 7/8 = 87.5% and cheap is
6/7 = 85.7% of named entries — this sensitivity does **not** touch the
strict reading, because C01 is not an indeterminable-coded class on the
record (its recorded status is the disagreement itself).

**H4 VERDICT: CONFIRMED.** Both frozen bars are met on the strict reading
(the cheap share sits exactly on the 50% bar — confirmed, with zero margin;
no G3 branch is drafted, since G3 requires a pass *with margin*). The
practical recommendation stands in its primary form: for half of the
strictly-indeterminable classes (and three-quarters of all not-covered
classes) the ceiling is liftable by recording fields the run already has;
the two expensive classes (C04, C08) share one deciding field — an
independent ground-truth / content-grounding channel — which no schema
change alone supplies.

**Sibling implication:** none — Area-12-local rung; no other lane's ladder,
estimand, or threshold changes. This register is the actionable output the
eventual Area 12 paper carries toward the OpenTelemetry GenAI
standardisation process (PATH.md §d), and the named input for Watch item I5
and sub-lane A12-S re-entry conditions in QUEUE.md — neither is activated
by this verdict.

**Next in ladder order: H5 — S-OTEL contrast** (re-emit the H2/H3 episodes
under the pinned OpenTelemetry GenAI span schema, content-off defaults,
and re-audit; ≥1 class changing verdict category confirms).
