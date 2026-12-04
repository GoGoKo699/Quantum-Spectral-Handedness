"""Exact checks for the two-call qutrit bounds. Requires SymPy."""

from itertools import product

import sympy as sp


DIM = 3
I = sp.eye(DIM)
PAIRS = list(product(range(DIM), repeat=2))
TRIPLES = list(product(range(DIM), repeat=3))
PAIR_INDEX = {pair: index for index, pair in enumerate(PAIRS)}
TRIPLE_INDEX = {triple: index for index, triple in enumerate(TRIPLES)}
SWAP = sp.Matrix(9, 9, lambda i, j: int(PAIRS[i] == PAIRS[j][::-1]))
SYM = (sp.eye(9) + SWAP) / 2
ANTI = (sp.eye(9) - SWAP) / 2


def vectorize(matrix):
    return sp.Matrix(list(matrix))


def verify_circuit():
    encoder = sp.Matrix(9, 3, lambda r, k: sp.LeviCivita(k, *PAIRS[r]) / sp.sqrt(2))
    assert encoder.T * encoder == I

    generic = sp.Matrix(3, 3, sp.symbols("w0:9"))
    exterior = encoder.T * sp.kronecker_product(generic, generic) * encoder
    assert sp.expand(exterior - generic.cofactor_matrix()) == sp.zeros(3)

    phase = (-1 + sp.I * sp.sqrt(3)) / 2
    gate = sp.diag(1, 1, phase)
    for candidate in (gate, gate.H):
        tensor_gate = sp.kronecker_product(candidate, candidate)
        serial = vectorize(candidate**2) / sp.sqrt(3)
        encoded_operator = encoder.T * tensor_gate * encoder
        parallel = SWAP * vectorize(encoded_operator) / sp.sqrt(3)
        inverse_choi = candidate.det() * vectorize(candidate.H) / sp.sqrt(3)
        assert sp.simplify(parallel - inverse_choi) == sp.zeros(9, 1)
        overlap = sp.simplify((parallel.H * serial)[0])
        assert sp.simplify(overlap - sp.trace(candidate**3) / (3 * candidate.det())) == 0
        control_state = sp.Matrix([[1, overlap], [sp.conjugate(overlap), 1]]) / 2
        pauli_y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
        expectation = sp.simplify(sp.trace(control_state * pauli_y))
        assert expectation == (sp.sqrt(3) / 2 if candidate == gate else -sp.sqrt(3) / 2)


def verify_spectral_blocks():
    gate = sp.diag(sp.I, sp.I, -1)
    trace = sp.trace(gate)
    m = sp.im(trace**3)
    assert m == -2
    assert sp.simplify(sp.trace(gate**3) - trace**3 + 3 * abs(trace)**2 - 3) == 0

    units = [
        sp.Matrix(3, 3, lambda r, c: int((r, c) == (i, j)))
        for i, j in PAIRS
    ]
    traceless = [
        sp.diag(1, -1, 0) / sp.sqrt(2),
        sp.diag(1, 1, -2) / sp.sqrt(6),
    ]
    for i in range(DIM):
        for j in range(i + 1, DIM):
            u = units[PAIR_INDEX[i, j]]
            traceless.extend(((u + u.T) / sp.sqrt(2), -sp.I * (u - u.T) / sp.sqrt(2)))
    tensor_gate = sp.kronecker_product(gate, gate)
    singlet_plus = sp.trace(SYM * tensor_gate) / sp.sqrt(6)
    singlet_minus = sp.trace(ANTI * tensor_gate) / sp.sqrt(3)
    singlet_coefficient = 2 * sp.im(singlet_plus * singlet_minus.conjugate())
    assert sp.simplify(singlet_coefficient - 2 * m / sp.sqrt(18)) == 0
    adjoint_cross = 0
    for generator in traceless:
        induced = sp.kronecker_product(generator, I) + sp.kronecker_product(I, generator)
        plus = induced * SYM
        minus = induced * ANTI
        assert sp.simplify(sp.trace(plus**2)) == 5
        assert sp.simplify(sp.trace(minus**2)) == 1
        plus_coefficient = sp.trace(plus * tensor_gate) / sp.sqrt(5)
        minus_coefficient = sp.trace(minus * tensor_gate)
        adjoint_cross += plus_coefficient * minus_coefficient.conjugate()
    assert sp.simplify(sp.im(adjoint_cross) / 4 + m / (3 * sp.sqrt(5))) == 0

    # The input-sector weights are the eigenvalues of the normalized tester sum.
    multiplier = 1 / (2 * sp.sqrt(18))
    trace_norm_per_m = 2 * (2 / sp.sqrt(18) + 8 / (3 * sp.sqrt(5)))
    parallel_bias_per_m = sp.Rational(1, 36) + 2 / (9 * sp.sqrt(10))
    assert sp.simplify(multiplier * trace_norm_per_m / 4 - parallel_bias_per_m) == 0


def comb_basis():
    swap = sp.zeros(27)
    first_bell = sp.zeros(27)
    last_bell = sp.zeros(27)
    for j, (i2, o1, i1) in enumerate(TRIPLES):
        swap[TRIPLE_INDEX[i1, o1, i2], j] = 1
        if i2 == o1:
            for k in range(DIM):
                first_bell[TRIPLE_INDEX[k, k, i1], j] = 1
        if o1 == i1:
            for k in range(DIM):
                last_bell[TRIPLE_INDEX[i2, k, k], j] = 1
    product_left = swap * first_bell
    product_right = first_bell * swap
    return (sp.eye(27), swap, first_bell, last_bell, product_left + product_right,
            sp.I * (product_left - product_right))


def trace_first_factor(matrix):
    return sp.Matrix(9, 9, lambda i, j: sum(
        matrix[TRIPLE_INDEX[(k, *PAIRS[i])], TRIPLE_INDEX[(k, *PAIRS[j])]]
        for k in range(DIM)
    ))


def in_comb_order(matrix):
    return sp.Matrix([
        matrix[PAIR_INDEX[o2, o1], PAIR_INDEX[i2, i1]]
        for o2, i2, o1, i1 in product(range(DIM), repeat=4)
    ])


def verify_comb():
    basis = comb_basis()
    assert sp.Matrix.hstack(*(vectorize(matrix) for matrix in basis)).rank() == 6
    bell = vectorize(I) * vectorize(I).T
    assert [trace_first_factor(matrix) for matrix in basis] == [
        3 * sp.eye(9), sp.eye(9), sp.eye(9), 3 * bell, 2 * bell, sp.zeros(9)
    ]

    generator = sp.diag(1, -1, 0) / sp.sqrt(2)
    induced = sp.kronecker_product(generator, I) + sp.kronecker_product(I, generator)
    singlet = sp.Matrix.hstack(in_comb_order(SYM / sp.sqrt(6)), in_comb_order(ANTI / sp.sqrt(3)))
    adjoint = sp.Matrix.hstack(in_comb_order(induced * SYM / sp.sqrt(5)), in_comb_order(induced * ANTI))

    a, b, c, d, e = variables = sp.symbols("a b c d e", real=True)
    xi = sum((coefficient * matrix for coefficient, matrix in zip(variables, basis)), sp.zeros(27))
    theta = sp.kronecker_product(I, xi)
    h1, h8 = (sp.simplify(frame.T * theta * frame) for frame in (singlet, adjoint))
    assert h1 == sp.Matrix([
        [a + b + 2*c + 2*d + 4*e, sp.sqrt(2) * (d-c)],
        [sp.sqrt(2) * (d-c), a - b + c + d - 2*e],
    ])
    assert h8 == sp.Matrix([
        [a + b + 5*(c+d+2*e)/4, sp.sqrt(5) * (d-c) / 4],
        [sp.sqrt(5) * (d-c) / 4, a - b + (c+d-2*e)/4],
    ])
    for frame in (singlet, adjoint):
        imaginary_term = sp.simplify(frame.T * sp.kronecker_product(I, basis[-1]) * frame)
        assert imaginary_term.applyfunc(sp.re) == sp.zeros(2)

    objective = sp.sqrt(h1.det()) / sp.sqrt(18) + 4 * sp.sqrt(h8.det()) / (3 * sp.sqrt(5))
    optimum = dict(zip(variables, (sp.Rational(1, 12), -sp.Rational(1, 12), sp.Rational(1, 6), 0, 0)))
    gradient = [sp.diff(objective, x).subs(optimum).simplify() for x in variables]
    assert objective.subs(optimum).simplify() == sp.Rational(1, 6)
    assert gradient == [1, 0, sp.Rational(1, 2), sp.Rational(3, 2), 1]
    tangent = sum(coefficient * x for coefficient, x in zip(gradient, variables))
    assert sp.expand(tangent - ((3*a+b+c)/2 + (3*d+2*e)/2 - (a+b)/2)) == 0

    witness = TRIPLE_INDEX[0, 1, 0]
    assert xi[witness, witness] == a + b


def verify_near_inverse_readout():
    angle = sp.symbols("theta", real=True)
    projective_moment = 2 * sp.exp(-sp.I * angle) + sp.exp(2 * sp.I * angle)
    bias = -sp.im(projective_moment) / 6
    assert sp.trigsimp(bias - sp.sin(angle) * (1 - sp.cos(angle)) / 3) == 0
    assert sp.series(bias, angle, 0, 5).removeO() == angle**3 / 6
    interval = [2*sp.pi/3 - sp.pi/12, 2*sp.pi/3 + sp.pi/12]
    assert interval == [7*sp.pi/12, 3*sp.pi/4]
    assert sp.sin(interval[1]) / 3 == sp.sqrt(2) / 6


def main():
    verify_circuit()
    verify_spectral_blocks()
    verify_comb()
    verify_near_inverse_readout()
    print("Qutrit circuit, spectral blocks, optimum certificates and power readout verified.")


if __name__ == "__main__":
    main()
