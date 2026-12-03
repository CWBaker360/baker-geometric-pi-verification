# Erratum to v2.2.0 — N9 numerical enclosure

Historical version DOI: 10.5281/zenodo.22128084.

The v2.2.0 N9 implementation used a maximum local chord-root bracket width as a polygon input error without accounting for inherited root uncertainty or polygon scaling. Its floating-point reserve was heuristic. The claimed enclosure of the implemented output was therefore insufficiently justified. The underlying construction and reproduced numerical values are not thereby invalidated.

Version 2.3.0 replaces that certification with exact rational monotone root interval propagation, exact polygon scaling, signed Richardson weights, Taylor remainder and Machin bounds, and exact conversion of the stored binary value. Ideal containment and numerical accuracy are checked independently. The other eight checks remain numerical corroboration. Neither finite value is asserted to equal pi.

## Review record

On December 3, 2026, Claude and Academia Co-scientist independently recommended mathematical acceptance of checkpoint `2279b065c81c7e533596789f2648191f802b244e`. Academia, which identified the original defect, independently derived the weights and rational intervals and tested exact neighbors of the acceptance boundaries. Both reviewers reproduced the full 9/9 suite and 8/8 regression groups and verified the Git-tree manifests. Academia did not recompile the PDF or perform formal proof-assistant or security verification. Neither reviewer authenticated the candidate ZIP bytes. The author-reported candidate digest is `02e9764423fb03b2ac9dd1030f05d4a4f751ca1ef5e5e97dee7e03096188f7ff`.

Final release metadata and packaging are separate from that reviewed checkpoint. The final archive must be verified and identified separately. Historical archive provenance and downstream citation reconciliation are distinct from mathematical closure of N9.
