# Lexiform reexamination using Lens Methods Plus R01

**Disposition: new bounded evidence attached.** On the pinned LC013 release, the same query and knowledge cutoff returned different results on different valid ledger snapshots. Separately, one unrelated claim made the default agreement and reassessment calls fail at the documented oracle limit, even though the two primary evaluators still agreed on the entire target projection. Neither result demonstrates a breach of LC013’s stated contract. Both change what a reader can safely infer from its receipts.

## 1. Historical replay needs the ledger snapshot, not just the cutoff

All arms query the same `observation/sealed/A/B` proposition at effective query tick **5**, knowledge cutoff **3**, context `default`. The predecessor contains one observation `a=T`. The two append arms add the same contrary observation `b=F` and its corresponding evidence, changing only their declared observation time between the arms.[^probe] [^code]

| Ledger compared with predecessor | Valid exact prefix? | Result at cutoff 3 | Full projection delta |
| --- | --- | --- | --- |
| **S1.0** — unchanged predecessor | Yes | `T → T` | None |
| **S1.1** — append `b=F`, observed at tick 2 | Yes | `T → U` | `accepted`, `support`, `value` |
| **S1.2** — same append, observed at tick 4 | Yes | `T → T` | None; ledger digest still changes |

`REASSESS` checks the category-wise prefix, then evaluates the two provided snapshots. Eligibility uses the row’s declared `observed` time, not when the snapshot first contained the row. S1.1 therefore returns a new answer at the same cutoff without changing or invalidating the predecessor. S1.2 shows the converse: an identical projection does not identify the ledger used. The complete receipts record both ledger digests; the predecessor digest stayed unchanged in every arm.

**What to do:** Keep the exact digest-bound ledger bytes retrievable alongside the expression, query, cutoff, context and executable identity. If the requirement is instead “reconstruct what this system actually had on hand at that time,” specify and test ingestion chronology separately. The probe does not authenticate when any data arrived.

## 2. Proposition scope does not guarantee receipt availability

The fixed target is a single true claim. The other claims have a nonmatching predicate and no links to it. LC013’s finite oracle counts *all eligible claims* before filtering the returned ATOM projection to the target. The matched control keeps the added claim in the ledger but makes it ineligible at cutoff 3.[^probe] [^code]

| Arm | Stored / eligible claims | Explicit two-path agreement | Default agreement and `REASSESS` |
| --- | ---: | --- | --- |
| **S2.0** — target plus nine eligible unrelated claims | 10 / 10 | `T`; full baseline projection | Both return |
| **S2.1** — add one eligible unrelated claim | 11 / 11 | Same full projection | Both raise `ValueError: oracle max ten claims` |
| **S2.2** — same extra claim, observed after cutoff | 11 / 10 | Same full projection | Both return, with the baseline projection |

In S2.1 the default path does not issue a receipt. Calling `agreement` with `oracle_enabled=False` still compares the Lexicon and typed evaluator; it does **not** provide a three-path result. This is a demonstrated limit on the default interface, not a leak of unrelated claims into the target projection or a correctness judgment about larger ledgers. `REWRITE` was not executed in this pass.

**What to do:** Document the ten-eligible-claim envelope at the receipt entrypoints, not just in the oracle. If consumers need to evaluate beyond it, distinguish “two evaluators agreed” from “finite oracle checked” in any returned result. Do not silently fall back and keep the same assurance label.

## What changed from the first audit

| Prior audit, not rerun here | What the R01 pass adds |
| --- | --- |
| Reassessment preserves a category-wise prefix and records both snapshots. A contradiction changed results in a case that also advanced the cutoff. | Holds both cutoffs fixed and shows when a new snapshot does and does not change a historical projection. |
| The oracle is bounded and the ATOM projection is target-scoped. | Shows how a nonmatching claim triggers the documented bound and prevents the default reassessment receipt without changing the two-path projection. |
| Release preflight had five line-ending mismatches; independent semantic validation and dynamic authority remained open. | These are not superseded. Keep the release-manifest policy fix first; add digest-bound replay and explicit coverage to the next semantics/receipt acceptance criteria. |

## How the supplied package was applied

The application used the supplied **R01 integrated candidate**, not a substitute set of method summaries. The Methods Orchestrator selected seven original methods, each bound to its registered SHA-256. Lens Removal set aside the standing-only frame; Flesh Out reconstructed the subject from the pinned contract, entrypoints and missing arrival evidence; Lens Shift ran the two matched contrasts; Reliance evaluated what the receipts support; Consequence Weaving followed the changes from input to result or missing receipt; Cumulative Stop closed at the six-arm budget. The package’s four provisional methods were not needed or, for the formal Justify arm, not issuer-authorized. The evidence bundle gives separate predictions, selection and exclusion reasons, source spans, and the required Lens Shift execution records. Two findings were counted, not one finding per applicable method.[^methods]

The local plan and probe were hashed before execution, **after** seeing the previous audit and source. All **six arms / 39 explicit checks** passed. A repeat matched the raw results byte for byte. Separately, the R01 package/example check passed, all 17 package unit tests passed, and the new application case passed the package’s structure-only validator. Custody checks verified the exact LC013 archive and its 28 manifest entries, with its documented mutable-output exclusion. The package’s Lens Removal and Lens Shift source bytes match the corresponding archived LC013 files; source identity is not evidence of method effectiveness. The tagged Git checkout was still clean at `9c1ccdd32ed0d3e130f173eaed2a10e26457abdb` after the run. No upstream change or external dispatch was made.[^methods]

**Qualification remains open.** These are exposed synthetic implementation probes, not a blind comparison of the methods. The finite oracle is separately coded but shares the stipulated semantics; independent validation was not established. The R01 issuer decision remains unsigned. No formal preseal, independent effectiveness trial, or operational authorization was established. The local stop was `BUDGET_EXHAUSTED`, not saturation.

[^probe]: Evidence ZIP: `data/observations.json` (full ledgers, projections, receipts and exceptions), `data/probe.py`, `data/freeze.txt`, `data/lens-shift-records.json`.
[^code]: [Pinned tag](https://github.com/RecomputableEvidence/lexiform-research/tree/lexiform-research-baseline-v0.1.2), `archives/LC-EXP-013-SCOPED-RELATIONSHIP-001.zip` (SHA-256 `5a2d9bb58c15065525d6862b6686e6e5965f4dea2585c7fe7bc0e60ce2d53926`), `spec/CONTRACT.md`, `src/contract.py:115–122`, `src/engine.py:10–18,31–38`, `src/oracle.py:24–49,67–88`. Checked 2026-12-06 UTC.
[^methods]: Evidence ZIP: `data/source-bindings.json`, `data/selection.md`, `data/method-application.md`, `data/case.json`, `data/applied-case-check.log`, `data/custody.json`, and `data/checkout-after.log`. Supplied R01 outer ZIP SHA-256 `986896cda2501f6da0e3ea2cc438292b711eb0b82fcf331c2dc4230b629bfe96`; R01 `docs/07_ISSUER_DECISION_RECORD.md` for issuer status.
