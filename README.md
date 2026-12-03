# Cross-Domain Numerical Consistency Checks for Baker's Geometric Constant pi_g

**Author:** Wayne Baker  
**Report date:** December 3, 2026  
**Version:** 2.3.0  
**Status:** Corrective release

This repository contains the paper, algebraic construction module, verification
suite, numerical ledgers, and report builder for:

> **Cross-Domain Numerical Consistency Checks for Baker's Geometric Constant pi_g**

## v2.3.0 corrective release

The December 2, 2026 independent review reproduced all nine v2.2.0 numerical checks but identified an unsupported N9 numerical enclosure: a maximum chord-root bracket width was used without cumulative propagation or polygon scaling, and a heuristic floating-point reserve was included. Numerical reproducibility is not proof of that enclosure.

The corrective branch adds `n9_rational_certificate.py` and replaces the N9 acceptance calculation with exact rational endpoint propagation, exact signed interpolation weights, a Taylor truncation bound and an independent Machin comparison of the stored binary output. Run the standalone certificate and then the full suite. The first eight checks remain numerical corroboration, not fully certified interval implementations. Numeric summary fields are display approximations; the N9 details contain outward-rounded certificate endpoints.

The original v2.2.0 report, archived outputs and Zenodo deposit remain historical evidence. The mathematical correction was independently accepted at checkpoint `2279b065c81c7e533596789f2648191f802b244e` on December 3, 2026. See [the erratum and review record](docs/erratum_v2.2.0.md). Final release packaging is distinct from the reviewed candidate. Downstream citation reconciliation is a separate task.

## Zenodo publication

Historical v2.2.0 DOI: [10.5281/zenodo.22128084](https://doi.org/10.5281/zenodo.22128084)

The Zenodo deposit identifies the version 2.2.0 numerical-consistency report. This repository supplies the source, independent construction and verification modules, output ledgers, and report builder. The numerical suite supplies corroborative checks; it is not a standalone proof of equality of the constructed constant with classical pi.

## Read the report

- [`paper/pi_g_verification_report.pdf`](paper/pi_g_verification_report.pdf)
- [`paper/pi_g_verification_report.tex`](paper/pi_g_verification_report.tex)

## Construction

The construction begins with the exact hexagon half-chord seed

\[
c_0=\frac12,
\]

then selects the unique small positive root of

\[
4u^3-3u+c=0
\]

inside the certified interval \((0,c/2)\). The polygon sequence is

\[
P_L=6\cdot 3^L c_L.
\]

A scale-3 even-power Richardson table is then applied, with the final entry
selected deterministically. Classical pi is not consulted during construction
or candidate selection.

## Verification suite

After pi_g is fixed, nine declared checks are evaluated:

- Gaussian integral with an analytic tail enclosure
- central-binomial Basel series with an explicit tail bound
- Euler-transformed Gregory-Leibniz series
- finite Wallis enclosure
- Robbins-Stirling two-sided bounds
- Gamma at one half
- Euler's identity
- Euler's reflection formula at three rational arguments
- Richardson-tableau exact-rational enclosure using cubic endpoint intervals, polygon scaling, exact signed weights, Taylor remainders and stored binary output certification

All nine checks pass at 120-decimal-digit working precision. The first eight are numerical corroboration; N9 is an exact-rational certificate.

## Claim boundary

These computations are reproducible numerical consistency evidence. They do
not prove that pi_g equals pi. The special-function checks are library-level
cross-domain checks and are not asserted to be algorithmically independent of
the numerical library's implementation of pi.

## Run the suite

From the repository root:

```bash
python verify_pi_g_identities.py --output-dir output
```

## Rebuild the report

```bash
python build_pi_g_report.py --compile
```

The builder reruns the verification suite, synchronizes the four Python listings
and canonical output log embedded in the LaTeX report, and compiles the PDF.

## Repository structure

```text
.
├── README.md
├── CITATION.cff
├── REPRODUCIBILITY.md
├── LICENSE_CODE
├── LICENSE_CONTENT.md
├── LICENSE_NOTICE.md
├── CHANGELOG.md
├── REQUIREMENTS.txt
├── PACKAGE_MANIFEST.json
├── SHA256SUMS.txt
├── .gitignore
├── n9_rational_certificate.py
├── test_n9_rational_certificate.py
├── package_corrective_candidate.py
├── pi_g_construction.py
├── verify_pi_g_identities.py
├── build_pi_g_report.py
├── paper/
│   ├── pi_g_verification_report.tex
│   ├── pi_g_verification_report.pdf
│   └── README.md
├── output/
│   ├── pi_g_verification_manifest.json
│   ├── pi_g_verification_output.txt
│   ├── pi_g_verification_results.csv
│   ├── pi_g_verification_summary.txt
│   └── README.md
├── scripts/
│   └── README.md
└── docs/
    ├── abstract.md
    ├── claim_boundary.md
    ├── repository_description.md
    └── github_upload_checklist.md
```

## License

Python code is licensed under the MIT License. The paper, LaTeX source, documentation, and other non-code content are licensed under CC BY 4.0. See `LICENSE_NOTICE.md` for details.
