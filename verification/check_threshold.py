"""Check the query-degree claims with finite integer and root calculations."""

from functools import cache
from itertools import combinations, product
from math import gcd, lcm

import numpy as np


def worst_threshold(dimension):
    half = dimension // 2
    if dimension % 2:
        return half * (half + 1)
    if half % 2:
        return half**2 - 4
    return half**2 - 1


@cache
def partitions_of_degree(weights, degree):
    """Count vectors for all partitions using the specified weights."""
    if not weights:
        return ((),) if degree == 0 else ()
    first, *rest = weights
    return tuple(
        (count, *tail)
        for count in range(degree // first + 1)
        for tail in partitions_of_degree(tuple(rest), degree - count * first)
    )


@cache
def independent_balanced_relations(weights, degree_limit):
    """Enumerate relations by pairing independent partitions of each degree."""
    relations = []
    for degree in range(1, degree_limit + 1):
        for left, right in combinations(partitions_of_degree(weights, degree), 2):
            if any(a and b for a, b in zip(left, right, strict=True)):
                continue
            relations.append((degree, tuple(a - b for a, b in zip(left, right, strict=True))))
    return tuple(relations)


def first_nonreal(weights, phases, modulus, degree_limit):
    """Phase entries are integer multiples of pi / modulus."""
    for degree, relation in independent_balanced_relations(weights, degree_limit):
        phase = sum(count * phases[weight] for weight, count in zip(weights, relation, strict=True))
        if phase % modulus:
            return degree
    return None


def sparse_witness(dimension):
    """Pick the closest lower-half weight that is coprime to the dimension."""
    lower = max(weight for weight in range(1, (dimension + 1) // 2) if gcd(weight, dimension) == 1)
    upper = dimension - lower
    # The first nonreal monomial has phase d * pi / (2d).
    phases = {lower: 1, upper: -1, dimension: 0}
    return (lower, upper, dimension), phases


def check_spectral_roots(weights, phases, modulus):
    dimension = weights[-1]
    coefficients = np.zeros(dimension + 1, dtype=complex)
    coefficients[0] = coefficients[dimension] = 1
    for weight in weights[:-1]:
        coefficients[weight] = np.exp(1j * np.pi * phases[weight] / modulus) / 32
    signed_coefficients = coefficients * (-1) ** np.arange(dimension + 1)
    roots = np.roots(signed_coefficients)
    np.testing.assert_allclose(np.abs(roots), 1, atol=2e-12, rtol=0)
    np.testing.assert_allclose(np.prod(roots), 1, atol=2e-12, rtol=0)
    np.testing.assert_allclose(np.poly(roots), signed_coefficients, atol=2e-10, rtol=0)


def check_sparse_family():
    for dimension in range(3, 24):
        weights, phases = sparse_witness(dimension)
        degree = worst_threshold(dimension)
        assert first_nonreal(weights, phases, 2 * dimension, degree) == degree
        check_spectral_roots(weights, phases, 2 * dimension)


def proposed_pair_tests(phases, dimension):
    half = dimension // 2
    low = [weight for weight in phases if weight <= half]
    pairs = list(combinations(low, 2))
    pairs.extend((weight, dimension - weight) for weight in low if 2 * weight < dimension)
    return [pair for pair in pairs if lcm(*pair) <= worst_threshold(dimension)]


def pair_tests_detect(phases, dimension, modulus):
    for left, right in proposed_pair_tests(phases, dimension):
        divisor = gcd(left, right)
        pair_phase = (right // divisor) * phases[left] - (left // divisor) * phases[right]
        if pair_phase % modulus:
            return True
    return False


def orbit_coincides(phases, dimension, modulus):
    # Directly try every determinant-preserving global phase.
    return any(
        all(
            (dimension * phase - modulus * rotation * weight) % (dimension * modulus) == 0
            for weight, phase in phases.items()
        )
        for rotation in range(dimension)
    )


def check_small_phase_supports():
    checked = 0
    modulus = 6
    for dimension in range(3, 9):
        complement_pairs = (dimension - 1) // 2
        middle_choices = (None, 0) if dimension % 2 == 0 else (None,)
        for pulse_phases in product((None, *range(modulus)), repeat=complement_pairs):
            for middle in middle_choices:
                phases = {dimension: 0}
                if middle is not None:
                    phases[dimension // 2] = middle
                for weight, phase in enumerate(pulse_phases, start=1):
                    if phase is not None:
                        phases[weight] = phase
                        phases[dimension - weight] = -phase
                has_witness = first_nonreal(tuple(sorted(phases)), phases, modulus, worst_threshold(dimension)) is not None
                assert has_witness == pair_tests_detect(phases, dimension, modulus)
                assert has_witness != orbit_coincides(phases, dimension, modulus)
                checked += 1
    return checked


if __name__ == "__main__":
    check_sparse_family()
    print("Sparse witnesses verified for dimensions 3 through 23.")
    print(f"Exact phase checks passed for {check_small_phase_supports()} small support instances.")
