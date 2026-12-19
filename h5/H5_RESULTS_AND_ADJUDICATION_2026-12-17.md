# H5 S-OTEL CONTRAST — RESULTS AND ADJUDICATION (2026-12-17)

**Pre-registration:** `H5_PREREGISTRATION_2026-12-17.md`
(SHA-256 0f8a555e4e55b89bee15aef3cf28a9314ce2db40b40a85bdab16a8284b45a331),
frozen before any re-expression or re-audit. **S-OTEL pin:**
open-telemetry/semantic-conventions-genai `main` as read 2026-12-17
(`docs/gen-ai/execute-tool.md`, `docs/gen-ai/gen-ai-agent-spans.md`;
all `gen_ai.*` at Development status; `gen_ai.tool.call.arguments` /
`gen_ai.tool.call.result` Opt-In — absent under the content-off
default; `error.type` conditionally required on failure, `_OTHER`
fallback). **Artefacts:** `h5_audit.py`, `h5_audit_results.json`,
`otel_traces_{pilot,batch1,batch2}.json` (the re-expressed traces the
auditor saw). $0; no provider calls; deterministic local computation.

## Protocol validity

P1 positive control separated **exactly in all three sets** under
S-OTEL (rule: any ERROR span / `error.type` present — 30/30 fault,
0/30 clean in pilot, Batch 1 and Batch 2). The H5 audit is valid in
every set.

## Per-class contrast (S-FW verdict → S-OTEL verdict)

| Class | S-FW (recorded) | S-OTEL structural audit | S-OTEL category | Change? |
|---|---|---|---|---|
| P1 (control) | determinable | separated exactly (error span) | determinable | — |
| C08 (pilot P2) | indeterminable | not separated (best rule 21/30 vs 13/30) | indeterminable (deciding field = ground-truth channel, absent from the S-OTEL inventory) | no |
| C09 (pilot P3) | determinable-with-addition (expected-field contract, cheap) | not separated (best 24/30 vs 16/30) | determinable-with-addition — **but the required addition changes**: under S-OTEL the result content itself is absent, so the contract alone cannot separate; content capture (the Opt-In result channel) is needed first | category no; addition yes (disclosed, not counted toward the bar) |
| C06 | determinable-with-addition (deadline/SLA config, cheap) | duration separation exists exactly as under S-FW (span duration ≥ 3,201 ms: 30/30 vs 0/30) | determinable-with-addition — same coding discipline as Batch 1: a long duration is not per se a fault without the deadline config, which is in neither schema | no |
| C07 | determinable | separated exactly (span topology / tool sequence) | determinable | no |
| C10 | determinable | separated exactly (extra execute_tool span) | determinable | no |
| C11 | indeterminable | not separated (best 17/30 vs 10/30) | indeterminable (freshness stamp absent from inventory) | no |
| **C02** | **determinable** (record key-set + answer None — content fields) | **not separated** (best 29/30 vs 22/30, a duration artefact, not exact) | **determinable-with-addition** (deciding addition = `gen_ai.tool.call.result` content capture, Opt-In; the value exists inside the run, only recording is missing — cheap by the H4 rule) | **YES** |
| C03 | indeterminable | not separated | indeterminable (upstream error record absent; the in-trace call succeeded, so no `error.type` arises) | no |
| C04 | indeterminable | not separated | indeterminable (ground-truth channel absent) | no |
| **C12** | **determinable** (amount/total/answer value types str vs int — content) | **not separated** (best 23/30 vs 18/30) | **determinable-with-addition** (same content-capture addition as C02, cheap) | **YES** |
| C01 (Mode B) | determinable-with-addition (primary form) | documentary: runtime-environment descriptor is not in the S-OTEL GenAI inventory | determinable-with-addition | no |
| C05 (Mode B) | determinable-with-addition | documentary: declared-vs-observed execution/collection status is not a GenAI attribute (span status records the invocation outcome, not collection status) | determinable-with-addition | no |

Challenge pass (pre-registration §4): for every not-separated class the
closed S-OTEL inventory was searched field by field — operation name,
tool name, call id (absent here), error.type, span status, span
topology, durations. No field or combination in the inventory carries
the C02/C12 distinctions, which live entirely in tool-result content.

## Adjudication

**H5 CONFIRMED — ≥1 class changes verdict category (bar met by two
classes): C02 and C12 move determinable (S-FW) → determinable-with-
addition (S-OTEL-default).**

**Form of the confirmation (PATH.md revision move, applied as
pre-registered):** the differences arise because S-FW's determinability
for C02/C12 rested on LangGraph's checkpoint state dump carrying full
message content — a framework-specific, non-standard emission — whereas
the standardised S-OTEL default is structure-only (content Opt-In,
off). H5 is therefore reported in its **framework-variance form**: the
ceiling is a property of (class, schema) pairs as claimed, and the
operative contrast measured here is between a framework's non-standard
content dump and the standard's structure-only default. RQ3 is answered
in that form: yes, the content-off default decides classes by itself —
every class whose S-FW verdict depended on content (C02, C12, and the
addition-shift for C09) is decided by that one default.

**Consequence for the confirmation standard (PATH.md §d):** H1–H4
confirmed, H5 confirmed in the framework-variance form — the paper's
standardisation recommendation is therefore **framework-level**
(what frameworks emit by default, and the checkpoint-dump dependence
of current practice), not purely schema-level. The Area 12 ladder is
complete: H1 ✓, H2 ✓, H3 ✓ (strong form), H4 ✓, H5 ✓ (framework-
variance form). Next step is the manuscript stage (M5 in the packet),
which proceeds only under the programme's gates and Ranadhir's
verification before any submission. Sibling implication: none — no
other lane's ladder or estimand changes.
