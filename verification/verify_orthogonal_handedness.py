"""Exact rational certificates for the O(4) two-query discrimination bounds."""
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt, lcm
import numpy as np


def pairings(items):
    if not items:
        yield ()
    for j in range(1, len(items)):
        for tail in pairings(items[1:j] + items[j + 1:]):
            yield ((items[0], items[j]),) + tail


def brauer(n):
    indices = np.indices((4,) * (2 * n))
    matrices = []
    for pairs in pairings(tuple(range(2 * n))):
        mask = np.ones(indices.shape[1:], dtype=bool)
        for a, b in pairs:
            mask &= indices[a] == indices[b]
        matrices.append(mask.reshape(4**n, 4**n))
    return np.array(matrices, dtype=np.int64)


def positive_definite(integer_matrix):
    """Sylvester's criterion with fraction-free elimination."""
    a = np.array(integer_matrix, dtype=object)
    assert np.array_equal(a, a.T)
    denominator = 1
    for j in range(len(a)):
        pivot = a[j, j]
        assert pivot > 0, (j, pivot)
        rem = slice(j + 1, None)
        numerator = pivot * a[rem, rem] - np.outer(a[rem, j], a[j, rem])
        a[rem, rem] = numerator // denominator
        denominator = pivot


def trace_factor(a, dims, q):
    n = len(dims)
    return np.trace(a.reshape(dims + dims), axis1=q, axis2=n + q).reshape(
        a.shape[0] // dims[q], a.shape[1] // dims[q]
    )


def casimirs():
    left_x = np.array([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    left_y = np.array([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
    reflection = np.diag([-1, 1, 1, 1])
    left = [left_x, left_y, left_x @ left_y]
    right = [reflection @ a @ reflection for a in left]

    def casimir(generators):
        a = [sum(np.kron(np.kron(np.eye(4**j, dtype=int), m),
                         np.eye(4**(3-j), dtype=int)) for j in range(4))
             for m in generators]
        return -sum(m @ m for m in a)
    return casimir(left), casimir(right)


def twirled_difference():
    weights = (
        0,-34,-6,0,3,-3,0,17,3,3,-3,0,17,3,0,34,0,-4,-3,0,-2,-3,-2,0,0,-2,-3,-2,
        0,-3,6,4,0,-17,2,0,3,0,2,2,0,-17,0,2,3,3,2,0,-3,0,-2,0,0,0,3,0,4,-3,-4,
        0,-17,0,2,-3,-2,0,0,0,0,17,-4,0,3,0,4,2,0,3,0,-2,-3,3,4,0,-3,0,-4,0,0,
        0,0,2,-17,-2,0,-3,17,0,-4,3,4,0,0,0,0,
    )
    basis = brauer(4).reshape(-1, 256**2)
    integral_difference = np.array(weights) @ basis
    u2 = np.array([[1+1j, 1+1j, 0, 0], [-1-1j, 1+1j, 0, 0],
                   [0, 0, -2j, 0], [0, 0, 0, 2]])
    v = np.kron(u2.ravel(), u2.ravel())
    # This is eight times the untwirled real skew part of Delta/i.
    initial = np.outer(v, v.conj()).imag.astype(np.int64)
    # Orthogonal projection onto the span of invariant tensor pairings.
    assert np.array_equal(basis @ integral_difference, 45 * (basis @ initial.ravel()))
    return integral_difference.reshape(256, 256)


def skew_sectors(difference):
    i = np.eye(256, dtype=np.int64)
    lcas, rcas = casimirs()

    def polynomial(c, j):
        if j == 0:
            return (c - 8*i) @ (c - 24*i), 192
        if j == 1:
            return c @ (24*i - c), 128
        return c @ (c - 8*i), 384

    result = []
    for l, r in [(0, 0), (1, 0), (1, 1), (2, 0)]:
        lp, ld = polynomial(lcas, l)
        rp, rd = polynomial(rcas, r)
        nm = lp @ rp @ difference
        dn = ld * rd * 360
        if l != r:
            opp_left, _ = polynomial(lcas, r)
            opp_right, _ = polynomial(rcas, l)
            nm += opp_left @ opp_right @ difference
        common = gcd(dn, gcd(*nm.ravel().tolist()))
        result.append((nm // common, dn // common))
    common = lcm(*(d for _, d in result), 360)
    assert np.array_equal(sum(m * (common // d) for m, d in result),
                          difference * (common // 360))
    return result


def interval(which, sectors):
    b2 = brauer(2)
    causal_basis = [np.eye(16, dtype=np.int64), b2[2], b2[0]]
    if which == 'parallel':
        xs = (96241972906437, -53262902816190, 168295011190442)
        xd = 2000000000000000
        rho = sum(x * m for x, m in zip(xs, causal_basis))
        assert np.trace(rho) == xd
        x = np.kron(np.eye(4, dtype=np.int64), rho).reshape((4,)*6)
        x = x.transpose(1, 0, 2, 4, 3, 5).reshape(64, 64)
    else:
        b3 = brauer(3)
        b3 = b3 + b3.transpose(0, 2, 1)
        indices = (0, 1, 2, 3, 4, 6, 7, 8, 10, 11, 14)
        xs = (-35166962959321, -3198250738125, 58611017395724, -36317472681935,
              56467573824264, 17871108910314, 3483329983412, 889889855956,
              -1573867000757, -361308685699, -2438044152879)
        xd = 1000000000000000
        x = sum(c * b3[i] for i, c in zip(indices, xs))
    positive_definite(x)
    assert np.array_equal(4 * trace_factor(x, (4, 4, 4), 0),
                          xd * np.eye(16, dtype=np.int64))
    t = np.kron(np.eye(4, dtype=np.int64), x)

    fs = []
    for (aj, _), (ak, _) in combinations(sectors, 2):
        assert not np.any(aj @ t @ ak)
    pieces = []
    for (matrix, den), multiplicity in zip(sectors, (1, 6, 9, 10)):
        n = matrix @ t
        nn = n.astype(object)
        scalar = -np.sum(nn * nn.T) // (2 * multiplicity)
        assert scalar > 0
        assert np.array_equal(nn @ nn @ nn, -scalar * nn)
        smallest = isqrt((scalar * 10**30) // ((den * xd)**2))
        fi = Fraction(smallest, 10**15)
        fs.append(multiplicity * fi)
        # Partial trace of -D_j T D_j / fi. Keep denominators explicit.
        pieces.append((-trace_factor(n @ matrix, (4, 64), 0).astype(object) *
                       fi.denominator, den**2 * xd * fi.numerator))
    lower = Fraction(1, 2) + sum(fs) / 2
    wd = lcm(*(d for _, d in pieces))
    wn = sum(n * (wd // d) for n, d in pieces)
    if which == 'parallel':
        v = Fraction(1061276929049500, 10**15)
        w = trace_factor(wn, (4, 4, 4), 1)
        slack = v.numerator * wd * np.eye(16, dtype=int).astype(object) - v.denominator * w
    else:
        ys = (245218572594070, 9462267047876, 428688356583560)
        yd = 10**15
        y = sum(c * a for c, a in zip(ys, causal_basis))
        yy = np.kron(np.eye(4, dtype=int), y).astype(object)
        slack = wd * yy - yd * wn
        v = Fraction(int(np.trace(y)), 4 * yd)
    positive_definite(slack)
    upper = Fraction(1, 2) + v/4
    assert lower <= upper
    return lower, upper


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run this verifier without Python -O so its checks are enabled.')
    d = skew_sectors(twirled_difference())
    for regime in ['parallel', 'adaptive']:
        lb, ub = interval(regime, d)
        print(regime, lb, ub)
        print(f'  approximately [{float(lb):.15f}, {float(ub):.15f}]')
