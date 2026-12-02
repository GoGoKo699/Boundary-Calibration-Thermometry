"""Check finite-chain information and the coherent readout on small examples."""

from itertools import combinations
from math import pi

import numpy as np
from scipy.integrate import quad_vec
from scipy.linalg import eigh_tridiagonal
from scipy.special import expit


def normal_modes(length, defect):
    onsite = np.zeros(length)
    onsite[0] = defect
    return eigh_tridiagonal(onsite, -np.ones(length - 1))


def information_terms(length, inverse_temperature, defect):
    energy, modes = normal_modes(length, defect)
    endpoint = modes[0] ** 2
    scaled_energy = inverse_temperature * energy
    occupations = expit(-scaled_energy)
    holes = expit(scaled_energy)
    fluctuations = occupations * holes
    defect_slope = -inverse_temperature * endpoint
    heat = np.dot(scaled_energy**2, fluctuations)
    cross = np.dot(scaled_energy * defect_slope, fluctuations)
    populations = np.dot(defect_slope**2, fluctuations)

    coherences = 0.0
    for j in range(1, length):
        gap = energy[j] - energy[:j]
        occupied_empty = occupations[:j] * holes[j]
        empty_occupied = holes[:j] * occupations[j]
        denominator = occupied_empty + empty_occupied
        response = np.divide(
            (occupied_empty - empty_occupied) ** 2,
            denominator,
            out=np.zeros_like(gap),
            where=denominator > 0,
        )
        coherences += 4 * endpoint[j] * np.dot(endpoint[:j], response / gap**2)
    return heat, cross, populations, coherences


def efficient_information(heat, cross, defect, calibration):
    determinant = heat * calibration - cross**2
    nuisance = heat + 2 * defect * cross + defect**2 * calibration
    return defect**2 * determinant / nuisance


def second_quantization(matrix, creators):
    lifted = np.zeros_like(creators[0])
    for i, create_i in enumerate(creators):
        for j, create_j in enumerate(creators):
            lifted += matrix[i, j] * (create_i @ create_j.T)
    return lifted


def creation_operators(length):
    creators = []
    for site in range(length):
        operator = np.zeros((2**length, 2**length))
        mask = 1 << site
        for bits in range(2**length):
            if not bits & mask:
                operator[bits | mask, bits] = (-1) ** ((bits & (mask - 1)).bit_count())
        creators.append(operator)
    return creators


def density_and_derivatives(length, inverse_temperature, defect, creators):
    hopping = np.diag(-np.ones(length - 1), 1) + np.diag(-np.ones(length - 1), -1)
    fock_hopping = second_quantization(hopping, creators)
    fock_endpoint = creators[0] @ creators[0].T

    def density(log_temperature, log_hopping):
        generator = np.exp(-log_temperature) * (
            np.exp(log_hopping) * fock_hopping + defect * fock_endpoint
        )
        energy, vectors = np.linalg.eigh(generator)
        weights = np.exp(-(energy - min(energy)))
        return (vectors * (weights / weights.sum())) @ vectors.T

    base = np.array([-np.log(inverse_temperature), 0.0])
    steps = 1e-5 * np.eye(2)
    derivatives = [(density(*(base + d)) - density(*(base - d))) / 2e-5 for d in steps]
    return density(*base), derivatives


def mode_scores(length, inverse_temperature, defect):
    """Return site-basis coefficient matrices for scores of log T and log J."""
    energies, modes = normal_modes(length, defect)
    scaled = inverse_temperature * energies
    occupations = expit(-scaled)
    holes = expit(scaled)
    endpoint = modes[0]
    score_ratio = np.diag(scaled)
    score_defect = np.diag(-inverse_temperature * endpoint**2)

    for i, j in combinations(range(length), 2):
        occupied_empty = occupations[i] * holes[j]
        empty_occupied = holes[i] * occupations[j]
        entry = (
            2 * endpoint[i] * endpoint[j] * (occupied_empty - empty_occupied)
            / ((energies[i] - energies[j]) * (occupied_empty + empty_occupied))
        )
        score_defect[i, j] = score_defect[j, i] = entry
    score_temperature = modes @ score_ratio @ modes.T
    score_hopping = -modes @ (score_ratio + defect * score_defect) @ modes.T
    return score_temperature, score_hopping


def normal_mode_fock_basis(vectors, creators):
    """Build the occupation basis after a fixed number-preserving mode rotation."""
    rotated_creators = [sum(v * a for v, a in zip(column, creators)) for column in vectors.T]
    vacuum = np.eye(2 ** len(creators))[:, 0]
    states = []
    for bits in range(len(vacuum)):
        state = vacuum
        for site, create in reversed(list(enumerate(rotated_creators))):
            if bits & (1 << site):
                state = create @ state
        states.append(state)
    return np.array(states).T


def classical_information(state, derivatives, basis):
    probabilities = np.diag(basis.T @ state @ basis)
    slopes = np.array([np.diag(basis.T @ derivative @ basis) for derivative in derivatives])
    return (slopes / probabilities) @ slopes.T


def check_fock_space(length, inverse_temperature, defect):
    creators = creation_operators(length)
    state, derivatives = density_and_derivatives(length, inverse_temperature, defect, creators)
    weights, state_basis = np.linalg.eigh(state)
    matrix_elements = [state_basis.T @ derivative @ state_basis for derivative in derivatives]
    sums = weights[:, None] + weights[None, :]
    fock_qfi = np.array([[2 * np.sum(a * b / sums) for b in matrix_elements] for a in matrix_elements])

    heat, cross, populations, coherences = information_terms(length, inverse_temperature, defect)
    # Columns give derivatives of (log(T/J), lambda/J) with respect to (log T, log J).
    jacobian = np.array([[1.0, -1.0], [0.0, -defect]])
    expected_qfi = jacobian.T @ np.array(
        [[heat, cross], [cross, populations + coherences]]
    ) @ jacobian
    np.testing.assert_allclose(fock_qfi, expected_qfi, atol=5e-9, rtol=2e-8)

    coefficients = mode_scores(length, inverse_temperature, defect)
    lifted = [second_quantization(matrix, creators) for matrix in coefficients]
    centered = [score - np.trace(state @ score) * np.eye(len(state)) for score in lifted]
    for score, derivative in zip(centered, derivatives):
        np.testing.assert_allclose(
            (state @ score + score @ state) / 2, derivative, atol=4e-9, rtol=2e-8
        )

    _, energy_modes = normal_modes(length, defect)
    population_basis = normal_mode_fock_basis(energy_modes, creators)
    population_fi = classical_information(state, derivatives, population_basis)
    expected_populations = jacobian.T @ np.array([[heat, cross], [cross, populations]]) @ jacobian
    np.testing.assert_allclose(population_fi, expected_populations, atol=5e-9, rtol=2e-8)

    information = efficient_information(heat, cross, defect, populations + coherences)
    if defect == 0:
        np.testing.assert_allclose(derivatives[0], -derivatives[1], atol=1e-10)
        np.testing.assert_equal(information, 0.0)
        return

    projection = expected_qfi[0, 1] / expected_qfi[1, 1]
    score = centered[0] - projection * centered[1]
    _, score_modes = np.linalg.eigh(coefficients[0] - projection * coefficients[1])
    score_basis = normal_mode_fock_basis(score_modes, creators)
    measured_score = score_basis.T @ score @ score_basis
    np.testing.assert_allclose(measured_score, np.diag(np.diag(measured_score)), atol=2e-11)

    influence = score / information
    moments = [
        np.trace(state @ influence),
        np.trace(derivatives[0] @ influence),
        np.trace(derivatives[1] @ influence),
        np.trace(state @ influence @ influence),
    ]
    np.testing.assert_allclose(moments, [0, 1, 0, 1 / information], atol=8e-9, rtol=2e-8)


def check_asymptotic_examples():
    defect = 0.65
    coefficient = 4 / (pi * (1 + defect**2)) ** 2
    scales = [(400, 20), (1000, 50), (2400, 120)]
    coherent_terms = []
    print("   L  J/T       A        D_off      I_eff     I_pop")
    for length, scale in scales:
        heat, cross, populations, coherences = information_terms(length, scale, defect)
        all_info = efficient_information(heat, cross, defect, populations + coherences)
        pop_info = efficient_information(heat, cross, defect, populations)
        print(f"{length:4} {scale:4} {heat:10.6f} {coherences:10.6f} "
              f"{all_info:10.6f} {pop_info:10.6f}")
        coherent_terms.append(coherences)
        np.testing.assert_allclose(heat, pi * length / (6 * scale), rtol=0.02)
        np.testing.assert_allclose(
            pop_info, 2 * defect**2 * scale / (pi * (1 + defect**2) ** 2 * length), rtol=0.15
        )
        if not all_info > pop_info:
            raise AssertionError("Gaussian readout must improve on population readout here")
    slope = (coherent_terms[-1] - coherent_terms[0]) / np.log(scales[-1][1] / scales[0][1])
    np.testing.assert_allclose(slope, coefficient, rtol=0.1)
    print(f"Coherence log slope {slope:.6f}; asymptotic coefficient {coefficient:.6f}.")


def check_finite_length():
    defect = 0.65
    for length in (400, 401):
        ratio = 0.75
        heat, *_ = information_terms(length, ratio * length, defect)
        phase = np.angle(defect + 1j) / pi
        offset = (length / 2 + phase) % 1
        scaled_levels = 2 * pi * ratio * (np.arange(-30, 31) - offset)
        discrete_heat = np.sum(scaled_levels**2 * expit(scaled_levels) * expit(-scaled_levels))
        np.testing.assert_allclose(heat, discrete_heat, rtol=0.01)

        scale = 30 * length
        energies, _ = normal_modes(length, defect)
        closest = scale * min(abs(energies))
        heat, cross, populations, rotations = information_terms(length, scale, defect)
        info = efficient_information(heat, cross, defect, populations + rotations)
        np.testing.assert_allclose(info, closest**2 * np.exp(-closest), rtol=0.01)
    print("Finite-spacing discrete heat and parity-dependent freeze-out checks passed.")


def endpoint_two_site_terms(scale, defect):
    def integrand(energy):
        denominator = 1 + defect**2 - defect * energy
        density = np.sqrt(max(0, 1 - energy**2 / 4)) / (pi * denominator)
        mode = np.array([1, defect - energy])
        mode_derivative = np.array([0, 1])
        weight = density * np.outer(mode, mode)
        derivative = (
            density * (np.outer(mode, mode_derivative) + np.outer(mode_derivative, mode))
            - weight * (2 * defect - energy) / denominator
        )
        occupation = expit(-scale * energy)
        return np.array([
            weight * occupation,
            weight * scale * energy * occupation * expit(scale * energy),
            derivative * occupation,
        ])

    covariance, ratio_slope, defect_slope = quad_vec(integrand, -2, 2, points=[0])[0]
    return covariance, ratio_slope, defect_slope


def check_local_readout():
    defect = 0.65
    scaled_information = []
    for scale in (30, 60, 120):
        covariance, ratio_slope, defect_slope = endpoint_two_site_terms(scale, defect)
        eigenvalues, modes = np.linalg.eigh(covariance)
        denominator = eigenvalues[:, None] + eigenvalues[None, :] - 2 * np.outer(eigenvalues, eigenvalues)
        slopes = [modes.T @ m @ modes for m in (ratio_slope, defect_slope)]
        contributions = [2 * np.sum(slopes[i] * slopes[j] / denominator) for i, j in ((0, 0), (0, 1), (1, 1))]
        scaled_information.append(scale**4 * efficient_information(*contributions[:2], defect, contributions[2]))
    np.testing.assert_allclose(scaled_information, 16.7063, rtol=0.015)
    print("Two-site scaled information " + ", ".join(f"{value:.6f}" for value in scaled_information) + ".")


if __name__ == "__main__":
    for length, inverse_temperature, defect in [(4, 2.1, 0.43), (5, 2.8, -0.61), (4, 2.1, 0)]:
        check_fock_space(length, inverse_temperature, defect)
    positive = information_terms(80, 8.0, 0.63)
    negative = information_terms(80, 8.0, -0.63)
    np.testing.assert_allclose(positive, np.array(negative) * [1, -1, 1, 1], atol=1e-13)
    print("Fock-space QFI, nominal populations, efficient Gaussian SLD, and defect-sign checks passed.")
    check_asymptotic_examples()
    check_finite_length()
    check_local_readout()
