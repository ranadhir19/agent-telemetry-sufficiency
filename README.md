# Replication package — The Observability Ceiling of Standard Agent Traces

Sole author: Ranadhir Ghosh. Manuscript: `manuscript.tex` / `manuscript.pdf`
(the T1T3 revision copy of 2026-12-18, tex md5 a978c0526485a85e4583fa34c0adede0).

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

Status (2026-12-18): deposit built and validated locally, push-ready.
No public repository or DOI exists yet; the public push and the citation
in the manuscript's Data and Code Availability section are the remaining
T2 steps.
