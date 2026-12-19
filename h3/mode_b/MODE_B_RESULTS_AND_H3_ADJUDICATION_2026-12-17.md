# H3 Mode B Results + H3 Adjudication — Area 12 (Stage 5, H3 rung, final input)

**Run:** 2026-12-17 ET, under `MODE_B_PREREGISTRATION_2026-12-17.md`
(SHA-256 53b28862…) and the H3 freeze (`../H3_FREEZE_2026-12-16.md`,
SHA-256 bb2937c0…). **Spend: $0** (local documentary coding only; Wu
arXiv:2606.14589 §4.1/§4.5 re-read in full text 2026-12-17; no provider
calls; no 429). Artefacts in this directory: `MODE_B_PREREGISTRATION_2026-12-17.md`,
`MODE_B_PRIMARY_CODING_2026-12-17.md` (SHA-256 2bd84e98…),
`SECOND_CODER_2026-12-17.md` (SHA-256 1ac65386…, independent blinded
second coding — coder given class forms and categories only).

## Mode B verdicts

| Class | Instances | Primary coding | Second coding | Recorded verdict |
|---|---|---|---|---|
| C01 environment / platform quirk | 7 | Determinable-with-addition (deciding field: per-run runtime-environment descriptor; cheap) | **Indeterminable** (no single added field separates the class as a whole: a host fingerprint separates exposure, not episodes; the deciding fact differs per sub-form) | **DISAGREEMENT — see below** |
| C05 operational omission / forensic blind spot | 8 | Determinable-with-addition (deciding fields: declared-execution registry joined to observed execution records; collector stderr / sandbox-denial tag; cheap) | Determinable-with-addition, cheap (single addition: declared-vs-observed execution/collection status record) | **Determinable-with-addition (cheap)** — codings agree |

**Disagreement handling (freeze §6, applied as written):** the C01
disagreement is reported as a **coding-reliability limit** and is NOT
averaged away. It is recorded here in full because it matters for the
H4 register (whether C01's lift is a single cheap field or a per-sub-form
set of fields is unresolved). It does **not** affect any H3 share:
under packet §1.4, not-covered = indeterminable +
determinable-with-addition, so C01 counts as not-covered under both
codings. The H4 register therefore carries C01 with the disagreement
attached: primary form — runtime-environment descriptor (cheap);
second-coder form — no single separating field; per-sub-form deciding
facts required.

**H4 register gains:** C05 → declared-vs-observed execution/collection
status record (cheap, agreed). C01 → entered with the disagreement
recorded above.

## H3 shares (computed 2026-12-17 from the catalogue, verified by script)

Full-catalogue verdicts: determinable — C02, C07, C10, C12 (40
instances); not-covered — C01 (7, either coding), C03 indet (5), C04
indet (4), C05 with-addition (8), C06 with-addition (12), C08 indet
(12), C09 with-addition (12), C11 indet (12) = **72 of 112 instances**.

- **Instance-weighted not-covered share: 72/112 = 64.29%.**
- **Severity-weighted share, freeze §3 weights (floor): 85.500/125.500
  = 68.13%.**
- **Severity ceiling variant (§5: SIGNAL-MISSING classes at 1.762):
  103.788/174.268 = 59.56%.** Floor and ceiling do NOT straddle 50%.
- Mode-B-excluded sensitivity: 57/97 = 58.76% (instance-weighted).
- Attested-only severity variant (descriptive only, never the headline):
  61.500/61.500 = 100.0% (all four attested classes are not-covered).

## H3 / K1 adjudication (PATH.md frozen bars, applied verbatim)

- **H3 CONFIRMED — strong form.** Instance-weighted share 64.29% ≥ 15%
  confirms H3; the severity-weighted share is ≥50% under BOTH the §3
  floor weights (68.13%) and the §5 ceiling variant (59.56%), so the
  strong headline ("most failures that matter" form, per PATH.md's
  mapping) is confirmed, not merely the weak form.
- **K1 DOES NOT FIRE.** K1 requires the not-covered share ≤5% (coverage
  ≥95%); the measured share is 64.29%.
- Sibling implication: none — Area-12-local rung; no other lane's
  ladder, estimand, or threshold changes. The completed H3 table is the
  input H4 (missing-field register, now complete in draft from the
  pilot + Batches 1–2 + Mode B entries) and H5 (S-OTEL contrast) build
  on, in ladder order.
