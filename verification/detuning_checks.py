"""Direct matrix checks of science/detuning.md using the repository generator."""

from __future__ import annotations

import math

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

import exact_formulas as exact
import lindblad_model as model


V = model.PAULIS["IZ"]
V_DIAGONAL = np.diag(V).real
DETUNING_GENERATOR = model.superoperator(lambda matrix: -1j * (V @ matrix - matrix @ V))
OMEGA = model.IDENTITY.reshape(-1) / math.sqrt(model.DIM)


def transfer(eta: float, delta: float, time: float) -> tuple[float, complex]:
    k = 2 * np.sqrt(complex(eta**2 - delta**2))
    sine_quotient = time if k == 0.0 else np.sinh(k * time) / k
    return float((2 * eta * sine_quotient).real), complex(
        np.cosh(k * time) - 2j * delta * sine_quotient
    )


def thresholds(eta: float, delta: float) -> tuple[float, float]:
    def equation(time: float, breaking: bool) -> float:
        b, _ = transfer(eta, delta, time)
        term = math.hypot(1.0, b) + (abs(b) if breaking else 0.0)
        return math.exp(-8.0 * time) + 4.0 * math.exp(-10.0 * time) * term - 1.0

    options = {"xtol": 5e-15, "rtol": 1e-14}
    return brentq(equation, 0.0, 1.0, args=(False,), **options), brentq(
        equation, 0.0, 1.0, args=(True,), **options
    )


def rephase(channel: np.ndarray, b: float, d: complex) -> np.ndarray:
    half_rotation = np.diag(np.exp(-0.25j * np.angle(d) * V_DIAGONAL))
    rotation = np.kron(half_rotation, half_rotation.conj())
    rotated = rotation @ channel @ rotation
    if b < 0.0:
        sign_rotation = np.diag(np.exp(0.25j * np.pi * V_DIAGONAL))
        sign = np.kron(sign_rotation, sign_rotation.conj())
        rotated = sign @ rotated @ sign.conj().T
    return rotated


def check_case(checks, eta: float, delta: float, time: float) -> tuple[np.ndarray, float]:
    generator = model.generator_from_frequency_blocks(eta)
    channel = expm(time * (generator + delta * DETUNING_GENERATOR))
    b, d = transfer(eta, delta, time)
    eta_eff = math.asinh(abs(b)) / (2.0 * time)
    checks.small("detuning_effective_interference_range", max(eta_eff - eta, 0.0))
    rotated = rephase(channel, b, d)
    undetuned = expm(time * model.generator_from_pauli_couplings(min(eta_eff, eta)))
    checks.equal("detuning_full_channel_rephasing", rotated, undetuned)
    partial = model.partial_transpose(model.choi(channel))
    checks.equal("detuning_ppt_spectrum", np.linalg.eigvalsh(partial),
                 exact.ppt_spectrum(min(eta_eff, eta), time))
    return rotated, min(eta_eff, eta)


def check_detuning(checks, components, component_weight, certificate) -> dict:
    rng = np.random.default_rng(1087)
    for eta, delta, time in zip(rng.uniform(0, 1, 256), rng.uniform(-65, 65, 256),
                                rng.uniform(0.13, 0.24, 256)):
        check_case(checks, eta, delta, time)

    time_zero, _ = exact.thresholds(0.0)
    closure_rows = []
    for eta in (0.25, 1.0):
        for node in range(1, 5):
            center = math.hypot(eta, node * math.pi / (2.0 * time_zero))
            for delta in (-center, center):
                checks.equal("detuning_exact_closure_times", thresholds(eta, delta), time_zero)
                check_case(checks, eta, delta, time_zero)
                widths = []
                for offset in (-0.1, -0.001, 0.001, 0.1):
                    detuning = delta + offset
                    ppt, breaking = thresholds(eta, detuning)
                    if breaking - ppt <= 1e-8:
                        raise AssertionError("Expected reopening on both sides of the detuning node.")
                    widths.append(breaking - ppt)
                    midpoint = (ppt + breaking) / 2.0
                    rotated, _ = check_case(checks, eta, detuning, midpoint)
                    state = model.choi(rotated)
                    ppt_minimum = np.linalg.eigvalsh(model.partial_transpose(state))[0]
                    witness = np.vdot(OMEGA, model.breuer_hall_output(state) @ OMEGA).real
                    if not (ppt_minimum > 0.0 and witness < 0.0):
                        raise AssertionError("Direct state is outside the reopened PPT-entangled window.")
                    rotated, effective = check_case(checks, eta, detuning, breaking)
                    weights = exact.parameters(effective, breaking)
                    mixture = sum(component_weight(kind, names, weights) * component
                                  for kind, names, component in components)
                    checks.equal("detuning_eb_reconstruction", mixture, rotated)
                closure_rows.append({"eta": eta, "node": node, "detuning": delta,
                                     "reopened_widths": widths})

    for beta in (0.0, 0.0001, 0.1):
        gibbs = model.gibbs_state(beta)
        for eta in (0.0, 0.7, 1.0):
            generator = model.generator_from_frequency_blocks(eta, beta)
            for delta in (-2.0, 0.0, 1.0):
                detuned = generator + delta * DETUNING_GENERATOR
                checks.equal("detuning_fixed_population_map",
                             expm(0.19 * detuned)[[0, 5, 10, 15]],
                             expm(0.19 * generator)[[0, 5, 10, 15]])
                checks.equal("detuning_gibbs_stationarity", detuned @ gibbs.reshape(-1), 0.0)

    eta, beta, delta, time = (certificate[key] for key in ("eta", "beta", "delta", "time"))
    generator = model.generator_from_pauli_couplings(eta, beta) + delta * DETUNING_GENERATOR
    state = model.choi(expm(time * generator))
    ppt_minimum = float(np.linalg.eigvalsh(model.partial_transpose(state))[0])
    witness_expectation = float(np.vdot(OMEGA, model.breuer_hall_output(state) @ OMEGA).real)
    if not (ppt_minimum > certificate["certified_ppt_lower_bound"]
            and witness_expectation < certificate["certified_witness_upper_bound"]):
        raise AssertionError("Direct finite-temperature calculation disagrees with certificate.")

    return {"seed": 1087, "random_channel_cases": 256, "closure_nodes": closure_rows,
            "reopening_offsets": [-0.1, -0.001, 0.001, 0.1],
            "detuned_thermal_certificate": certificate,
            "observed_ppt_minimum": ppt_minimum,
            "observed_witness_expectation": witness_expectation}
