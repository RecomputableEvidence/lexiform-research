# LexiFORM v0.1.2 — tagged baseline examination

**Examined:** `RecomputableEvidence/lexiform-research`, tag `lexiform-research-baseline-v0.1.2`, on 2026-12-06 UTC. **Disposition: PARTLY_RESOLVED.** The frozen archives pass their declared local checks; the broader release preflight does not. LC013’s scoped-standing changes reproduce, but a blind semantic oracle and a dynamic authority model are still open work.

## Maintainer decision

1. **Preserve the tag and archives.** The public tag resolves to commit `9c1ccdd32ed0d3e130f173eaed2a10e26457abdb`. All **13/13** experiment archives and **288/288** native manifest entries passed the repository verifier. All **13/13** declared replay commands completed successfully in this run, including the LC009 **reconstruction**, not the missing original.
2. **Fix release verification before cutting a successor.** The 230-entry release manifest matched **225/230** paths in a clean checkout. The five mismatches all reduce to LF/CRLF, but the default publisher preflight actually exits `1`. Archive-only CI does not run that release check.
3. **Separate a blind LC013 conformance trial from designing revocation.** This audit confirmed that an admission can remain active after the reviewer’s permission window expires, consistent with checking permission at **review time**. The released ledger does not have a first-class grant/revocation event model. Treating that as an existing LC013 feature would make the proposed next experiment test something the schema does not represent.

## Evidence and limitations matrix

| Area | Fresh observation | What it warrants | What it does not warrant |
|---|---|---|---|
| Ref and checkout | Annotated tag object `3ab50d2673ec696f14ab29c9ad8e283db51d83c3`; remote peeled ref and clean detached checkout agree. `git verify-tag` returned `no signature found`. | Exactly identifies the fetched Git object and commit. | Signer authentication, creator identity, confirmation about current `main`, or validation of rights. |
| Frozen archive integrity | 13 SHA-256/size and ZIP CRC checks, 288 internal manifest entries, and two registry-listed historical extras passed. The PXP sidecar was separately hashed and checked against its own listed digests; both embedded originals matched the corresponding top-level archives. | Fixity against the pinned registry and named manifests. | Completeness of unlisted records, external attestation, or scientific validity. |
| Release / source views | Raw worktree check: 5/230 mismatches. PowerShell expectation matches LF Git blob, but `.gitattributes` checks it out as CRLF. Four `lens_removal.txt` expectations match archive CRLF, but both Git blobs and worktree have LF. Of 163 per-experiment view files, 159 are byte-identical to their ZIP members and the other four differ only in line endings. | A release-manifest policy defect, not demonstrated corruption or different executable semantics. | A blanket normalization rule for archived evidence, or proof of how the mismatches originally entered the manifest. |
| Replay | 13/13 declared drivers returned `0` in disposable extraction. LC009 took about 7 wall seconds at a 12-second per-step timeout and reported 19 current tests; LC012/013 reported 26/33. | Fresh execution under this environment and entrypoint. The earlier LC009 timeout and later successful replays can both be true. | Performance guarantees, exhaustive scenario coverage, or recovery of original LC009. |
| PXP-002 | Fresh offline reproduction matched saved full projections for 19 cases per version. LC013 scored 19/19 under source-derived assertions. Five projections changed across versions; LC012 was not scored retroactively. | Bounded differentiation of the scope amendment and preserved lineage. | Independent adjudication of the intended semantics. |
| Time, scope, provenance | Twelve additional source-aware LC013 cases agreed across all three paths on both ATOM and LINK. Review visibility, link validity, query context, and conflicting guard evidence showed distinct effects. | Confirms named boundaries and guards on a synthetic ledger. | Policy legitimacy, authenticated rights, or expected results chosen independently of implementation. |
| Dynamic authority | New top-level authority events, mutation of an old reviewer window through `REASSESS`, and a second admission for the same link were each rejected. Reviewer expiry did not undo an earlier admitted relationship. | Existing mechanics distinguish permission at review time from relation validity and cutoff; a dynamic authorization model needs a new policy and representation if required. | Proof against every possible domain encoding, or an LC013 defect simply because policy is static. |
| Comparative utility | Fresh LC012 fixed-workload benchmark: list lexicon **0.343 ms/query**, typed AST **0.418 ms/query**; median traced peaks **19,370 B** vs **123,588 B**. Both precompiled, fresh evaluator per call, 24 fixed query variants. | This list implementation was faster and had a lower traced peak on this benchmark. | A language-level advantage, LC013 performance, end-to-end cost, held-out advantage, or advantage over a tuned typed baseline. |
| Separate LC012 intake | Tagged intake documents a different digest and an incomplete recomputation-bound ZIP, with missing corpus/manifest evidence. The supplied tag contains the intake records, not the complete incoming archive. | Keep the two LC012 namespaces distinct and the incoming claims provisional. | Independent recovery or fresh recomputation of the reported 11 pairs. |

## What LC013 actually changes

LC012 and LC013 preserve distinct objects: an asserted claim, a relationship assertion, a review declaration under stipulated permission, effective-time and observation cutoffs, and the resulting proposition standing. The engine first constructs eligible claims/links and evaluates independent guard observations. It then computes grounded standing for admitted `CORRECTS`/`SUPERSEDES` attacks. `DISPUTES` and `ADDS_CONTEXT` annotate rather than defeat. The scope fix applies to the ATOM projection; it must not be generalized to LINK or composition, whose declared aggregation rules differ.

PXP cases `C03` and `C04` show that targeted pending disputes and context links no longer turn a determinate ATOM `T` into `U`: pending remains visible. `C06`, `C09`, and `C11` remove unrelated qualifier, admitted-link support, or guard support from the queried ATOM. A relevant pending correction still conservatively yields `U` (`C02`); an unchanged scalar is not proof of an unchanged projection. The finite oracle is separately coded but shares the stipulated policy and validator, and is capped at ten eligible claims. A favorable result across all paths is engineering corroboration, not independent empirical grounding.

The audit’s added probe separates effects that a scalar alone would hide:

| One-factor comparison | Observed ATOM / LINK | Consequence |
|---|---|---|
| Cutoff 2 → 3 with guards already known | `U/U` → `T/T` | Review visibility alone changes standing. |
| Query 3 → 4 at cutoff 3; reviewer expires at 4 | `T/T` → `T/T` | Permission window gates the original review, not renewed authority at query time. |
| Query 5 → 6 at cutoff 3; link expires at 6 | `T/T` → `T/U` | The link and its admission evidence disappear from ATOM without changing its scalar; absent LINK is represented as `U`. |
| Context `default` → `lab`; reviewer only permitted in `default` | `T/T` → `T/F` | The ineligible review does not activate the relationship in the other context. |
| Append conflicting guard observation; cutoff 3 → 4 | `T/T` → `U/U` | A new visible contradiction restores pending; append-only `REASSESS` preserves both hashed snapshots and projections. |
| Evaluate false right-hand guard | `T/F` | The guard’s evidence remains in ATOM `support` even for an inactive link. Interpret `support` as trace evidence, not only positive justification. |

`REWRITE` checks full projection parity for a registered De Morgan rewrite. `REASSESS` instead checks exact category-wise prefixes and stores separate snapshot hashes. A prefix is not a promise of global cross-category order or arrival authenticity.

## How the eight methods were applied

| Attachment | Applied action | Boundary / result |
|---|---|---|
| `tensional_yL0k34.txt` | Wrote the directive: bind the exact object, separate archive and release checks, replay declared commands, stress scoped judgments, stop at unsupported standing. | Sandbox examination only; no broader delegated authority inferred. |
| `between_NQRPy4.txt` | Ran the official minimum first. Retargeted from release failure to line-ending attribution; from successful replay to scope discriminators; from timeline claims to schema representability. | The open residual is an independent oracle and externally justified model, not another run of the same suite. |
| `fleshout2_ec637Q.txt` | B0–B9 records include local freeze, source ledger and sealed claims, definitions/diff, falsifiers, variation log, disposition and effort. | Initial attachment/repository/ref discovery preceded B0; the source-only draft preceded external-source consultation and formal ledger seal. Not a strict preregistration or validation of the method itself. |
| `Calibrate_J-HehI.txt` | Applied the same evidence rule across fixity, replay, comparative conformance, authority, and performance: name the object, contrast, observable, inference and ceiling. | One examiner/session; code-path diversity is not multiple independent reviewers. |
| `justify_8-SG53.txt` | Traced prerequisites from remote identity to manifest, extraction, eligibility, admission, graph and projection; tested falsifiers without using agreement as proof of policy. | No automatic transfer of authority across experiments, cutoffs or organizational roles. |
| `foundation_btdQDq.txt` | Sequenced tasks by dependency and cost: inexpensive fixity and repeatability first, independent review next, modeling and funding only when justified. | Proposed effort and acceptance thresholds are planning assumptions, not commitments. |
| `Advance_7QT3VI.txt` | At the dynamic-authority blocker, advanced one step to the reviewer schema and one to `REASSESS` prefix/decision cardinality; then returned and tested three encodings. | Confirmed boundaries; stopped without adding a capability or rewriting history. |
| `enrichment_06oTJM.txt` | Benchmarked a current capability, checked public artifact/funding guidance, and prepared an offline cross-platform reviewer handoff and conditional pilot path. | Nothing dispatched; no reviewer responses received, consolidated, or claimed. No currently eligible grant or willingness to pay was verified. |

## Execution and standing

The tag’s own runner used disposable writable extractions. Experiment execution was wrapped by Linux user/network namespaces (`unshare -Urn`) and a cleared environment; no claim of filesystem containment beyond this workspace and temporary-extraction procedure. Python 3.13.5, Linux x86-64. The exact detached checkout was clean after the examination. No repository files or upstream refs were changed. The runner can truncate output and supplies a per-step timeout; evidence here consists of captured wrapper logs, sidecar/probe receipts and static inspection, not every nested trace or every possible entrypoint.

Stop rule: **B7(d)**—the remaining questions require a blind examiner, a separately specified authority model, missing source evidence, or pilot participation. The audit also used its four residual variations. Do not convert those gaps into failures or passes. No new external standing, accreditation, market validation, or method superiority follows.

## References

- [Exact public tag](https://github.com/RecomputableEvidence/lexiform-research/tree/lexiform-research-baseline-v0.1.2); [exact commit](https://github.com/RecomputableEvidence/lexiform-research/commit/9c1ccdd32ed0d3e130f173eaed2a10e26457abdb). Primary artifact: tagged `README.md`, `registry/experiments.json`, both contracts, source checks, release gates, and sidecar records.
- [SLSA v1.2: Verifying artifacts](https://slsa.dev/spec/v1.2/verifying-artifacts), on digest binding versus provenance signature and trust expectations. No SLSA level assessed.
- [McKeeman, *Differential Testing for Software*](https://www.cs.tufts.edu/comp/150FP/archive/bill-mckeeman/DifferentailTesting.pdf), 1998, on comparison as a way to find candidate bugs; [SIGOPS, *Artifact evaluation, theory and practice*](https://www.sigops.org/2023/artifact-evaluation-theory-and-practice/), on evaluation/utility distinctions; [DEBS 2026 artifact guidance](https://2026.debs.org/acm-artifacts/), venue-specific archival requirements, not a badge award or eligibility ruling for this project.
- [Amsterdam Declaration](https://adore.software/) and [Sloan program page](https://sloan.org/programs/digital-technology/better-software-for-science), viewed for sustainability guidance, not funding assurances. The Sloan program explicitly says no new proposals are accepted.

**Companion outputs:** prioritized remediation plan; portable evidence packet with method records, raw logs, code and reviewer handoff. External sources were accessed on 2026-12-06 UTC. Repository-specific facts are audit observations, corroborated where possible by Git objects, registry hashes and executions—not asserted by the external guidance.
