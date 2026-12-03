#!/usr/bin/env python3
"""Normal and adverse-case regression tests for the corrective N9 implementation."""
import unittest
from dataclasses import replace
from fractions import Fraction as Q
from mpmath import mp
from pi_g_construction import compute_pi_g
from verify_pi_g_identities import check_richardson_enclosure
from n9_rational_certificate import root_bracket, weights, certificate, outward


class N9Regression(unittest.TestCase):
    def test_normal_matrix(self):
        for d in (80, 120, 160, 200):
            for n in (3, 5, 8, 11):
                with self.subTest(dps=d, levels=n), mp.workdps(d):
                    c = compute_pi_g(level_count=n, work_dps=d)
                    self.assertTrue(check_richardson_enclosure(c).passed)
                    print(f"normal {d} dps / {n} levels: PASS", flush=True)

    def test_corrupted_outputs(self):
        with mp.workdps(120):
            for n in (3, 11):
                c = compute_pi_g(level_count=n, work_dps=120)
                for delta in ("1e-80", "-1e-80", "0.01", "-0.01"):
                    with self.subTest(levels=n, delta=delta):
                        wrong = replace(c, value=c.value + mp.mpf(delta))
                        self.assertFalse(check_richardson_enclosure(wrong).passed)
                for value in (mp.nan, mp.inf, -mp.inf):
                    with self.subTest(levels=n, value=str(value)):
                        with self.assertRaises(ArithmeticError):
                            check_richardson_enclosure(replace(c, value=value))

    def test_budget_boundary(self):
        for d in (80, 120):
            with mp.workdps(d):
                c = compute_pi_g(level_count=11, work_dps=d)
                tau = mp.mpf(10)**(-(d-30))
                for sign in (-1, 1):
                    for factor, expected in (("0.999", True), ("1.001", False)):
                        wrong = replace(c, value=c.value + sign*mp.mpf(factor)*tau)
                        with self.subTest(dps=d, sign=sign, factor=factor):
                            self.assertEqual(check_richardson_enclosure(wrong).passed, expected)

    def test_ideal_containment_rejects(self):
        from unittest.mock import patch
        with mp.workdps(120):
            c = compute_pi_g(level_count=11, work_dps=120)
            (a,b),(p,q),_ = certificate(11, 524)
            # A deliberately shifted reference makes the independent ideal
            # containment fail without altering the numerical budget check.
            shift = Q(1, 10**79)
            with patch("n9_rational_certificate.certificate",
                       return_value=((a,b),(p+shift,q+shift),(p+shift-b,q+shift-a))):
                self.assertFalse(check_richardson_enclosure(c).passed)

    def test_default_residual_window(self):
        with mp.workdps(120):
            c = compute_pi_g(level_count=11, work_dps=120)
            (a,b),(p,q),(lo,hi) = certificate(11,524)
            sign, mantissa, exponent, _ = c.value._mpf_
            actual = Q((-1)**sign * int(mantissa)) * Q(2)**int(exponent)
            for lower, upper in ((lo,hi),(p-actual,q-actual)):
                self.assertTrue(Q(2624,10**84) < lower <= upper < Q(2625,10**84))

    def test_exact_root_brackets(self):
        for c in (Q(1,2), Q(1,3), Q(1,1000)):
            lo, hi = root_bracket(c, 80)
            self.assertLessEqual(hi-lo, Q(1,2**80))
            self.assertGreaterEqual(4*lo**3-3*lo+c, 0)
            self.assertLessEqual(4*hi**3-3*hi+c, 0)

    def test_interval_and_rounding(self):
        for n in (3, 5, 8, 11):
            a, p, r = certificate(n, 440)
            self.assertLessEqual(a[0], a[1])
            self.assertLessEqual(p[0], p[1])
            self.assertEqual(r, (p[0]-a[1], p[1]-a[0]))
        for x in (Q(1,3), Q(-1,3), Q(0), Q(1,8)):
            self.assertLessEqual(Q(outward(x, 8)), x)
            self.assertGreaterEqual(Q(outward(x, 8, True)), x)

    def test_moments(self):
        for n in (3, 5, 8, 11):
            w = weights(n)
            for k in range(n):
                self.assertEqual(sum(w[j]*Q(1,9**(j*k)) for j in range(n)), int(k==0))

if __name__ == "__main__":
    unittest.main(verbosity=2)
