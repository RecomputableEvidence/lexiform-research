# Independent review handoff — LexiFORM v0.1.2

Use two roles. **Blind specification reviewer:** receive only the genuine normative contract and this brief’s design constraints, not the audit, historical fixtures, implementation or probe outputs. Freeze expected outcomes and unresolved interpretations before unblinding. **Artifact reviewer:** receives this packet and checks exact replay and evidence boundaries. Having followed this packet is not itself independent normative review.

## Artifact route

From a disposable environment, fetch the pinned source. Inspect all executable inputs before running them; use a clean environment and restrict network during replay. `python` below means Python 3.10+ (use `python3` or `py -3` if appropriate). Use default native checkout behavior during the raw release check. A local checkout differing only by line endings in those paths is not a failure of the experiment-archive digest.

```sh
git clone --depth 1 --branch lexiform-research-baseline-v0.1.2 https://github.com/RecomputableEvidence/lexiform-research.git
cd lexiform-research
git rev-parse HEAD
git status --porcelain=v1
python tools/verify_sources.py
python tools/publish_existing_repo.py
python tools/reproduce_one.py --experiment LC-EXP-009 --timeout 180
python tools/reproduce_one.py --experiment LC-EXP-012 --timeout 180
python tools/reproduce_one.py --experiment LC-EXP-013 --timeout 180
python /path/to/packet/data/scoped-probe.py .
```

The publisher command shown is read-only; **do not add `--publish`**. Expected commit: `9c1ccdd32ed0d3e130f173eaed2a10e26457abdb`. Use your actual checkout and evidence paths; keep logs outside the clone. For original PXP, extract the tagged `examinations/LC012-LC013-PXP002/*.zip` in a disposable directory, verify its `SHA256SUMS.txt`, compare the included two ZIP digests with the tagged originals and run `python reproduce_offline.py` there. Reviewers should verify the evidence ZIP’s own `SHA256SUMS.txt` before using it; the audit ZIP is separate from PXP.

## Blind route and reconciliation

Freeze a hash and timestamp for the policy, fixtures and expected **full** ATOM/LINK projections. Include controlled pairs for link kind, target, scope, effective interval, review-time authority and changing evidence visibility. Record any underdetermined case rather than choosing an answer afterward. Do not require revocation events of an unextended LC013 ledger. After unblinding, produce the following JSON-shaped record, or the same fields in Markdown:

```text
reviewer / role / conflict disclosure / blinded materials and when unblinded
input commit and archive digests / OS + Python / commands / exits / elapsed time
frozen normative version + fixture hash / expectation / observed full projection
per-case outcome: reobserved | contradicted | underspecified | blocked | not checked
source path and evidence timestamp / proposed action / scope / unresolved dependencies
```

Return through any chosen platform as a file, without credentials, private ledger material or personal data. Reconcile by case and object hash, retaining dissent and adverse findings; do not majority-vote expected semantics or revise an expectation without a separately labeled successor. No review has been commissioned or received.
