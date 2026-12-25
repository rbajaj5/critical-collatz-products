"""Reconstruct the 509-step rational orbit and recover cut values by Cramer's rule.

Run with Python 3. No imports from the search program are needed.
"""
from fractions import Fraction
from itertools import combinations


def block(length, weight, upper):
    # A wrap in the modular walk increments the floor (or ceiling for upper).
    offset = length - 1 if upper else 0
    return tuple(int((offset + t * weight) % length >= length - weight)
                 for t in range(length))


def vector(bits):
    # Compose the prescribed branches as (slope*x + constant) / 2**len(bits).
    slope, constant = 1, 0
    for bit in reversed(bits):
        constant = 2 * constant + bit * slope
        slope *= 1 + 2 * bit
    return (1 << len(bits)) - slope, constant


def valuation(x):
    assert x
    return (x & -x).bit_length() - 1


def verify(upper):
    a, b = block(65, 41, upper), block(46, 29, upper)
    da, na = vector(a)
    db, nb = vector(b)
    det = da * nb - db * na
    assert da > 0 and db > 0 and len(a)*sum(b) - len(b)*sum(a) == -1
    assert det == -(2**45 * 3**40 if upper else 2**64 * 3**29)
    blocks = (a, a, b, a, b, a, a, b, b)
    bits = sum(blocks, ())
    n, k = len(bits), sum(bits)
    assert (n, k) == (509, 321) and 3**k < 2**n < 3**(k + 1)
    D, N = vector(bits)
    start = x = Fraction(N, D)
    assert 0 < x and x.denominator == D and D.bit_length() == 507

    # Run the actual parity rule and check least period as well as closure.
    orbit = set()
    cuts = []
    for word in blocks:
        A, rem = divmod(D * nb - db * x.numerator, det)
        assert rem == 0 and A > 0
        cuts.append(A)
        for expected in word:
            assert x.denominator == D and x not in orbit
            orbit.add(x)
            bit = x.numerator % 2
            assert bit == expected
            x = ((1 + 2 * bit) * x + bit) / 2
    assert x == start and len(orbit) == n and len(set(cuts)) == 9

    def certificate(z):
        return (D << valuation(z)) // abs(z)

    differences = [u - v for u, v in combinations(cuts, 2)]
    best = max(map(certificate, differences))
    assert max(map(valuation, differences)) == 222
    A0, A1, A2, A3, _ = [v for v, word in zip(cuts, blocks) if word == a]
    # Verify cancellation through p=2 and the surviving p=3 exponent.
    gaps = (0, 1, 1, 0, 2)
    assert blocks == sum(((a,) + (b,) * g for g in gaps), ())
    totals = [[sum((2 * gaps)[i:i+p]) for i in range(4)] for p in range(5)]
    assert all(sorted(t[:2]) == sorted(t[2:]) for t in totals[:3])
    assert totals[3] == [2, 2, 3, 2] and 4*65 + min(totals[4])*46 > 287
    Z = A0 + A1 - A2 - A3
    assert valuation(Z) == 287
    assert (best.bit_length(), certificate(Z).bit_length()) == (289, 355)
    assert best < certificate(Z) <= start.denominator
    print('upper' if upper else 'lower', 'period', len(orbit),
          'v2(Z)', valuation(Z), 'bits (pair, four cuts, q)',
          best.bit_length(), certificate(Z).bit_length(), start.denominator.bit_length())
    return cuts


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable checks.')
    lower = verify(False)
    upper = verify(True)
    assert lower == upper
