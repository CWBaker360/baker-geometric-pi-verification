#!/usr/bin/env python3
"""Exact rational enclosure of the ideal triadic Richardson approximant.
No floating-point arithmetic is used in the certificate. The Machin comparison
is performed only after the oracle-free approximant interval is constructed.
"""
from fractions import Fraction as Q


def root_bracket(c, bits):
    if not (0 < c <= Q(1, 2)) or bits < 2:
        raise ValueError('invalid root domain or grid precision')
    d = 1 << bits
    a, b = 0, d // 4
    p, q = c.numerator, c.denominator
    while b - a > 1:
        m = (a + b) // 2
        sign = q * (4*m**3 - 3*m*d*d) + p*d**3
        if sign > 0:
            a = m
        elif sign < 0:
            b = m
        else:
            return Q(m, d), Q(m, d)
    return Q(a, d), Q(b, d)


def weights(n):
    if n < 1:
        raise ValueError('positive level count required')
    x = [Q(1, 9**j) for j in range(n)]
    w = []
    for j in range(n):
        v = Q(1)
        for k in range(n):
            if k != j:
                v *= -x[k] / (x[j] - x[k])
        w.append(v)
    for k in range(n):
        if sum(w[j]*x[j]**k for j in range(n)) != int(k == 0):
            raise ArithmeticError('moment identity failed')
    return w


def approximant(n=11, bits=440):
    if bits < 2 or n < 1:
        raise ValueError('invalid parameters')
    lo = hi = Q(1, 2)
    lower = upper = Q(0)
    for j, w in enumerate(weights(n)):
        scale = 6*3**j
        a, b = scale*lo, scale*hi
        lower += min(w*a, w*b)
        upper += max(w*a, w*b)
        if j+1 < n:
            lo = root_bracket(lo, bits)[0]
            hi = root_bracket(hi, bits)[1]
            if lo == 0:
                raise ArithmeticError('grid precision insufficient for next level')
    return lower, upper


def atan_bounds(q, n):
    s = sum((Q((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(n)), Q(0))
    t = s + Q((-1)**n, (2*n+1)*q**(2*n+1))
    return min(s,t), max(s,t)


def pi_bounds():
    a,b = atan_bounds(5,120)
    c,d = atan_bounds(239,40)
    return 16*a-4*d, 16*b-4*c


def certificate(n=11, bits=440):
    a,b = approximant(n,bits)
    p,q = pi_bounds()
    return (a,b), (p,q), (p-b,q-a)


def outward(x, places, upper=False):
    d = 10**places
    k = -((-x.numerator*d)//x.denominator) if upper else x.numerator*d//x.denominator
    sign = '-' if k < 0 else ''
    k = abs(k)
    return f'{sign}{k//d}.{k%d:0{places}d}'


def main():
    (a,b),(p,q),(lo,hi) = certificate()
    if not Q(2624,10**84) < lo <= hi < Q(2625,10**84):
        raise ArithmeticError('default residual regression failed')
    if not b-a < Q(1,10**124):
        raise ArithmeticError('default interval width regression failed')
    print('Exact moment identities: PASS (degrees 0..10)')
    print('Ideal residual regression: PASS')
    print('Ideal interval width < 1e-124: PASS')
    print('Residual / 1e-81:', outward(lo*10**81, 18), outward(hi*10**81, 18, True))
    print('Approximant interval width / 1e-125:', outward((b-a)*10**125, 12, True))
    print('Machin interval width / 1e-169:', outward((q-p)*10**169, 12, True))
    print('Scope: ideal finite approximant only; rounded mpmath output not certified here.')

if __name__ == '__main__':
    main()
