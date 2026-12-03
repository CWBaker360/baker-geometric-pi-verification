# R8-CR-01 — corrective release checkpoint (2026-12-03)

Status: candidate; not a released version. Execution evidence supplied by author from Windows, at commit 4b18e4ae74825d754f7bcd41eddaed4ddfd478d5.

## Governing evidence
- Reviewed v2.2.0 ZIP SHA-256: 773bf600806af5a0a1e31c099781b10d2d21cd9c08ca3d8cdebb7c2efb700421 (matches independent review).
- Independent rational certificate ZIP SHA-256: 9cda6cb9410cf98c612cd9b5d9192b435192048dc702569dfe13e13712f26f4e (recorded, provenance comparison pending).
- Initial corrective checkpoint ZIP SHA-256: f4468d6adccf3bcd2e353affad879d7395279f7283b85408f26590f2bfb1aff5.
- Author's integrated regression manifest SHA-256: 92ce745d5cced8731ee81be83667115be3905bf49198a9930139f8b0650a8795 (reported, not independently checked against bytes).

## Execution
120 decimal digits, 11 levels, 524-bit certificate grid: 9/9 checks PASS.
Ideal signed residual between 2.624604694196065178e-81 and 2.624604694196065179e-81.
Stored binary signed residual between 2.624604694196050533e-81 and 2.624604694196050534e-81.
Numerical error upper bound 1.464519703680535e-95 (rounded upward).
Total error upper bound 3.374903894074854720e-81 (rounded upward).

## Draft erratum
The v2.2.0 N9 implementation incorrectly used the maximum local chord-root bracket width as a bound for each polygon input error, without cumulative propagation or polygon scaling. It also used a heuristic roundoff reserve. This invalidates the claimed rigor of that implemented enclosure, not the underlying cubic construction or the observed numerical agreement. The corrective branch encloses the ideal approximant using monotone rational root intervals and exact signed interpolation weights, and independently bounds the actual stored binary output using its exact rational representation. The original eight other checks remain numerical corroboration. Neither finite approximant equals pi; the limiting identity is distinct.

## Outstanding
Independent certificate provenance and code comparison, adverse-case tests, manuscript and output rebuild, full release manifests, downstream audit, and independent review. Do not publish or tag as a completed release on the strength of this checkpoint alone.

## Strengthened regression checkpoint
Author Windows execution at d896cb1df9fd682498f94faf5a6e5b673f88c471: five test groups PASS in 1.876 s; 16/16 normal parameter combinations (80,120,160,200 dps; 3,5,8,11 levels), eight corrupted outputs rejected, six nonfinite outputs rejected; full default suite 9/9 PASS. Numerical acceptance budget 10^(-90) at 120 dps is a policy threshold, not a rounding theorem. Reported SHA-256 values (not independently checked against bytes):
- manifest: bad4c3f076d127d127728b6d3f20aa3a55de18a57da2607e3659b6e14c221fe9
- output: 1f95e159c9b36d5d21dfc756d13873bcc5544371cba4429f11b35f0c32394d20
- CSV: 63ff9efb93bab0699cbc2802fc747b58dd67b8017f51651ef01e6fcad46e5ee5
- summary: b030d81b74a8b1e458018d59d8c65cb5ca8e00ec47ec9e8d1393eb941c87d10b
