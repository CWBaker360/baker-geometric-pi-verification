# v2.3.0 final-release checklist

- [ ] Preserve the historical v2.2.0 release and DOI.
- [ ] Preserve the independently reviewed checkpoint `2279b065c81c7e533596789f2648191f802b244e` and its original candidate archive (SHA-256 `02e9764423fb03b2ac9dd1030f05d4a4f751ca1ef5e5e97dee7e03096188f7ff`).
- [ ] Verify the reviewed candidate archive against that Git tree before final packaging.
- [ ] Confirm final version metadata and the erratum.
- [ ] Confirm the 26-page reviewed candidate report and the final report's matching LaTeX source; inspect final page count after rebuilding.
- [ ] Confirm all six root-level Python scripts and four canonical output ledgers are present.
- [ ] Regenerate and verify the final package manifest and SHA-256 ledger.
- [ ] Record final commit and archive digest separately from the reviewed candidate.
- [ ] Attach the final archive to the GitHub release and deposit the same bytes as a new Zenodo version.
- [ ] Reconcile downstream references to the superseded N9 claim.
