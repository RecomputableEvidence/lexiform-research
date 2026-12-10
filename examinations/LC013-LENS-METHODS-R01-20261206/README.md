# LC013 — Lens Methods Plus R01 reexamination — 2026-12-06 UTC

> **Current transfer status (003): complete for this recovered evidence packet.** [Download the exact original evidence ZIP](evidence-original.zip) (29,556 bytes; SHA-256 `983e2211d46be964572c9989abefa3283952dcfc0f44d6995d9e746f41c20e7b`). ZIP CRC and all 22/22 original manifest entries were verified. All 23 original file members, including the manifest itself, are published as byte-identical copies. See the [complete raw observations](data/observations.json), [reproduction instructions](REPRODUCE.md), [method selection](data/selection.md), [method application](data/method-application.md), and [case record](data/case.json). The partial-transfer statements below describe earlier states, not current omissions. The supplied Lens Methods Plus R01 package is a separately bound dependency; publication of this evidence packet does not imply publication or qualification of that dependency. No new execution, independent replication, or operational admission is asserted.

## Earlier transfer record (preserved)

**Publication boundary:** Additive record outside the frozen v0.1.2 tag. Source-aware synthetic probes, not a blind trial or independent method qualification. R01 issuer decision remains unsigned.

- [Original examination report (byte-identical)](content.md)
- [Original runnable probe](data/probe.py)
- [Pre-execution local freeze](data/freeze.txt), [custody record](data/custody.json), [checkout record](data/checkout-after.log), [probe exit](data/probe-status.txt), [repeat comparison](data/repeat-check.log).

## Selected observations extracted from the recovered raw results

Effective query tick 5, cutoff 3, context default. S1.0/S1.1/S1.2 all passed exact-prefix checks; respective before/after values T→T, T→U, T→T. The predecessor digest remained `12c5dbe0da946e225d220a5181475c83d89efd0c50b529e571b759a2f08ac63a`. S1.1 changed accepted, support, value; S1.2 changed the ledger digest without changing the projection.

S2.0/S2.1/S2.2 eligible claim counts 10/11/10. The explicitly two-evaluator result remained T with the same full target projection; default agreement and reassessment returned in S2.0/S2.2 and raised `ValueError: oracle max ten claims` in S2.1. These are extracted observations, not a replacement for the full raw results.

The stored check vectors contain 8 true entries for each S1 arm and 5 true entries for each S2 arm: 39/39 total. The repeat log records byte-identical local output, not independent replication.

## Reproduce the focused probe

Obtain the exact [LC013 archive](https://github.com/RecomputableEvidence/lexiform-research/blob/9c1ccdd32ed0d3e130f173eaed2a10e26457abdb/archives/LC-EXP-013-SCOPED-RELATIONSHIP-001.zip), SHA-256 `5a2d9bb58c15065525d6862b6686e6e5965f4dea2585c7fe7bc0e60ce2d53926`. Inspect the executable source and archive paths before extracting to a disposable directory. With the appropriate local security controls, run `python3 -B data/probe.py /path/to/extracted/LC-EXP-013-SCOPED-RELATIONSHIP-001 > observations.json`. The original session used Linux user/network namespaces and a cleared environment; exact byte repeatability in other environments is not established. Original `data/observations.json` SHA-256: `0809799ea08e1fe8f2a5a2a624b957264761826621dccd0cfc3fd2e62febf5c5`.

## Custody and completeness

Recovered original ZIP: `R01 evidence bundle — method records, raw results, and runnable probes.zip`, 29,556 bytes, SHA-256 `983e2211d46be964572c9989abefa3283952dcfc0f44d6995d9e746f41c20e7b`. ZIP CRC and all 22 internal manifest entries matched (manifest paths use a leading ./). This partial public evidence transfer includes exact report and selected source/log records, checked against the recovered bundle and Git blob identities. Full original ZIP, full raw results and remaining method records are not included. The original report's companion references are preserved. No new execution is claimed by this transfer; the focused probe is not a qualification of R01.

## Supplementary transfer 002

The [full original raw observations](data/observations.json) (all six arms and all 39 recorded checks) are now published byte-exact, together with the original [reproduction instructions](REPRODUCE.md), [22-entry source manifest](SHA256SUMS), execution timestamps, package/case validator logs, unit-test log and empty stderr record. The source manifest describes the entire original ZIP; the public directory still omits some method/custody records and the original ZIP itself. The earlier selected-observations summary is not a substitute for the full raw results now available. The transfer does not constitute a fresh rerun or independent qualification.
