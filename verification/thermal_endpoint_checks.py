"""Interval certificate for the local finite-temperature closure at eta=1.

All input endpoints are exact terminating decimals. Bounds are evaluated with
mpmath's interval arithmetic; the matrix exponential uses an explicit tail.
"""
from mpmath import iv

iv.dps = 50
I = iv.mpf
E = (4, 2, -4, -2)
EXCHANGED = {(0, 2), (2, 0), (1, 3), (3, 1)}
TEMPERATURE_ENDPOINTS = range(330, 401, 5)
TIME_GRID = (
    '0.20174934', '0.20221434', '0.20267996', '0.20314614',
    '0.20361282', '0.20407995', '0.20454745', '0.20501527',
    '0.20548333', '0.20595156', '0.20641991', '0.20688829',
    '0.20735663', '0.20782487', '0.20829293',
)


def matrix_exp(M):
    """Elementwise enclosure using a geometric bound on the omitted norm."""
    n = M.rows
    squarings = 0
    x = max(sum(abs(M[i, j]).b for j in range(n)) for i in range(n))
    while x > I('0.5'):
        x /= 2
        squarings += 1
    M /= 2**squarings
    m = 32
    term, total = iv.eye(n), iv.eye(n)
    for k in range(1, m + 1):
        term = (term * M) / k
        total += term
    bound = (x ** (m + 1) / iv.factorial(m + 1) / (1 - x / (m + 2))).b
    eps = I([-bound, bound])
    total += iv.matrix([[eps for j in range(n)] for i in range(n)])
    for _ in range(squarings):
        total *= total
    return total


def exp_and_derivative(M, U):
    """Upper-right block encloses the Fréchet derivative of exp(M)."""
    n = M.rows
    block_matrix = iv.zeros(2 * n)
    for i in range(n):
        for j in range(n):
            block_matrix[i, j] = block_matrix[i + n, j + n] = M[i, j]
            block_matrix[i, j + n] = U[i, j]
    exponential = matrix_exp(block_matrix)
    return exponential[:n, :n], exponential[:n, n:]


def setup(beta):
    """Return the filtered generators and their inverse-temperature derivatives."""
    def rate(i, j):
        return 4 if (i, j) in EXCHANGED else 2

    escape_rates, escape_derivatives = [], []
    for source, energy in enumerate(E):
        contributions = []
        for target, other in enumerate(E):
            if target == source:
                continue
            slope = (energy - other) / 2
            contributions.append((rate(source, target) * iv.exp(beta * slope), slope))
        escape_rates.append(sum(value for value, _ in contributions))
        escape_derivatives.append(sum(value * slope for value, slope in contributions))

    def dampings(i, j, dephasing=2):
        return (-dephasing - (escape_rates[i] + escape_rates[j]) / 2,
                -(escape_derivatives[i] + escape_derivatives[j]) / 2)

    Q = iv.matrix([[-escape_rates[i] if i == j else rate(i, j) for j in range(4)]
                   for i in range(4)])
    Qprime = iv.diag([-value for value in escape_derivatives])
    aligned_a, derivative_a = zip(dampings(0, 1), dampings(2, 3))
    aligned_b, derivative_b = zip(dampings(0, 3), dampings(1, 2))
    aligned_other, derivative_other = zip(dampings(0, 2, 4), dampings(1, 3, 4))
    block_a = iv.matrix([[aligned_a[0], 2], [2, aligned_a[1]]])
    block_b = iv.matrix([[aligned_b[0], 2], [2, aligned_b[1]]])
    return ((Q, Qprime), (block_a, iv.diag(derivative_a)), (block_b, iv.diag(derivative_b)),
            (iv.diag(aligned_other), iv.diag(derivative_other)))


def combine(R):
    P, U, V, W = R
    aligned = {(0, 1): U[0, 0], (2, 3): U[1, 1], (0, 3): V[0, 0],
               (1, 2): V[1, 1], (0, 2): W[0, 0], (1, 3): W[1, 1]}
    return P, aligned, U[0, 1], V[0, 1]


def values(beta, t, derivatives=False):
    data = setup(beta)
    if not derivatives:
        return combine([matrix_exp(t * matrix) for matrix, _ in data])
    exponentials = [exp_and_derivative(t * matrix, t * prime) for matrix, prime in data]
    model, beta_derivative = (combine(x) for x in zip(*exponentials))
    time_derivative = combine([matrix * exponential for (matrix, _), (exponential, _) in
                               zip(data, exponentials)])
    return model, beta_derivative, time_derivative


def slacks(populations, coherences):
    return {pair: populations[pair] - value for pair, value in coherences.items()}


def schur(matrix):
    """Interval LDL pivots establish positive definiteness if all are positive."""
    reduced = iv.matrix(matrix)
    pivots = []
    for k in range(reduced.rows):
        pivot = reduced[k, k]
        assert pivot > 0, ('nonpositive LDL pivot', k, pivot)
        pivots.append(pivot)
        for i in range(k + 1, reduced.rows):
            for j in range(k + 1, reduced.rows):
                reduced[i, j] -= reduced[i, k] * reduced[k, j] / pivot
    return pivots


def first_root_sign(beta, tleft, tright, expected):
    for t, sign in [(tleft, -1), (tright, 1)]:
        P, c, _, _ = values(beta, t)
        assert sign * (P[2, 3] - c[2, 3]) > 0
    left, right = I(tleft), I(tright)
    for _ in range(16):
        mid = (left + right) / 2
        P, c, _, _ = values(beta, mid)
        slack_23 = P[2, 3] - c[2, 3]
        assert slack_23 > 0 or slack_23 < 0
        if slack_23 > 0:
            right = mid
        else:
            left = mid
    P, c, A, B = values(beta, I([left, right]))
    g = slacks(P, c)
    discriminant = A + B - iv.sqrt(g[0, 3] * g[1, 2])
    assert expected * discriminant > 0, (beta, discriminant)
    return discriminant


def inspect_rectangle(beta, t):
    model, beta_derivative, time_derivative = values(beta, t, derivatives=True)
    P, c, A, B = model
    g = slacks(P, c)
    gb = slacks(*beta_derivative[:2])
    gt = slacks(*time_derivative[:2])
    X = iv.sqrt(g[0, 3] * g[1, 2])
    assert gt[2, 3] > 0
    assert gb[2, 3] < 0
    tprime = -gb[2, 3] / gt[2, 3]

    def partial_slope(derivative, slack_derivative):
        product_derivative = slack_derivative[0, 3] * g[1, 2] + g[0, 3] * slack_derivative[1, 2]
        return derivative[2] + derivative[3] - product_derivative / (2 * X)

    path_slope = partial_slope(beta_derivative, gb) + tprime * partial_slope(time_derivative, gt)
    assert path_slope < 0

    # At g23=0 all remaining PPT blocks retain a strict positive margin.
    for level in range(4):
        assert P[level, level] > 0
    for pair in [(0, 1), (0, 3), (1, 2)]:
        assert g[pair] > 0 and c[pair] > 0
    assert c[2, 3] > 0
    for sign in [-1, 1]:
        mixed = A - sign * B
        schur([[P[0, 2] + sign * c[0, 2], mixed],
               [mixed, P[1, 3] + sign * c[1, 3]]])

    # Fixed choices for the transfer allocation; g03 and g12 follow sign(F).
    w, z = 4 * g[0, 1] / 5, I(3)
    r = iv.sqrt(g[0, 3] / g[1, 2])
    residual_coherences = c.copy()
    residual_coherences[2, 3] -= 2 * B**2 / w
    gram = iv.matrix([[P[i, i] if i == j else residual_coherences[min(i, j), max(i, j)]
                       for j in range(4)] for i in range(4)])
    gram[2, 2] -= 2 * B**2 / (w * z)
    gram[3, 3] -= 2 * B**2 * z / w
    assert all(value > 0 for value in gram)
    pivots = schur(gram)
    residual = (g[0, 1] - w, g[0, 2] - A * r - B * r / z, g[1, 3] - A / r - B * z / r)
    assert all(slack > 0 for slack in residual)
    return gt[2, 3], path_slope, pivots, residual


def check_thermal_endpoint():
    """Verify the first-PPT discriminant and allocation on the stated interval."""
    intervals = []
    for temperature, first_time, second_time in zip(
        TEMPERATURE_ENDPOINTS, TIME_GRID, TIME_GRID[1:]
    ):
        left_beta, right_beta = I(temperature)/1000, I(temperature+5)/1000
        left_time, right_time = I(first_time), I(second_time)+I('0.00000001')
        beta = I([left_beta, right_beta])
        time = I([left_time, right_time])
        report = inspect_rectangle(beta, time)

        # g23 decreases with beta throughout the rectangle. These corners
        # therefore bracket its time root uniformly in this subinterval.
        P, aligned, _, _ = values(left_beta, left_time)
        assert P[2,3]-aligned[2,3] < 0
        P, aligned, _, _ = values(right_beta, right_time)
        assert P[2,3]-aligned[2,3] > 0
        intervals.append(report)
    assert len(intervals)==len(TEMPERATURE_ENDPOINTS)-1

    left = first_root_sign(I('.34556661'), '.203199005940', '.203199005943', 1)
    right = first_root_sign(I('.34556662'), '.203199006873', '.203199006876', -1)
    lower_derivative = min(row[0].a for row in intervals)
    upper_slope = max(row[1].b for row in intervals)
    lower_pivot = min(min(pivot.a for pivot in row[2]) for row in intervals)
    lower_slack = min(min(slack.a for slack in row[3]) for row in intervals)
    return {
        'temperature_interval': ['0.33', '0.40'],
        'critical_inverse_temperature': ['0.34556661', '0.34556662'],
        'left_endpoint_discriminant': str(left),
        'right_endpoint_discriminant': str(right),
        'ppt_time_derivative_lower_bound': str(lower_derivative.a),
        'discriminant_path_derivative_upper_bound': str(upper_slope.b),
        'residual_gram_ldl_pivot_lower_bound': str(lower_pivot.a),
        'other_residual_slack_lower_bound': str(lower_slack.a),
        'independent_choi_reconstruction_residual': check_product_terms(),
    }


def check_product_terms():
    """Compare the two transfer allocations against the full matrix-unit model."""
    import numpy as np
    from scipy.linalg import expm
    from lindblad_model import choi, generator_from_pauli_couplings

    levels = np.asarray(E)
    difference = (levels[:, None] - levels).ravel()
    frequency_blocks = difference[:, None] == difference
    aligned = np.arange(4)*5
    errors = []

    def product_pair(x, y):
        xy, yx = np.kron(x, y), np.kron(y, x)
        return frequency_blocks*(np.outer(xy, xy) + np.outer(yx, yx))

    for inverse_temperature, time in (('0.33', '0.20175'), ('0.35', '0.20361'), ('0.40', '0.20829')):
        beta, t = float(inverse_temperature), float(time)
        dimension = levels.size
        generator = generator_from_pauli_couplings(1.0, beta)
        filter_diagonal = np.exp(-beta*difference/4)
        observed = dimension * np.outer(filter_diagonal, filter_diagonal) * choi(expm(t*generator))
        P, c, positive, negative = values(I(inverse_temperature), I(time))
        a, b = float(positive.mid), float(negative.mid)
        P = np.asarray([[float(x.mid) for x in row] for row in P.tolist()])
        c = {pair: float(value.mid) for pair, value in c.items()}
        g03, g12 = P[0,3]-c[0,3], P[1,2]-c[1,2]
        r = np.sqrt(g03/g12)
        w, z = 4*(P[0,1]-c[0,1])/5, 3
        x_a, y_a = (np.sqrt(r), 1/np.sqrt(r), 0, 0), (0, 0, 1, 1)
        x_b = (w**0.25, 0, np.sqrt(b/(r*np.sqrt(w))), np.sqrt(b*z/(r*np.sqrt(w))))
        y_b = (0, w**0.25, -np.sqrt(b*r/(z*np.sqrt(w))), -np.sqrt(b*r/np.sqrt(w)))
        residual = observed - a*product_pair(x_a, y_a) - product_pair(x_b, y_b)

        expected_populations = P.copy()
        for (i, j), amount in {
            (0,1): w, (0,2): a*r+b*r/z, (0,3): (a+b)*r,
            (1,2): (a+b)/r, (1,3): a/r+b*z/r, (2,3): 2*b*b/w,
        }.items():
            expected_populations[i,j] -= amount
            expected_populations[j,i] -= amount
        expected_populations[2,2] -= 2*b*b/(w*z)
        expected_populations[3,3] -= 2*b*b*z/w
        expected = np.diag(expected_populations.ravel())
        for (i, j), value in c.items():
            expected[aligned[i], aligned[j]] = expected[aligned[j], aligned[i]] = value
        expected[aligned[2], aligned[3]] -= 2*b*b/w
        expected[aligned[3], aligned[2]] -= 2*b*b/w
        errors.append(float(np.max(np.abs(residual - expected))))

    maximum_error = max(errors)
    assert maximum_error < 5e-12
    return maximum_error


if __name__ == '__main__':
    import json

    print(json.dumps(check_thermal_endpoint(), indent=2))
