# Finite-block checks

How much does an extra stored qubit help a receiver that keeps the last few inputs? The [script](check.py) sums over every hidden path of up to six symbols. It also checks a receiver with a persistent classical bit. See the [main results](../README.md), [source and receiver model](../science/model.md) and [limits of the conclusions](../science/limits.md).

## Reproduce the calculation

Run the following command from the repository root with Python 3 and NumPy installed. The calculation uses no random samples or external data. It was tested with Python 3.12.16 and NumPy 2.3.5.

```sh
python3 verification/check.py
```

The expected output for flip probability `q = 1/4` and overlap `c = 1/√2` is

```text
L   D     work (nats)     delay gain (nats)
0   1   0.276651649860                -
1   2   0.329470501713   0.052818851853
2   4   0.332798948880   0.003328447167
3   8   0.333112236143   0.000313287264
4  16   0.333144875535   0.000032639392
5  32   0.333148443332   0.000003567797
Hybrid delay gain (nats)  0.001569898480
All finite-block checks passed.
```

The last printed digits may vary with the numerical library. The script checks the work values and matrix identities to absolute tolerance `2e-11` and exits with an error if a check fails.

## Read the table

The rolling receiver retains the last `L` unmeasured qubits, so its coherent memory dimension is `D = 2^L`. With natural logarithms, let `S_L` be the entropy of an `L`-symbol block and set `S_0 = 0`. Stationarity gives the work value per symbol

`W^(L) = ln 2 − S(next | last L) = ln 2 − S_(L+1) + S_L`.

The first row includes the work available from the single-symbol marginal. The predictive information in row `L` is `W^(L) − W^(0)`. The gain in that row is `W^(L) − W^(L−1)`. It compares delaying the shorter receiver's update by one step with immediately discarding its oldest qubit. The script calculates both mutual informations directly from the joint state and compares their difference with the work increment.

The hybrid example stores the latest qubit and one classical bit obtained by measuring the preceding qubit in the computational basis. Its update discards the old bit, measures the stored qubit, and stores the new arrival. Delaying that update increases the coherent dimension from 2 to 4 while retaining one classical bit. The script computes the predictive information both from the full state with a classical register and by averaging conditional entropies over its two branches.

## What the checks cover

- **Hidden paths and recursion.** The bit starts uniformly. A string with `f` flips in `m` symbols has probability `q^f (1−q)^(m−1−f) / 2`. Each string supplies a tensor product of the pure emissions `(1, 0)` and `(c, √(1−c²))`. The script groups these products by the last bit and compares them with the recursion that prepends the newest qubit. Tracing either end of the averaged state must recover the shorter block.
- **Dual operators.** If `P_i` denotes the emission projector, the two operators `I ± (P_0 − P_1) / ((1−2q)(1−c²))` extract the conditional past states from the joint next–past state. The factor of two in their dual pairing cancels the stationary probability of each bit. These linear operators need not be positive and have no measurement interpretation here.
- **Additional operator bounds.** Write `r = min(q, 1−q)` and let `ω_m` denote the averaged block. The script checks that the conditional mixture of older states dominates `2r ω_(m−1)` and that `ω_m` dominates `r(1−c) I ⊗ ω_(m−1)` in positive semidefinite order. The [pure-state proof](../science/window.md) uses the supports of the conditional states.
- **Coherent dimension.** Four overlapping cyclic subspaces of dimension `D` in dimension 4 give a concrete compression instrument for `D = 1, 2, 3`. It sends the subspace label classically and the projected state coherently. The script checks normalization and the squared overlap `D/4` with a maximally entangled state after decoding.
- **Parameter controls.** Alternating the hidden bit labels converts `q = 1/4` to `3/4` without changing block entropies. A further run uses `q = 0.61` and `c = 0.4`. At `q = 1/2` the dual formula is singular. This independent-source control checks factorization and zero gains instead.

These computations give achievable values for specific receivers. They neither optimize over all instruments and finite classical registers nor establish a uniform information gap. The Bell example checks equality for one family of channels. The general dimension bound and the passage from finite windows to time averages require the analytical argument.

## Check the mixed-state ratio argument

Run [ratios.py](ratios.py) from the repository root with the same dependencies.

```sh
python3 verification/ratios.py
```

The expected output is

```text
q     signals      distinct/overlap for L = 2, 3, 4
0.25  full         4/4  8/8  16/16
0.25  mixed/pure   3/3  4/4  5/5
0.25  commuting    4/1  8/1  16/1
0.75  full         4/4  8/8  16/16
0.75  mixed/pure   3/3  4/4  5/5
0.75  commuting    4/1  8/1  16/1
All ratio checks passed.
```

With a trivial initial register and a stationary bit, the script enumerates all paths and appends the qubits in chronological order. It compares the resulting ratio `B_L^1 (B_L^0)^−1` with the [operator recursion](../science/mixed.md) and checks the product right eigenvectors against the enumerated matrix. The first signal is diagonal with probabilities 0.7 and 0.3. The second is a full-rank state with imaginary off-diagonal entries, a pure equal superposition, or a diagonal control.

Each entry gives the number of distinct eigenvalues followed by the number of eigenspaces with nonzero overlap with a selected right eigenvector. The script selects a largest-eigenvalue vector for two full-rank states and the all-`b` word for the mixed/pure pair. It also checks the rank of the vectors obtained by applying the adjoints of the spectral idempotents to that vector. Comparisons use absolute tolerance `1e-9`.

At four carriers the commuting pair has 16 distinct values, but the selected vector meets only one eigenspace. This illustrates why the [rank argument](../science/mixed.md) needs nonorthogonality. The observed counts for these examples give no universal growth law.

## Reproduce the simultaneous scores

Run `python3 verification/tracking.py` with NumPy. The [program](tracking.py) solves an eight-component fixed-point equation with a trace constraint at three flip probabilities. It checks the previous sign after the update and computes the conditional entropy from the joint state before the update. At a flip probability of $`10^{-7}`$, the scaled work coefficients are approximately 0.357442 and 0.553306, approaching 0.357438 and 0.553303. The program also checks the silent Gram matrix against tails of click amplitudes. These are finite numerical checks of the [two explicit receivers](../science/tracking.md). The bound for all instruments uses the analytic equality argument.
