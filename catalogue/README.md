# H1 Fault Catalogue — Area 12 (Agent Telemetry Sufficiency)

**Built:** 2026-11-23 (Stage 5, on Ranadhir Ghosh's packet approval of 2026-11-23 20:00 ET)
**Rung:** H1 (PATH.md) — thresholds: ≥8 distinct fault classes after crosswalk de-duplication; ≥100 catalogued instances; every class carrying ≥5 instances **or** a reproducible injection procedure (packet §3.1 inclusion rule (ii)).
**Result: 12 classes, 112 instances — H1 thresholds met (see verdict in STATE.md).**

## Sources read for this catalogue (2026-11-23, full text, not only abstracts)

- **Wu, arXiv:2606.14589** — abstract page + HTML full text (§4, Table 1). Five mechanism classes A–E. Table 1 incident counts: A 1 (+6 sub-events), B 4, C 5, D 4, E 8 — 28 manifestations over 22 incidents, matching the abstract's "manifested at least 28 times".
- **Zhou et al., arXiv:2610.15459** — abstract page + HTML full text (§3.1 Table 1, §3.2, §4.1–4.2). Cross-layer taxonomy: 20 lower-stack source families (P/D/N/T, origin side — **not** catalogued as classes, per the packet's origin≠manifestation distinction), **7 receiver-visible A-layer fault families** (catalogued), 2 downstream consequence groups (M — consequences, not fault classes, excluded with reason logged below). Execution pools: primary confirmation matrix 16,200 scheduled faulted executions / 15,882 applied (6 conditions × 100 tasks × 3 models × 3 topologies × 3 repetitions = 2,700 per condition); source-mapping matrix 3,600 faulted executions.
- **Crosswalk/extension only** (never independent classes, per packet §3.1): Kraishan, arXiv:2610.10062 (four typed tool faults: timeout → C06, missing tool → C07, schema drift → C12, silent corruption → C08); Dubey, arXiv:2608.02464 (content corruption → C08, fabrication → C04; 2,823 episodes attested in abstract).

## Files

- `classes.csv` — the 12 crosswalked classes, each with primary source, a one-sentence mechanism stated without reference to any detector (inclusion rule (iii)), and crosswalk notes.
- `catalogue.csv` — 112 instance rows. Wu rows (28) are counted postmortem manifestations attested in aggregate by Wu Table 1. Zhou rows (84; 12 per A-layer class) are counted executions drawn from the source-attested execution pools for each condition (pool sizes recorded per row). Catalogue IDs are assigned by this catalogue; no row claims to be a separately named incident/execution in its source — the grounding note on every row says so. No instance detail (task, incident narrative, outcome) has been invented for any row.

## Inclusion-rule (ii) adjudication per class

| Class | Instances in catalogue | ≥5? | Injection procedure (where needed / in addition) |
|---|---|---|---|
| C01 Environment/platform quirk | 7 | yes | — |
| C02 Design-assumption mismatch | 4 | no | **Yes:** deploy a component whose path/contract/input-shape assumption is falsified by the target layout (Wu §4.2's registry-path and positional-parse cases are the templates); reproducible with a fixture laid out per the production layout rather than the assumed one. |
| C03 Error swallowing/dilution | 5 | yes | Also injectable: wrap a failing call in a layer that returns a generic status stripping the upstream cause (Wu §4.3 dilution chain). |
| C04 Chained hallucination/fabrication | 4 | no | **Yes:** deposit non-signal content (error text, stale alert) into the context a downstream LLM step consumes and let it complete fluently (Wu §4.4 D1–D4 pollution-chain template). |
| C05 Operational omission / forensic blind spot | 8 | yes | — |
| C06 Timeliness | 12 | yes | Zhou deadline-timeout operator. |
| C07 Availability / non-delivery | 12 | yes | Zhou non-delivery operator at I2/I3/I4. |
| C08 Semantic integrity | 12 | yes | Zhou semantic-corruption operator; Kraishan silent corruption. |
| C09 Parseability/completeness (partial content) | 12 | yes | Zhou valid-partial operator. |
| C10 Multiplicity/idempotency | 12 | yes | Zhou retry/duplication handling (§3.2). |
| C11 Ordering/freshness | 12 | yes | Zhou stale-replay operator. |
| C12 Contract validity | 12 | yes | Zhou structured key/type processing (§3.2); Kraishan schema drift. |

## Exclusion log (with reasons, per packet §3.1)

- Zhou P/D/N/T lower-stack families (20): **excluded as classes** — they are fault *origins*, and the source itself separates origin from receiver-visible manifestation; cataloguing both would double-count one mechanism under two layers. They remain recorded in `classes.csv` crosswalk notes where relevant.
- Zhou M consequence groups (2): **excluded** — consequences of faults, not fault classes (inclusion rule (iii) cannot be stated for them as mechanisms).
- Kraishan's four typed faults and Dubey's failure classes: **excluded as independent classes** — crosswalk/extension entries only (packet §3.1), mapped onto C04/C06/C07/C08/C12.
- Wu sub-events beyond Table 1's counts: not enumerated — the full text narrates selected sub-events but Table 1's counts are the attested totals used here; narrated examples were not double-counted as extra instances.

## Provenance limitation (packet R-CATALOGUE, carried forward)

Wu is one production runtime; Zhou is one study's injection taxonomy. The ceiling measured later in this area is a ceiling *over this catalogued fault universe*, and any paper must say so.
