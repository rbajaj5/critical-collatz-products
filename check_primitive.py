"""Compare signed four-cut certificates with all pairs of block boundaries."""
from itertools import combinations, product
from math import gcd


def primitive(word):
    """A nonempty string or tuple is primitive iff it has no shorter period dividing its length."""
    n = len(word)
    return all(word != word[:d] * (n // d)
               for d in range(1, n // 2 + 1) if n % d == 0)


def block(length, weight, upper):
    lower = ''.join(str((i + 1) * weight // length - i * weight // length)
                    for i in range(length))
    return lower[::-1] if upper else lower


def v2(z):
    assert z
    return (z & -z).bit_length() - 1


def cut_value(rotation, weight):
    """Coefficient of V(a) at this cut, computed directly from the prefixes."""
    length_before = total = 0
    remaining = weight
    for symbol in rotation:
        if symbol == 'a':
            remaining -= 41
            total += (1 << length_before) * 3**remaining
            length_before += 65
        else:
            remaining -= 29
            length_before += 46
    assert remaining == 0
    return total


def matching_pairs(gaps, h):
    """Group pairs by multisets of gap totals, separately at each prefix length."""
    groups = {}
    for i, j in combinations(range(len(gaps)), 2):
        key = tuple(tuple(sorted(sum((gaps + gaps)[r:r + p]) for r in (i, j)))
                    for p in range(1, h))
        groups.setdefault(key, []).append((i, j))
    for pairs in groups.values():
        for (i, j), (r, t) in combinations(pairs, 2):
            # A shared cut cancels, leaving an ordinary pair difference.
            if len({i, j, r, t}) == 4:
                yield i, j, r, t


def check(gaps, upper):
    a, b = block(65, 41, upper), block(46, 29, upper)
    symbols = ''.join('a' + 'b' * gap for gap in gaps)
    bits = ''.join(a if x == 'a' else b for x in symbols)
    n, k = len(bits), bits.count('1')
    D = (1 << n) - 3**k
    if D <= 0 or (1 << n) >= 3**(k + 1) or not primitive(bits):
        return None

    N = 0
    for i, bit in enumerate(bits):
        if bit == '1':
            N = 3 * N + (1 << i)
    G = gcd(N, D)
    q = D // G
    values = [cut_value(symbols[i:] + symbols[:i], k) for i in range(len(symbols))]
    assert len(set(values)) == len(symbols) and all(z % G == 0 for z in values)

    def bound(z):
        return (D << v2(z)) // abs(z)

    best_pair = max(bound(x - y) for x, y in combinations(values, 2))
    assert best_pair <= q
    rows = [z for z, x in zip(values, symbols) if x == 'a']
    comparisons = wins = 0
    h = 3
    for i, j, r, t in matching_pairs(gaps, h):
        z = rows[i] + rows[j] - rows[r] - rows[t]
        if z == 0:
            continue
        assert v2(z) >= h * 65
        estimate = bound(z)
        assert estimate <= q
        comparisons += 1
        wins += estimate > best_pair

    if gaps == (0, 1, 1, 0, 2):
        z = rows[0] + rows[1] - rows[2] - rows[3]
        assert (n, k) == (509, 321) and v2(z) == 287
        assert max(v2(x - y) for x, y in combinations(values, 2)) == 222
        assert (best_pair.bit_length(), bound(z).bit_length(), q.bit_length()) == (289, 355, 507)
    return comparisons, wins


def main():
    assert not primitive((0, 1, 0, 1)) and not primitive("0101")
    assert primitive((0, 1, 0)) and primitive("010")
    lists = cases = comparisons = wins = 0
    for m in range(4, 9):
        for gaps in product(range(3), repeat=m):
            if sum(gaps) == 0 or not primitive(gaps):
                continue
            if any(gaps > gaps[i:] + gaps[:i] for i in range(1, m)):
                continue  # Use one representative per cyclic gap list.
            lower, upper = (check(gaps, flag) for flag in (False, True))
            assert lower == upper
            if lower is None:
                continue
            lists += 1
            for count, improved in (lower, upper):
                cases += 1
                comparisons += count
                wins += improved
    assert (lists, cases, comparisons, wins) == (1304, 2608, 11344, 646)
    print('Cyclic gap lists:', lists)
    print('Cases, nonzero four-cut comparisons, strict improvements:', cases, comparisons, wins)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable checks.')
    main()
