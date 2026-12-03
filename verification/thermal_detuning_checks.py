"""Check the cubic thermal law with full complex Choi matrices."""

from __future__ import annotations

import math

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

from detuning_checks import DETUNING_GENERATOR, rephase, transfer
import exact_formulas as exact
import lindblad_model as model
from thermal_threshold_checks import ENERGY_DIFFERENCES, check_decomposition, width_coefficient


PAIR_ORDER = ((0, 3), (1, 2), (0, 1), (2, 3))
IDENTITY = np.eye(model.DIM**2)
W02 = IDENTITY[2] - IDENTITY[8]
W13 = IDENTITY[7] - IDENTITY[13]
W23 = (IDENTITY[11] - IDENTITY[14]) / math.sqrt(2)
ROOT_OPTIONS = {"xtol": 1e-15, "rtol": 1e-15}
ETA_GRID = (0.04, 0.02, 0.01, 0.005)


def filtered_state(channel: np.ndarray, beta: float) -> np.ndarray:
    factor = np.exp(-beta * ENERGY_DIFFERENCES / 4)
    return 4 * model.choi(channel) * np.outer(factor, factor)


def slacks(state: np.ndarray) -> np.ndarray:
    return np.array([
        state[4 * i + j, 4 * i + j].real - state[5 * i, 5 * j].real
        for i, j in PAIR_ORDER
    ])


def product_budget(pair_slacks: np.ndarray) -> float:
    nonnegative = np.maximum(pair_slacks, 0)
    return float(np.sqrt(np.prod(nonnegative[:2])) + np.sqrt(np.prod(nonnegative[2:])))


def minor_gap(state: np.ndarray) -> float:
    partial = model.partial_transpose(state)
    transfer_sum = abs(W02 @ partial @ W13) / 2
    return float(transfer_sum - product_budget(slacks(state)))


def thermal_node_case(checks, node: int, offset: float, eta: float, ray: float) -> dict:
    t0, _ = exact.thresholds(0.0)
    node_base = node * math.pi / (2 * t0)
    scale = abs(offset) / node_base
    critical, _ = width_coefficient(t0, 0)
    beta = ray * critical * scale * eta**3
    delta = math.hypot(node_base, eta) + offset * eta**2
    generator = model.generator_from_frequency_blocks(eta, beta) + delta * DETUNING_GENERATOR
    resolved = model.generator_from_frequency_blocks(0, beta)
    population_indices = [0, 5, 10, 15]
    checks.equal("thermal_detuning_matched_population_generator",
                 generator[population_indices, :], resolved[population_indices, :])

    def matrices(time: float) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
        cross_transfer, diagonal = transfer(eta, delta, time)
        eta_eff = math.asinh(abs(cross_transfer)) / (2 * time)
        actual = filtered_state(rephase(expm(time * generator), cross_transfer, diagonal), beta)
        surrogate_generator = model.generator_from_frequency_blocks(eta_eff, beta)
        surrogate = filtered_state(expm(time * surrogate_generator), beta).real
        return actual, surrogate, surrogate_generator, eta_eff

    def minimum_ppt_eigenvalue(time: float) -> float:
        actual, _, _, _ = matrices(time)
        return float(np.linalg.eigvalsh(model.partial_transpose(actual))[0])

    window = (t0 - eta**3, t0 + eta**3)
    ppt = brentq(minimum_ppt_eigenvalue, *window, **ROOT_OPTIONS)
    actual, surrogate, _, eta_eff = matrices(ppt)
    gap_at_ppt = minor_gap(actual)
    residual = float(np.linalg.norm(actual - surrogate, "fro"))
    if residual > beta * eta or abs(eta_eff / eta**3 - scale) > eta * scale:
        raise AssertionError("Rephased channel is outside the predicted nodal expansion.")

    row = {
        "node": node, "offset": offset, "eta": eta, "thermal_ray_over_critical": ray,
        "inverse_temperature": beta, "detuning": delta, "ppt_time": ppt,
        "effective_interference_over_eta_cubed": eta_eff / eta**3,
        "surrogate_frobenius_residual_over_eta_fourth": residual / eta**4,
        "minor_gap_at_ppt_over_eta_cubed": gap_at_ppt / eta**3,
    }
    if ray < 1:
        if gap_at_ppt <= 0:
            raise AssertionError("Complex-minor test missed entanglement at the first PPT time.")

        def converse(time: float) -> float:
            state, _, _, _ = matrices(time)
            return minor_gap(state)

        def sufficiency(time: float) -> float:
            state, real_surrogate, _, _ = matrices(time)
            reserve = 1.01 * np.linalg.norm(state - real_surrogate, "fro")
            candidate = real_surrogate - reserve * IDENTITY
            pair_slacks = slacks(candidate)
            if np.min(pair_slacks) < 0:
                return float(np.min(pair_slacks))
            transfer_sum = candidate[3, 6] - candidate[1, 14]
            return product_budget(pair_slacks) - transfer_sum

        lower = brentq(converse, ppt, window[1], **ROOT_OPTIONS)
        upper = brentq(sufficiency, ppt, window[1], **ROOT_OPTIONS)
        lowered = lower - 1e-5 * eta**3
        raised = upper + 1e-5 * eta**3
        if lowered <= ppt or converse(lowered) <= 0 or sufficiency(raised) <= 0:
            raise AssertionError("Separability bracket has insufficient numerical margin.")
        state, real_surrogate, surrogate_generator, _ = matrices(raised)
        reserve = 1.01 * np.linalg.norm(state - real_surrogate, "fro")
        check_decomposition(checks, real_surrogate - reserve * IDENTITY, surrogate_generator, raised)
        _, unit_coefficient = width_coefficient(t0, ray * critical)
        predicted = scale * unit_coefficient
        scaled_lower = (lowered - ppt) / eta**3
        scaled_upper = (raised - ppt) / eta**3
        if max(abs(scaled_lower - predicted), abs(scaled_upper - predicted)) > 0.006 * eta:
            raise AssertionError("Detuned width did not approach the predicted cubic coefficient.")
        row.update(width_coefficient_prediction=predicted,
                   width_bracket_over_eta_cubed=[scaled_lower, scaled_upper])
    else:
        # Gauge the actual tight coherence to real to check the exposed face.
        phase = np.angle(actual[10, 15])
        local_phase = np.ones(4, dtype=complex)
        local_phase[2] = np.exp(-1j * phase)
        phase_vector = np.tile(local_phase, 4)
        gauged = actual * np.outer(phase_vector, phase_vector.conj())
        checks.equal("thermal_detuning_first_ppt_kernel",
                     model.partial_transpose(gauged) @ W23, np.zeros(16))

        # The real surrogate has a strict decomposition budget on that face.
        # The analytical relative-interior argument absorbs the complex error.
        candidate = surrogate.copy()
        critical_slack = candidate[11, 11] - candidate[10, 15]
        candidate[11, 11] -= critical_slack
        candidate[14, 14] -= critical_slack
        pair_slacks = slacks(candidate)
        transfer_sum = candidate[3, 6] - candidate[1, 14]
        face_budget = product_budget(pair_slacks) - transfer_sum
        if np.min(pair_slacks[:3]) <= 0 or face_budget <= 0:
            raise AssertionError("Positive thermal margin failed on the exposed PPT face.")
        _, _, surrogate_generator, _ = matrices(ppt)
        check_decomposition(checks, candidate, surrogate_generator, ppt)
        row["surrogate_face_budget_over_eta_cubed"] = face_budget / eta**3
    return row


def check_thermal_detuning(checks) -> dict:
    rows = [thermal_node_case(checks, node, offset, eta, ray)
            for node in (1, 2) for offset in (-1.0, 1.0)
            for eta in ETA_GRID for ray in (0.5, 1.5)]
    return {"scope": "Full Choi diagnostics and a separability bracket below the critical ray. "
                     "The above-ray cases check the exact-kernel structure and real face budget.",
            "cases": rows}
