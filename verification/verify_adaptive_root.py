"""Exact verification for the adaptive two-call orientation test.

Run with Python, NumPy, SymPy and mpmath.  Haar integration, spectral ranks,
and the positivity certificate use integer or rational arithmetic.  The final
sign of the outward derivative uses directed interval arithmetic.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm

from mpmath import iv
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix


DIMENSIONS = (1, 6, 9, 10)
CASIMIRS = (0, 4, 8, 12)


def matchings(sites):
    if not sites:
        yield ()
        return
    first = sites[0]
    for partner in sites[1:]:
        rest = tuple(site for site in sites[1:] if site != partner)
        for matching in matchings(rest):
            yield ((first, partner),) + matching


def brauer_matrices(k):
    indices = np.indices((4,) * (2 * k))
    result = []
    for matching in matchings(tuple(range(2 * k))):
        entry = np.ones((4,) * (2 * k), dtype=np.int64)
        for left, right in matching:
            entry *= indices[left] == indices[right]
        result.append(entry.reshape(4**k, 4**k))
    return np.array(result)


def casimir(k):
    result = np.zeros((4**k, 4**k), dtype=np.int64)
    for left, right in combinations(range(4), 2):
        generator = np.zeros((4, 4), dtype=np.int64)
        generator[left, right] = 1
        generator[right, left] = -1
        total = sum(
            np.kron(
                np.kron(np.eye(4**site, dtype=np.int64), generator),
                np.eye(4**(k - site - 1), dtype=np.int64),
            )
            for site in range(k)
        )
        result -= total @ total
    return result


def haar_difference():
    """Return the real skew part A of the Haar difference, as a fraction."""
    basis = brauer_matrices(4).reshape(105, -1)
    gram = basis @ basis.T
    scaled_unitary = np.array([
        [1 + 1j, 1 + 1j, 0, 0],
        [-1 - 1j, 1 + 1j, 0, 0],
        [0, 0, -2j, 0],
        [0, 0, 0, 2],
    ])
    vector = np.kron(scaled_unitary.ravel(), scaled_unitary.ravel())
    raw = (2 * np.outer(vector, vector.conj()).imag).ravel().astype(np.int64)
    overlaps = basis @ raw
    # A numerical solve only proposes the rational coefficients.
    guesses = [Fraction(float(x)).limit_denominator() for x in np.linalg.solve(gram, overlaps)]
    scale = lcm(*(guess.denominator for guess in guesses))
    weights = np.array([int(guess * scale) for guess in guesses], dtype=np.int64)
    assert np.array_equal(gram @ weights, scale * overlaps)
    return (basis.T @ weights).reshape(256, 256), 16 * scale


def spectra(numerator, denominator):
    """Project onto the Casimir sectors and verify the exact skew ranks."""
    identity = np.eye(256, dtype=np.int64)
    c4 = casimir(4)
    blocks = []
    for c, dimension in zip(CASIMIRS, DIMENSIONS):
        block, scale = numerator.copy(), denominator
        for other in (*CASIMIRS, 16, 24):
            if other != c:
                block = (c4 - other * identity) @ block
                scale *= c - other
            common = gcd(scale, int(np.gcd.reduce(block.ravel())))
            block //= common
            scale //= common
        assert (block + block.T == 0).all()
        square = block @ block
        squared_frequency, residue = divmod(-int(np.trace(square)), 2 * dimension)
        assert not residue and squared_frequency > 0
        assert (square @ block == -squared_frequency * block).all()
        blocks.append((block, scale))
    common_scale = lcm(denominator, *(scale for _, scale in blocks))
    reconstructed = sum(block * (common_scale // scale) for block, scale in blocks)
    assert np.array_equal(numerator * (common_scale // denominator), reconstructed)
    return blocks


def normalization_basis():
    pairs = brauer_matrices(3)
    selected = (0, 1, 2, 3, 4, 6, 7, 8, 10, 11, 14)
    basis = []
    for index in selected:
        matrix = pairs[index]
        basis.append(matrix if (matrix == matrix.T).all() else matrix + matrix.T)
    return np.array(basis)


def normalization_coefficients(ts, total=1):
    t1, t2, t3, t4, t5, t6, t7, t8 = ts
    return [
        -t1 - 2*t3, -2*t5 - t7, total/4 - t2 - 4*t4 - t6 - t8,
        t1, t2, t3, t4, t5, t6, t7, t8,
    ]


def quadratics(blocks, basis):
    lifts = [np.kron(np.eye(4, dtype=np.int64), matrix) for matrix in basis]
    matrices = []
    for dimension, (block, scale) in zip(DIMENSIONS, blocks):
        products = [block @ lift for lift in lifts]
        num = sp.Matrix([
            [-int(np.sum(left * right.T)) for right in products]
            for left in products
        ])
        matrices.append(num / (2 * dimension * scale**2))
    return matrices


def face_coordinates(coords):
    e, h, q, w, b, c, d = coords
    t4 = d - e - q/3
    t5 = h - t4
    t7 = q - t5 - w
    t6 = w - t7
    return [c - w/3, b + q/3, e, t4, t5, t6, t7, -t4-t5-t6-2*t7]


def normalized_radicands(total, coords):
    e, h, q, w, b, c, d = coords
    return [
        b*(e+h/3) - c*c,
        d*(total-4*b-4*d+4*e-4*h+28*q/3-8*w) - 4*(c+d+e+(q-w)/3)**2,
        (e+h)*(total-12*(e+h)) - 4*e*e,
        -h*q-w*w,
    ]


def optimizer(s, length):
    f = 1+2*s-s*s
    beta = (4*s*s-14*s+4)/(21-6*s)
    k = beta+2
    e = k*length/4
    h = (1-2*beta*length)/24-e
    q = -h*(10-4*s)/(7-2*s)**2
    w = h*(s-3)/(7-2*s)
    d = (q-w-s*h)/(3*(s-1))-e
    a = e+h/3
    return (e, h, q, w, a*(1+2*s), -a*s, d), f, beta, k


def reduced_problem(matrices):
    total = sp.Symbol('T')
    coords = sp.symbols('e h q w b c d')
    ts = face_coordinates(coords)
    a = sp.Matrix(normalization_coefficients(ts, total))
    rs = normalized_radicands(total, coords)
    scales = [16, sp.Rational(1, 9), sp.Rational(4, 81), sp.Rational(4, 225)]
    for mat, radicand, scale in zip(matrices, rs, scales):
        assert sp.expand((a.T @ mat @ a)[0] - radicand*scale) == 0

    s, length = sp.symbols('s length')
    ops, f, beta, k = optimizer(s, length)
    e, h, q, w, b, c, d = ops
    dpoly = 48*f+4*beta**2+12*k**2
    stationary_length = (
        3*(2*s-7)*(20*s**3-152*s**2+344*s-191)
        / (2*(40*s**5-732*s**4+4978*s**3-16081*s**2+24741*s-14332))
    )
    num, den = sp.fraction(sp.factor(stationary_length**2*dpoly-1))
    poly = sp.Poly(num/(-3), s)
    subs = dict(zip((total, *coords), (1, *ops)))
    # Candidate positive square roots, with a common sqrt(f) taken out.
    norm_roots = [(e+h/3), 2*d, length, h/(7-2*s)]
    for i, r in enumerate(rs):
        residual = sp.factor(r.subs(subs, simultaneous=True) - f*norm_roots[i]**2)
        if i == 2:
            assert sp.factor(residual - (1-length**2*dpoly)/48) == 0
        else:
            assert sp.factor(residual.subs(length, stationary_length)) == 0
    for coordinate in coords:
        derivative = sum(
            sp.Rational(weight)*sp.diff(rad, coordinate).subs(subs, simultaneous=True)/(2*root)
            for weight, rad, root in zip((2, 1, 1, sp.Rational(2, 3)), rs, norm_roots)
        )
        assert sp.factor(derivative.subs(length, stationary_length)) == 0
    return poly


def interval_and_positivity(poly, matrices, basis):
    iv.dps = 35
    lo, hi = '0.96972028327915012554', '0.96972028327915012555'
    assert poly.eval(sp.Rational(lo)) > 0 > poly.eval(sp.Rational(hi))
    s = iv.mpf([lo, hi])
    derivative = iv.mpf(0)
    for coefficient in poly.diff().all_coeffs():
        derivative = derivative*s + int(coefficient)
    assert derivative < 0
    length_numerator = 3*(2*s-7)*(20*s**3-152*s**2+344*s-191)
    length_denominator = 2*(40*s**5-732*s**4+4978*s**3-16081*s**2+24741*s-14332)
    assert length_numerator > 0 and length_denominator > 0 or length_numerator < 0 and length_denominator < 0
    _, f, beta, k = optimizer(s, 0)
    dpoly = 48*f + 4*beta**2+12*k**2
    coords, *_ = optimizer(s, 1/iv.sqrt(dpoly))
    e, h, q, w, b, c, d = coords
    assert h > 0 and d > 0 and e+h/3 > 0
    radicands = normalized_radicands(1, coords)
    assert all(radicand > 0 for radicand in radicands)
    x = face_coordinates(coords)
    coeffs = normalization_coefficients(x)
    slope = [0, 0, -1, 0, 0, 0, 0, 0, 0, 0, 1]
    normal_derivative = iv.mpf(0)
    for dimension, mat in zip(DIMENSIONS, matrices):
        z = iv.mpf(0)
        radicand = iv.mpf(0)
        for i, c1 in enumerate(coeffs):
            for j, c2 in enumerate(coeffs):
                rational = mat[i, j]
                qval = iv.mpf(int(rational.p))/int(rational.q)
                z += qval*c1*slope[j]
                radicand += qval*c1*c2
        normal_derivative += dimension*z/(2*iv.sqrt(radicand))
    assert normal_derivative < 0

    sample = np.array(
        [-363174727, 1129351476, 357422178, 69666599, 17797797, -31477340, -3613087, -48760882],
        dtype=np.int64,
    )
    scale = 10**10
    assert all(abs(t - iv.mpf(int(v))/scale) < iv.mpf('1.1e-10') for t, v in zip(x, sample))
    sample_coeffs = normalization_coefficients(sample, 4*(scale//4))
    sample_matrix = np.einsum('i,ijk->jk', np.array(sample_coeffs, dtype=np.int64), basis)
    identity = np.eye(64, dtype=np.int64)
    c3 = casimir(3)
    p_high_num = (c3 - 3*identity) @ (c3 - 9*identity)
    sample_shift = 72*sample_matrix + (scale//1000)*p_high_num - (72*scale//2000)*identity
    # Exact fraction-free Sylvester criterion.
    integer_matrix = DomainMatrix.from_Matrix(sp.Matrix(sample_shift.tolist()))
    pivots = integer_matrix.fflu()[2]
    assert all(pivots[i, i].element > 0 for i in range(64))
    zero = np.zeros(8, dtype=np.int64)
    for ai in range(8):
        unit = zero.copy()
        unit[ai] = 1
        matrix = np.einsum('i,ijk->jk', np.array(normalization_coefficients(unit, 0), dtype=np.int64), basis)
        expected = int(ai in (3, 4, 5, 7)) + 2*int(ai == 6)
        assert np.array_equal(matrix @ p_high_num, expected*p_high_num)
    assert np.all(sample_matrix @ p_high_num == 0)
    slope_norm_bound = sum(
        np.sum(np.abs(normalization_coefficients(unit, 0)))
        for unit in np.eye(8, dtype=np.int64)
    )
    # Each selected basis element is a sum of at most two Brauer matrices.
    # Bound the spectral norm by 64 times the largest absolute entry.
    assert 64*2*slope_norm_bound*1.1e-10 < 0.0005
    return (iv.sqrt(dpoly)+12-2*beta)/(48*iv.sqrt(f)) + iv.mpf('0.5')


def main():
    raw, denominator = haar_difference()
    blocks = spectra(raw, denominator)
    basis = normalization_basis()
    matrices = quadratics(blocks, basis)
    poly = reduced_problem(matrices)
    print('Isolating polynomial:', poly.as_expr())
    print('Adaptive worst-case success:', interval_and_positivity(poly, matrices, basis))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run this verifier without Python -O so its checks are enabled.')
    main()
