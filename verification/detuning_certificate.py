"""Exact rational PPT and entanglement margins for the detuned thermal point."""

from math import factorial
from itertools import product

from sympy import I, Matrix, Rational, eye, zeros, kronecker_product

DIM = 4
ENERGIES = (4, 2, -4, -2)
DETUNING = (1, -1, 1, -1)
PAULI_YI = kronecker_product(Matrix([[0, -I], [I, 0]]), eye(2))
LABELS = tuple(product(range(DIM), repeat=2))
THERMAL_BLOCKS = (
    (2, ((0, 1), (3, 2)), ((2, -2), (-2, 2))),
    (4, ((1, 3),), ((4,),)),
    (6, ((0, 3), (1, 2)), ((2, 2), (2, 2))),
    (8, ((0, 2),), ((4,),)),
)


def truncated_exp(value, degree):
    return sum(value**k / factorial(k) for k in range(degree + 1))


def unit(i, j):
    matrix = zeros(DIM)
    matrix[i, j] = 1
    return matrix


def dissipator(left, right):
    product = right.T * left
    identity = eye(DIM)
    return kronecker_product(left, right) - (
        kronecker_product(product, identity) + kronecker_product(identity, product.T)
    ) / 2


def generator():
    result = -I * (
        kronecker_product(Matrix.diag(*DETUNING), eye(DIM))
        - kronecker_product(eye(DIM), Matrix.diag(*DETUNING))
    )
    for diagonal in ((1, 1, -1, -1), (1, -1, -1, 1)):
        operator = Matrix.diag(*diagonal)
        result += dissipator(operator, operator)
    for frequency, labels, coefficients in THERMAL_BLOCKS:
        for direction in (1, -1):
            weight = truncated_exp(-Rational(frequency * direction, 20), 10)
            jumps = [unit(i, j) if direction == 1 else unit(j, i) for i, j in labels]
            for a, left in enumerate(jumps):
                for b, right in enumerate(jumps):
                    result += weight * coefficients[a][b] * dissipator(left, right)
    return result


def block_indices(operation):
    indices = {}
    for idx, (i, j) in enumerate(LABELS):
        value = operation(ENERGIES[i], ENERGIES[j])
        indices.setdefault(value, []).append(idx)
    return indices.values()


def channel_polynomial(time_generator):
    result = zeros(DIM**2)
    for indices in block_indices(lambda a, b: a - b):
        block = time_generator.extract(indices, indices)
        power = approximant = eye(len(indices))
        for order in range(1, 29):
            power = (power * block / order).expand()
            approximant += power
        for i, row in enumerate(indices):
            for j, col in enumerate(indices):
                result[row, col] = approximant[i, j]
    return result


def choi(channel, transpose_output=False):
    result = zeros(DIM**2)
    for row, (i, a) in enumerate(LABELS):
        for col, (j, b) in enumerate(LABELS):
            if transpose_output:
                left, right = b, a
            else:
                left, right = a, b
            result[row, col] = channel[DIM * left + right, DIM * i + j] / DIM
    return result


def infinity_bound(matrix):
    return max(
        sum(abs(z.as_real_imag()[0]) + abs(z.as_real_imag()[1]) for z in matrix.row(i))
        for i in range(matrix.rows)
    )


def run_certificate() -> dict[str, float]:
    time = Rational(379, 2000)
    time_generator = time * generator()
    assert infinity_bound(time_generator) < Rational(7, 2)
    rate_error = 2 * Rational(2, 5)**11 / factorial(11)
    assert rate_error < Rational(1, 10**11)
    generator_error = time * 96 * rate_error
    assert infinity_bound(time_generator) + generator_error < 4
    # Upper-bound exp(4) by a finite sum and a geometric tail.
    tail = Rational(4)**16 / factorial(16) / (1 - Rational(4, 17))
    assert truncated_exp(Rational(4), 15) + tail < 55
    channel_error = 55 * (generator_error + Rational(4)**29 / factorial(29))
    assert channel_error < Rational(2105, 10**12)

    channel = channel_polynomial(time_generator)
    state = choi(channel)
    partial_transpose = choi(channel, transpose_output=True)
    assert partial_transpose == partial_transpose.conjugate().T
    assert all(
        partial_transpose[row, column] == 0
        for row, (i, a) in enumerate(LABELS)
        for column, (j, b) in enumerate(LABELS)
        if ENERGIES[i] + ENERGIES[a] != ENERGIES[j] + ENERGIES[b]
    )
    margin = Rational(4, 1000)
    for indices in block_indices(lambda a, b: a + b):
        block = partial_transpose.extract(indices, indices) - margin * eye(len(indices))
        for i in range(1, len(indices) + 1):
            assert block[:i, :i].det() > 0
    assert 4 * channel_error < margin

    witness_rotation = kronecker_product(eye(DIM), PAULI_YI)
    witness = eye(DIM**2) / DIM - state - witness_rotation * partial_transpose * witness_rotation
    omega = zeros(DIM**2, 1)
    for i in range(DIM):
        omega[DIM * i + i, 0] = Rational(1, 2)
    witness_expectation = (omega.T * witness * omega)[0].expand()
    assert margin - 4 * channel_error > Rational("0.00399999")
    assert witness_expectation + 8 * channel_error < Rational("-0.00378")
    return {
        "beta": 0.1,
        "eta": 1.0,
        "delta": 1.0,
        "time": float(time),
        "superoperator_error_upper_bound": 2.105e-9,
        "certified_ppt_lower_bound": 0.00399999,
        "certified_witness_upper_bound": -0.00378,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(run_certificate(), indent=2))
