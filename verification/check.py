"""Deterministic finite-block checks for the symmetric two-state qubit source."""

from itertools import product
from math import log, sqrt

import numpy as np


TOL = 2e-11
BITS = (0, 1)
UNIT = np.eye(2)
REFERENCE = [
    0.276651649860,
    0.329470501713,
    0.332798948880,
    0.333112236143,
    0.333144875535,
    0.333148443332,
]


def close(actual, expected, label):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0, err_msg=label)


def positive(matrix, label):
    close(matrix, matrix.conj().T, label)
    spectrum = np.linalg.eigvalsh(matrix)
    if not np.all(np.isfinite(spectrum)) or spectrum[0] < -TOL:
        raise AssertionError(f"{label} has invalid spectrum {spectrum}")
    return spectrum


def entropy(rho):
    """Von Neumann entropy with natural logarithms and 0 log 0 = 0."""
    close(np.trace(rho), 1, "state normalization")
    eigenvalues = positive(rho, "density matrix")
    p = eigenvalues[eigenvalues > 0]
    return -float(p @ np.log(p))


def trace_first(rho):
    d = len(rho) // 2
    return np.trace(rho.reshape(2, d, 2, d), axis1=0, axis2=2)


def trace_last(rho):
    d = len(rho) // 2
    return np.trace(rho.reshape(d, 2, d, 2), axis1=1, axis2=3)


def measure_last(rho):
    """Keep a computational-basis outcome as a classical register."""
    labels = np.arange(len(rho)) % 2
    return rho * (labels[:, None] == labels[None, :])


def hybrid_gain(block):
    """Compare one bit plus one qubit with its one-step delayed update."""
    # The four factors are target, new arrival, stored qubit and old record.
    delayed = measure_last(block)
    immediate = measure_last(trace_last(delayed))

    def information(joint):
        d = len(joint) // 2
        marginal = np.trace(joint.reshape(2, d, 2, d), axis1=1, axis2=3)
        full = entropy(marginal) + entropy(trace_first(joint)) - entropy(joint)
        conditional = 0.0
        for label in BITS:
            branch = joint[label::2, label::2]
            probability = np.trace(branch)
            branch = branch / probability
            conditional += probability * (entropy(branch) - entropy(trace_first(branch)))
        close(full, entropy(marginal) - conditional, "classical branch average")
        return full

    gain = information(delayed) - information(immediate)
    if gain < -TOL:
        raise AssertionError("hybrid update increased mutual information")
    return gain


def enumerate_paths(length, q, kets):
    """Return the two block states conditioned on the final hidden bit."""
    states = np.zeros((2, 2**length, 2**length))
    for path in product(BITS, repeat=length):
        flips = sum(a != b for a, b in zip(path, path[1:]))
        probability = 0.5 * q**flips * (1 - q)**(length - 1 - flips)
        ket = np.ones(1)
        for bit in path:
            ket = np.kron(kets[bit], ket)  # Newest factor on the left
        states[path[-1]] += 2 * probability * np.outer(ket, ket.conj())
    return states


def check_filters(joint, previous, emissions, transition, q, c):
    """Extract both past states from the joint state of next qubit and past."""
    if q == 0.5:
        close(joint, np.kron(emissions.mean(0), previous.mean(0)), "iid control")
        return
    future = np.einsum("ij,jab->iab", transition, emissions)
    contrast = (emissions[0] - emissions[1]) / ((1 - 2 * q) * (1 - c**2))
    for i, dual in enumerate((UNIT + contrast, UNIT - contrast)):
        for j in BITS:
            close(np.trace(dual @ future[j]), 2 * (i == j), "dual pairing")
        dim = len(previous[i])
        extracted = trace_first(np.kron(dual, np.eye(dim)) @ joint)
        close(extracted, previous[i], "dual extraction")


def check_source(q, c):
    kets = np.array([[1, 0], [c, sqrt(1 - c**2)]])
    emissions = np.array([np.outer(v, v.conj()) for v in kets])
    transition = np.array([[1 - q, q], [q, 1 - q]])
    lower = min(q, 1 - q)
    states = np.ones((2, 1, 1))
    blocks = [np.ones((1, 1))]

    for length in range(1, len(REFERENCE) + 1):
        prior = states
        mixtures = np.einsum("ij,jab->iab", transition, prior)
        states = np.array([np.kron(emissions[i], mixtures[i]) for i in BITS])
        paths = enumerate_paths(length, q, kets)
        close(states, paths, f"conditioned states at length {length}")
        joint = paths.mean(0)
        older = blocks[-1]
        close(trace_first(joint), older, "newest marginalization")
        close(trace_last(joint), older, "oldest marginalization")
        check_filters(joint, prior, emissions, transition, q, c)

        for mixture in mixtures:
            positive(mixture - 2 * lower * older, "conditional lower bound")
        positive(joint - lower * (1 - c) * np.kron(UNIT, older),
                 "block lower bound")
        blocks.append(joint)

    entropies = np.array([entropy(block) for block in blocks])
    work = log(2) - np.diff(entropies)
    close(work[0], log(2) - entropy(np.diag([(1 + c) / 2, (1 - c) / 2])),
          "one-symbol spectrum")

    # In a joint block the leftmost qubit is the prediction target.
    # A rolling update discards the oldest qubit on the right.
    for length in range(1, len(work)):
        joint = blocks[length + 1]
        delayed = entropy(trace_first(joint)) + entropies[1] - entropy(joint)
        updated = trace_last(joint)
        immediate = entropy(trace_first(updated)) + entropies[1] - entropy(updated)
        close(delayed - immediate, work[length] - work[length - 1],
              "one-step delay gain")
        if delayed < immediate - TOL:
            raise AssertionError("discarding a qubit increased mutual information")
    return work, hybrid_gain(blocks[4])


def check_bell_overlap():
    """Saturate the D/4 overlap bound with a four-outcome instrument."""
    n = 4
    bell = np.eye(n).ravel() / sqrt(n)
    for dim in (1, 2, 3):
        normalization = np.zeros((n, n))
        overlap = 0.0
        for start in range(n):
            # Send the cyclic subspace label classically and its state coherently.
            indices = [(start + i) % n for i in range(dim)]
            decoder = np.eye(n)[:, indices]
            encoder = decoder.T / sqrt(dim)
            normalization += encoder.T @ encoder
            branch = np.kron(np.eye(n), decoder @ encoder) @ bell
            overlap += abs(bell @ branch)**2
        close(normalization, np.eye(n), "instrument normalization")
        close(overlap, dim / n, "maximally entangled overlap")


def main():
    work, hybrid = check_source(0.25, 1 / sqrt(2))
    close(work, REFERENCE, "work table")
    close(hybrid, 0.001569898480, "hybrid delay gain")
    close(check_source(0.75, 1 / sqrt(2))[0], work, "alternating relabeling")
    check_source(0.61, 0.4)
    iid, iid_gain = check_source(0.5, 1 / sqrt(2))
    close(iid, np.full_like(iid, work[0]), "independent symbols")
    close(iid_gain, 0, "hybrid independent symbols")
    check_bell_overlap()

    print("L   D     work (nats)     delay gain (nats)")
    for length, value in enumerate(work):
        gain = "-" if length == 0 else f"{value - work[length - 1]:.12f}"
        print(f"{length}  {2**length:2d}   {value:.12f}   {gain:>14}")
    print(f"Hybrid delay gain (nats)  {hybrid:.12f}")
    print("All finite-block checks passed.")


if __name__ == "__main__":
    main()
