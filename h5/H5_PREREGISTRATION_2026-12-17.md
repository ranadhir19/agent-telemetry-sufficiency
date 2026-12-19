# H5 S-OTEL CONTRAST — PRE-REGISTRATION (frozen before any H5 result)

**Area 12 — agent telemetry sufficiency. Date frozen: 2026-12-17.**
Frozen before any S-OTEL re-expression or re-audit was run. No threshold
below may be edited after a result is seen (PATH.md loop rule).

## 1. Hypothesis (PATH.md H5 row, verbatim bar)

H5: determinability is a property of the schema, not of the fault alone —
the verdict for **at least one fault class** differs between S-FW
(LangGraph 1.0.2 default telemetry, as audited in the pilot and H3
Batches 1–2) and S-OTEL-default. **Bar: ≥1 fault class changes verdict
category across the two schemas.** Zero differences → H5 fails; the
ceiling is then reported as framework-invariant. Revision move (PATH.md):
if the only differences come from fields a framework emits
non-standardly, H5 is reported as framework-variance, not
schema-variance.

## 2. S-OTEL pin (primary specification, read 2026-12-17)

Source: open-telemetry/semantic-conventions-genai, `main` branch as read
2026-12-17 — `docs/gen-ai/execute-tool.md` and
`docs/gen-ai/gen-ai-agent-spans.md`. Status of every `gen_ai.*`
convention: **Development**. (The repo's first standalone release is
v0.1.0, 2026-11-21, per secondary reporting; this pin is to the `main`
documents as read, which is the version current at audit time per
packet §1.3.)

**S-OTEL-default field inventory for this harness (closed list):**
- One `invoke_agent` span per episode: `gen_ai.operation.name =
  invoke_agent`, span status (OK / ERROR), start/end timestamps.
- One `execute_tool` span per tool execution: span name
  `execute_tool {gen_ai.tool.name}`; `gen_ai.operation.name =
  execute_tool` (Required); `gen_ai.tool.name` (Required);
  `error.type` Conditionally Required iff the call failed or its result
  indicates an error — the code from the result if one is available,
  else `_OTHER` (spec footnote [2]/[3], execute-tool.md, read
  2026-12-17); span status following Recording Errors; start/end
  timestamps and duration (OTel core span fields).
- **Absent under the default (content capture is Opt-In, off):**
  `gen_ai.tool.call.arguments`, `gen_ai.tool.call.result`,
  `gen_ai.input.messages`, `gen_ai.output.messages`,
  `gen_ai.system_instructions`, `gen_ai.tool.definitions`.
- `gen_ai.tool.call.id`: Conditionally Required only if the model or
  provider supplied an identifier. The S-FW traces carry none, so it is
  absent here.
- No other `gen_ai.*` attribute is emitted by this harness's spans:
  there is no model call in the loop (the agent is a deterministic
  scripted graph, as in the pilot), so no `chat` span, no token usage,
  no provider/model attributes exist to record.

## 3. Re-expression mapping (S-FW trace → S-OTEL trace), frozen

From each deposited blinded S-FW trace (`pilot/`, `h3/batch1/`,
`h3/batch2/` `blinded_traces.json`; ground truth in the matching
`ground_truth.json`, joined only after blinded verdicts are frozen):
- Tool executions = tool messages in order of first appearance across
  the trace's steps (S-FW messages accumulate; a message first seen at
  step k is the execution recorded at step k).
- Span status: ERROR with `error.type = _OTHER` iff the S-FW message
  status is not `ok` (the S-FW record carries no error code, so the
  spec's fallback applies); otherwise OK and no `error.type`.
- Span duration: `created_at(step k) − created_at(step k−1)` in
  milliseconds — the checkpoint-interval proxy for execution time,
  disclosed as a proxy in every result that uses durations. This proxy
  is *generous* to S-OTEL (a real OTEL span would time the tool call
  itself); any indeterminable verdict that survives even with the proxy
  is conservative.
- The re-expressed trace given to the auditor contains ONLY: span names,
  the §2 attributes, span statuses / error.type, and durations. No
  content value, message payload, state value (`answer`, `task_idx`),
  or S-FW field name crosses over.

## 4. Audit protocol (mirrors the frozen H3 protocol)

- Blinded structural auditor over the re-expressed traces only, with a
  frozen feature/rule family: (a) any ERROR span / error.type present;
  (b) tool-name sequence; (c) execute_tool span count; (d) any
  single-span duration threshold (grid over observed durations) and
  total-duration threshold. A class is **separated** iff a rule in this
  family separates fault from clean episodes exactly (30/30 vs 0/30 in
  its set; pilot classes likewise 30/30).
- **Determinable (S-OTEL):** separated, with the rule exhibited over
  §2 fields.
- **Indeterminable (S-OTEL):** not separated AND the schema-absence
  argument holds — the deciding field named in the class's H4 register
  entry is not in the §2 inventory (challenge pass: the closed §2
  inventory is searched field by field; no other field exists to carry
  the distinction).
- **Determinable-with-addition (S-OTEL):** not separated, but the H4
  deciding field is a single named field/channel whose addition to
  S-OTEL would separate (same cheap/expensive coding as H4).
- Positive control: P1 in each set must separate at ≥95% under S-OTEL
  (expected 100% via error.type), else that set's H5 audit is invalid
  and re-run only for protocol failure.
- Classes in scope: pilot P1 / P2 (= C08) / P3 (= C09); Batch 1 C06,
  C07, C10, C11; Batch 2 C02, C03, C04, C12 (each with its P1 control).
  C01 / C05 (Mode B documentary classes, no episodes) are coded
  documentarily against the §2 inventory only.
- Verdict-category comparison is against the recorded S-FW verdicts
  (pilot RESULTS.md; BATCH1/BATCH2 results; Mode B adjudication).

## 5. Adjudication

H5 CONFIRMED iff ≥1 in-scope class's S-OTEL category differs from its
S-FW category under §4. The differing classes, direction of change, and
the deciding mechanism (which §2 presence/absence drives it) are named.
If every difference traces to a field S-FW emits outside any standard
(the checkpoint state dump itself), the PATH.md revision move applies
and the form of the confirmation is stated accordingly.

$0 spend; no provider calls; deterministic local computation only.
