# Changelog

## Version 2.3.0 — corrective release (2026-12-03)

- Replace N9's unsupported numerical enclosure with exact rational cubic endpoint propagation, polygon scaling and signed Richardson weights.
- Certify the ideal finite approximant and the actual stored binary output separately, using independent Machin bounds and an explicit Taylor remainder.
- Add an independent numerical accuracy acceptance policy and normal/adverse regression tests. Author execution: 16/16 parameter cases, 5/5 test groups and 9/9 full checks passed.
- Revise the report generator and document the distinction between finite approximants and the limiting constant.
- Preserve the v2.2.0 release and DOI. Independent mathematical reassessment accepted checkpoint 2279b065c81c7e533596789f2648191f802b244e. Final release metadata and packaging are separate from the reviewed candidate; downstream citation reconciliation remains separate.


## Repository maintenance — 2026-11-30 (no manuscript, result or licence changes)

- `CITATION.cff` author set to the prospective convention "C. Wayne Baker". Manuscript bylines are unchanged.
- Added `.gitattributes` (`* -text`) so checkouts reproduce the committed bytes on every platform, matching the policy of `nseries-lean-verification`.
- Preserved the previous `SHA256SUMS.txt` unchanged as `SHA256SUMS_historical_pre-2026-11-30.txt`. Generated a new active `SHA256SUMS.txt` over every tracked file except itself, hashing committed (index) bytes with `nseries-lean-verification/tools/make_sha256sums.py` (run unchanged).
- `PACKAGE_MANIFEST.json` is the v2.2.0 release-package record and is left unchanged as historical. Before this change it already differed from the repository in `CITATION.cff` and `README.md`.

## Version 2.2.0 — 2026-08-27

- Added check N9: an intended a priori enclosure (its implemented numerical bound was subsequently found defective; see v2.3.0) for the final N-series Richardson diagonal.
- N9 combines the sine Taylor alternating-series remainder bound, the tableau's fixed data-independent linear weights, and propagated cubic-root bracket widths.
- The internal last-diagonal delta is retained as a diagnostic only, not a rigorous error bound.
- Verification count updated from eight to nine; canonical result is 9/9 PASS.
- Regenerated the synchronized report and repository metadata for Version 2.2.


## Version 2.1 — 2026-07-12

- Replaced heuristic cubic-root selection with a proved sign-changing bracket.
- Separated the oracle-free construction module from the verification module.
- Replaced near-tautological comparisons with direct residuals, explicit
  truncation bounds, or finite two-sided enclosures.
- Recorded eight passing cross-domain consistency checks at 120 decimal digits.
- Added the full construction source, verification source, and canonical output
  log as appendices.
- Added a synchronized report builder and repository-level reproducibility files.
