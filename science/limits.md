# The ceiling, the exceptions and a working receiver

[Proof map](README.md) · [Delay proof](delay.md) · [Finite checks](../verification/README.md)

The strict improvement is compatible with arbitrarily small remaining gains. A receiver that stores a short recent history already gives a quantitative upper bound on what more elaborate machines can gain.

## How close is a rolling buffer?

Write $`S_L=S(A_1\cdots A_L)`$ and $`S_0=0`$. Store the last $`L`$ carriers untouched in a shift register and discard the oldest on each arrival. The dimension is $`2^L`$. After filling, its mean work value is

```math
W^{(L)}=\ln 2-(S_{L+1}-S_L).
```

The conditional entropies decrease by strong subadditivity and stationarity. Their limit is the entropy rate by averaging. Every receiver's memory is obtained by a channel on the past with independent initialization, so its predictive information cannot exceed that of the past. The buffers attain the limit. This gives the [known ceiling](../references/README.md)

```math
W_*=\lim_{L\to\infty} W^{(L)}
=\ln 2-\lim_{L\to\infty} S_L/L.
```

For the binary chain set $`\lambda=|1-2q|`$. A source-specific estimate is

```math
0\le W_*-W_{2^L}\le W_*-W^{(L)}
\le \lambda^{L+1}\ln 2.
```

**Proof.** Let $`U`$ be an arbitrary older block, ending at hidden bit $`X_0`$. Let $`B_j=A_1\cdots A_j`$ be the recent record. Start with $`I(U:X_0)\le\ln 2`$ since the bit is classical. The transition can be sampled by an independent flag. With probability $`\lambda`$ use a deterministic permutation of the bit, keeping it for $`q\le 1/2`$ or flipping it otherwise. In the other branch replace it by a fresh fair bit.

Giving the flag to the observer increases or preserves conditional mutual information. Its independence makes the flag term zero, and the fresh-bit branch contributes zero. Thus

```math
I(U:X_{j+1}\mid B_j)\le\lambda I(U:X_j\mid B_j).
```

Appending the next emission while keeping its classical bit preserves the left side. By the chain rule it then splits into the information about the emission and the residual information about the bit given the enlarged recent record. Both terms are nonnegative. Propagating the residual for $`L`$ emissions and bounding the next emission gives $`I(U:A_{L+1}\mid B_L)\le\lambda^{L+1}\ln 2`$. Let the older block grow. The argument also covers $`L=0`$.

For a fixed mixing source the buffer therefore needs only logarithmically many qubits in the inverse target error. The proof of strictness gives no matching dependence on that error.

## When the classical supremum reaches the ceiling

**Commuting signals.** Measure in a common eigenbasis and retain the last $`L`$ outcomes. The joint state is already diagonal in the product basis, so the classical register preserves exactly the correlations of the quantum buffer with the next carrier. Take the supremum over finite lengths.

**Independent bits.** At $`q=1/2`$ the next carrier is independent of all past operations. The memoryless value is optimal.

**Deterministic transitions.** At $`q=0`$ or $`q=1`$, one fair starting bit fixes the entire sequence. Identical emissions are trivial. Otherwise a binary measurement whose outcome probabilities differ on the two states exists. On finitely many odd-numbered carriers, the hidden bit is the same, and the outcomes are independent given that bit. A threshold on the empirical frequency estimates it with error tending to zero as the training length grows.

After training, keep the estimate and time parity. For each fixed training length this is a finite classical machine. The estimate of the current bit has the same error $`e`$ at every subsequent step. The difference between the predictive information with the true bit and with its estimate is at most $`h_2(e)`$, by conditional independence and the binary error bound. The true bit upper bounds every receiver by data processing. Take the long-run mean first and then increase the training length. This proves equality of the classical and unrestricted suprema in both cases.

These exhaust the exceptions in the [theorem](model.md). Even weak depolarization of two distinct nonorthogonal pure signals preserves the hierarchy until the commutator vanishes. There is no uniform gain claimed as a boundary is approached.

## What the numbers mean

For switch probability one quarter and pure signals $`|0\rangle`$ and $`(|0\rangle+|1\rangle)/\sqrt 2`$, direct enumeration gives the following [reproducible values](../verification/README.md).

| Qubits in the buffer | Work per carrier in units of kBT | Gain over the previous row |
|---:|---:|---:|
| 0 | 0.27665165 | — |
| 1 | 0.32947050 | 0.05281885 |
| 2 | 0.33279895 | 0.00332845 |
| 3 | 0.33311224 | 0.00031329 |
| 4 | 0.33314488 | 0.00003264 |
| 5 | 0.33314844 | 0.00000357 |

The first row discards all history. In contrast, a machine of coherent dimension one may keep a classical history. **None of the rows is asserted to optimize its memory budget.** The theorem compares the separately optimized suprema, and it leaves the optimal controller and the size of successive increments open.
