"""Check the work and delayed error of two receivers. Requires only NumPy."""
import numpy as np

c = 1 / np.sqrt(2.)
E = np.diag([1., 0.])
PLUS = np.full((2, 2), 0.5)


def close(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def entropy(x):
    close(x, x.T)
    close(np.trace(x), 1)
    eig = np.linalg.eigvalsh(x)
    if eig[0] < -1e-12:
        raise ValueError("negative eigenvalue")
    eig = eig[eig > 0]
    return -eig @ np.log(eig)


def finite(p, A, B):
    """Solve the stationary recursion before evaluating either score."""
    def step(pair):
        out = np.zeros_like(pair)
        error = 0.
        for old in (0, 1):  # Previous mismatch with the stored sign
            for flip, weight in enumerate((1-p, p)):
                new = old ^ flip
                K = (B, A)[new]
                state = weight * pair[old]
                silent = K @ state @ K.T
                click = np.trace(state - silent)
                out[new] += silent
                out[1-new] += click * E
                # A click toggles the report for the PREVIOUS hidden sign.
                error += np.trace(silent) if old else click
        return out, error

    basis = np.eye(8).reshape(8, 2, 2, 2)
    system = np.eye(8) - np.array([step(x)[0].ravel() for x in basis]).T
    system[0] = [np.trace(x[0]+x[1]) for x in basis]
    pair = np.linalg.solve(system, np.eye(8)[0]).reshape(2, 2, 2)
    updated, error = step(pair)
    close(updated, pair)
    R, M = pair
    # Conditional on the stored sign, rotate its signal to |0>.
    F, H = (1-p)*R + p*M, p*R + (1-p)*M
    conditional = entropy(np.kron(F, E) + np.kron(H, PLUS)) - entropy(R+M)
    return error/p, 1 - np.log(p) - conditional/p


def check(r, expected):
    u = np.sqrt(1-r*r)
    A = np.array([[c, 0], [c*u, -r]])
    B = np.diag([1., -c*r])
    V, w = u/(1+c*r), (1-c*r)/(1+c*r)
    d = np.linalg.eigvalsh([[1, c*V], [c*V, w]])
    target = [w+r*r, d @ np.log(d) - w*np.log(w)]
    close(target, expected)

    # Rebuild the limiting Gram matrix from first-click amplitudes.
    cols = np.array([np.linalg.matrix_power(A, j)[:, 0] for j in range(180)])
    clicks = cols @ [c*r, u]
    tails = np.array([clicks[j:j+100] for j in range(80)])
    close(tails @ tails.T, cols[:80] @ cols[:80].T)
    close(cols.T @ cols, [[2, V], [V, w]])
    close(np.abs(np.arange(len(clicks))-1) @ (clicks**2), target[0])

    print(f"r={r:.10f}  limit error/p={target[0]:.10f}  C={target[1]:.10f}")
    for p in (1e-3, 1e-5, 1e-7):
        err, coef = finite(p, A, B)
        print(f"  p={p:g}  error/p={err:.10f}  scaled work={coef:.10f}")
        close(err, target[0], 4*p)
        close(coef, target[1], 5*p*np.log(1/p))


if __name__ == "__main__":
    root = c
    for _ in range(8):
        root -= (root*(1+c*root)**2 - c) / ((1+c*root)*(1+3*c*root))
    check(root, [0.718437974822896, 0.357438417880237])
    check(0., [1., 0.553303299720516])
