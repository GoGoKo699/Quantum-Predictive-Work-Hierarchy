"""Compare mixed-qubit block ratios with spectra built from local eigenvectors."""

from itertools import product

import numpy as np


TOL = 1e-9
ZERO = np.diag([0.7, 0.3])
CASES = {
    "full": np.array([[0.5, 0.2j], [-0.2j, 0.5]]),
    "mixed/pure": np.array([[0.5, 0.5], [0.5, 0.5]]),
    "commuting": np.diag([0.4, 0.6]),
}


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=TOL)


def ratio(b, a):
    """Compute B A^{-1} by a right solve."""
    return np.linalg.solve(a.T, b.T).T


def paths(length, signals, q):
    """Sum subnormalized states in chronological order, grouped by final bit."""
    blocks = np.zeros((2, 2**length, 2**length), complex)
    for word in product((0, 1), repeat=length):
        flips = sum(i != j for i, j in zip(word, word[1:]))
        state = np.array([[0.5 * q**flips * (1 - q)**(length - 1 - flips)]])
        for bit in word:
            state = np.kron(state, signals[bit])
        blocks[word[-1]] += state
    return blocks


def overlap_count(raw, values, basis, singular):
    """Count independent adjoint spectral images of one right eigenvector."""
    close(raw @ basis, basis * values)
    # The all-b word isolates a positive value in the singular case.
    index = len(values) - 1 if singular else np.argmax(values)
    y = basis[:, index]
    ordered = np.sort(values)
    unique = ordered[np.r_[True, np.diff(ordered) > TOL]]
    masks = np.abs(values[:, None] - unique) < TOL
    close(masks.sum(axis=1), 1)
    close(masks.sum(axis=0)[masks[index]], [1])
    adjoint = basis.conj().T
    coordinates = adjoint @ y
    images = np.linalg.solve(adjoint, masks * coordinates[:, None])
    close(raw.conj().T @ images, images * unique)
    count = np.linalg.matrix_rank(images, tol=TOL)
    close(count, np.sum(np.max(np.abs(masks * coordinates[:, None]), axis=0) > TOL))
    return len(unique), count


def check(name, one, q):
    p = 1 - q
    local = ratio(one, ZERO)
    roots, vectors = np.linalg.eig(local)
    close(roots.imag, 0)
    order = roots.real.argsort()
    roots, vectors = roots.real[order], vectors[:, order]
    singular = name == "mixed/pure"
    # Trivial initial register and uniform bit give H = 1.
    previous, basis, values = np.ones((1, 1)), np.ones((1, 1)), np.ones(1)
    results = []
    for length in range(1, 5):
        a, b = paths(length, (ZERO, one), q)
        close([np.trace(a), np.trace(b)], [0.5, 0.5])
        raw = ratio(b, a)
        eye = np.eye(len(previous))
        factor = ratio(q * eye + p * previous, p * eye + q * previous)
        close(raw, np.kron(factor, local))
        previous = raw
        values = np.kron((q + p * values) / (p + q * values), roots)
        basis = np.kron(basis, vectors)
        distinct, count = overlap_count(raw, values, basis, singular)
        close(distinct, length + 1 if singular else 2**length)
        close(count, 1 if name == "commuting" else distinct)
        if length >= 2:
            results.append(f"{distinct}/{count}")
    return "  ".join(results)


if __name__ == "__main__":
    print("q     signals      distinct/overlap for L = 2, 3, 4")
    for flip in (0.25, 0.75):
        for label, emission in CASES.items():
            print(f"{flip:.2f}  {label:11s}  {check(label, emission, flip)}")
    print("All ratio checks passed.")
