# Replication package — The Observability Ceiling of Standard Agent Traces

Sole author: Ranadhir Ghosh. Manuscript: `manuscript.tex` / `manuscript.pdf`
(the T1T3 revision copy of 2026-12-18, tex md5 a978c0526485a85e4583fa34c0adede0).

## What this shows

When an AI agent fails, engineers debug it from its trace — the recorded
log of model calls, tool calls and results. This package measures how far
that log actually gets you. Across a 112-class fault catalogue and 780
executed episodes, **64.29% of fault classes are not decidable from the
standard trace at all** — no amount of staring at the log settles them —
and the package registers, for the undecidable classes, the one missing
trace field that would decide each. Run `python3 validate.py`: it
recomputes every headline number from the deposited data and must end
`OVERALL: PASS`.

Contents, by ladder rung:
- `catalogue/` — the 112-instance fault-class catalogue (H1): `catalogue.csv`,
  `classes.csv`, README.
- `pilot/` — H2 injection pilot on LangGraph (180 episodes): harness, auditor,
  blinded traces/verdicts, ground truth, results; `invalid_run1/` is the
  preserved invalidated harness-fault run, re-run once under the frozen
  provision (kept as evidence, not a result).
- `h3/` — H3 full-catalogue audit: freeze record, K3 collision re-check,
  batch 1 + batch 2 (Mode A, 300 episodes each incl. P1 control) and the
  Mode B documentary coding + adjudication (not-covered 72/112 = 64.29%;
  severity floor 68.13% / ceiling 59.56%).
- `h4/` — H4 missing-field register and adjudication (all 8 not-covered
  classes name a deciding field; strict cheap bar met exactly at 50.0%).
- `h5/` — H5 framework-variance contrast (S-OTEL re-expression of all 780
  episodes, audit script + results).

Verification: `python3 validate.py` recomputes every headline number from
`catalogue.csv` and the deposited result JSONs — OVERALL PASS required.

Status (2026-12-23): this repository is the public deposit
(github.com/ranadhir19/agent-telemetry-sufficiency); `validate.py` passes
on a fresh clone. Remaining step: the citation of this deposit in the
manuscript's Data and Code Availability section.
