"""Check the local thermal thresholds against the frequency-block generator."""

from __future__ import annotations

import math

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

import exact_formulas as exact
import lindblad_model as model


LEVELS = np.arange(4)
ALIGNED = 5 * LEVELS
ENERGIES = np.diag(model.HAMILTONIAN).real
ENERGY_DIFFERENCES = (ENERGIES[:, None] - ENERGIES).ravel()
TWIRL_MASK = ENERGY_DIFFERENCES[:, None] == ENERGY_DIFFERENCES
ETA_GRID = (0.01, 0.001, 0.0001, 0.00001)
THERMAL_RAYS = (0.0, 0.3, 0.6, 0.9)
TIME_BRACKET = (0.15, 0.20)


def filtered_choi(generator: np.ndarray, beta: float, time: float) -> np.ndarray:
    state = model.choi(expm(time * generator))
    factor = np.exp(-beta * ENERGY_DIFFERENCES / 4)
    return (4 * state * np.outer(factor, factor)).real


def slack(state: np.ndarray, i: int, j: int) -> float:
    return float(state[4 * i + j, 4 * i + j] - state[5 * i, 5 * j])


def transfer_and_slacks(state: np.ndarray) -> tuple[float, float, np.ndarray, np.ndarray]:
    a = float(state[3, 6])
    b = float(-state[1, 14])
    first = np.array([slack(state, 0, 3), slack(state, 1, 2)])
    second = np.array([slack(state, 0, 1), slack(state, 2, 3)])
    return a, b, first, second


def ppt_onset(generator: np.ndarray, beta: float) -> float:
    def tight_pair(time: float) -> float:
        return slack(filtered_choi(generator, beta, time), 2, 3)

    return brentq(tight_pair, *TIME_BRACKET, xtol=1e-15)


def twirled_product(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    product = np.kron(x, y)
    return np.outer(product, product) * TWIRL_MASK


def check_decomposition(checks, state: np.ndarray, generator: np.ndarray,
                        time: float) -> None:
    a, b, first, second = transfer_and_slacks(state)
    first = np.maximum(first, 0)
    second = np.maximum(second, 0)
    capacity_first = float(np.sqrt(np.prod(first)))
    capacity_second = float(np.sqrt(np.prod(second)))
    excess = max(a - b, 0.0)
    checks.small("thermal_a_excess_allocation", max(0.0, excess - capacity_first))
    checks.small("thermal_pair_allocation", max(0.0, a + b - capacity_first - capacity_second))
    weight_first = min(b, max(0.0, (capacity_first - excess) / 2))
    weight_second = b - weight_first
    residual = state.copy()

    if excess > 0.0 or weight_first > 0.0:
        root_ratio = (first[0] / first[1]) ** 0.25
        x = np.array([root_ratio, 1 / root_ratio, 0, 0])
        y = np.array([0, 0, 1, 1])
        residual -= excess * (twirled_product(x, y) + twirled_product(y, x))
        root = np.sqrt(root_ratio)
        x = np.array([root, 1 / root, 1 / root, root])
        residual -= weight_first * twirled_product(x, x * [1, 1, -1, -1])
    if weight_second > 1e-14:
        root = (second[0] / second[1]) ** 0.125
        x = np.array([-root, root, 1 / root, 1 / root])
        residual -= weight_second * twirled_product(x, x * [1, -1, -1, 1])

    gram = residual[np.ix_(ALIGNED, ALIGNED)].copy()
    gram[LEVELS, LEVELS] = np.exp(time * np.diag(generator).real[ALIGNED])
    if np.min(gram) <= 0.0 or np.linalg.eigvalsh(gram)[0] <= 0.0:
        raise AssertionError("The residual Gram matrix is outside the positive interior.")
    residual[np.ix_(ALIGNED, ALIGNED)] -= gram
    for i in LEVELS:
        for j in LEVELS:
            if i != j:
                residual[4 * i + j, 4 * i + j] -= gram[i, j]
    checks.equal("thermal_residual_diagonal", residual, np.diag(residual.diagonal()))
    checks.small("thermal_residual_nonnegative", max(0.0, -np.min(residual.diagonal())))


def check_ppt_face(checks, state: np.ndarray) -> None:
    partial = model.partial_transpose(state)
    identity = np.eye(4)
    kernel = (np.kron(identity[2], identity[3]) - np.kron(identity[3], identity[2])) / np.sqrt(2)
    first_skew = np.kron(identity[0], identity[2]) - np.kron(identity[2], identity[0])
    second_skew = np.kron(identity[1], identity[3]) - np.kron(identity[3], identity[1])
    a, b, _, _ = transfer_and_slacks(state)
    checks.equal("thermal_first_ppt_eigenvalue", np.linalg.eigvalsh(partial)[0], 0.0)
    checks.equal("thermal_first_ppt_kernel", partial @ kernel, np.zeros(16))
    checks.equal("thermal_plucker_linear_functional", first_skew @ partial @ second_skew, 2 * (a + b))


def onset_inequality(beta: float, eta: float) -> float:
    generator = model.generator_from_frequency_blocks(eta, beta)
    time = ppt_onset(generator, beta)
    a, b, first, _ = transfer_and_slacks(filtered_choi(generator, beta, time))
    return a + b - float(np.sqrt(np.prod(first)))


def eb_onset(generator: np.ndarray, beta: float, time_ppt: float) -> float:
    def criterion(time: float) -> float:
        a, b, first, second = transfer_and_slacks(filtered_choi(generator, beta, time))
        return a + b - float(np.sqrt(np.prod(first))) - float(np.sqrt(np.prod(np.maximum(second, 0))))

    if criterion(time_ppt) <= 0:
        return time_ppt
    return brentq(criterion, time_ppt, TIME_BRACKET[1], xtol=1e-15)


def width_coefficient(t0: float, k: float) -> tuple[float, float]:
    r0 = math.exp(-8 * t0)
    a = math.exp(-10 * t0)
    d = 2 * r0 + 10 * a
    integral = (1 - 3 * r0 + 2 * math.exp(-12 * t0)) / 48
    splitting = 3 * (t0 * a - 2 * integral)
    critical = t0 * a / (math.sqrt(2) * splitting)
    if k >= critical:
        return critical, 0.0
    m = 2 * splitting * k
    n = 6 * splitting * k
    transfer = 4 * t0 * a
    root = math.hypot(n, (transfer - (n * n - m * m) / transfer) / 2)
    return critical, (root - n) / d


def check_thermal_thresholds(checks) -> dict:
    t0 = exact.thresholds(0.0)[0]
    slope, _ = width_coefficient(t0, 0.0)
    boundary = []
    widths = []

    for eta in ETA_GRID:
        beta_c = brentq(lambda beta: onset_inequality(beta, eta),
                         0.55 * eta, 0.85 * eta, xtol=1e-15)
        checks.small("thermal_critical_ray_convergence", abs(beta_c / eta - slope), 0.6 * eta)
        boundary.append({"eta": eta, "beta_c": beta_c, "beta_c_over_eta": beta_c / eta})
        for multiplier in (0.99, 1.0, 1.01):
            beta = multiplier * beta_c
            generator = model.generator_from_frequency_blocks(eta, beta)
            time = ppt_onset(generator, beta)
            state = filtered_choi(generator, beta, time)
            check_ppt_face(checks, state)
            a, b, first, _ = transfer_and_slacks(state)
            witness = a + b - float(np.sqrt(np.prod(first)))
            if multiplier < 1.0:
                if witness <= 0.0:
                    raise AssertionError("The PPT state failed the predicted separability obstruction.")
            else:
                check_decomposition(checks, state, generator, time)

        for ray in THERMAL_RAYS:
            beta = ray * eta
            generator = model.generator_from_frequency_blocks(eta, beta)
            time_ppt = ppt_onset(generator, beta)
            time_eb = eb_onset(generator, beta, time_ppt)
            check_decomposition(checks, filtered_choi(generator, beta, time_eb + 1e-12),
                                generator, time_eb + 1e-12)
            _, coefficient = width_coefficient(t0, ray)
            width = (time_eb - time_ppt) / eta
            checks.small("thermal_width_ray_convergence", abs(width - coefficient), 0.1 * eta)
            widths.append({"eta": eta, "beta_over_eta": ray, "width_over_eta": width,
                           "predicted_limit": coefficient})
    return {"critical_ray_slope": slope, "boundary": boundary, "widths": widths}
