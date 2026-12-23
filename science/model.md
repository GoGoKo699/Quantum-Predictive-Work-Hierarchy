# A one-bit source and a finite predictor

[Home](../README.md) · [Proof map](README.md) · [Next — information lost in a block](window.md)

A box remembers one fair bit. At each tick it emits a qubit according to the bit and then flips the bit with probability $`q`$. The receiver knows the two states and the switching probability. The box never reveals the bit. How much does one additional qubit of receiver memory buy?

## The result

Write $`W_D`$ for the best long-run mean work value in units of $`k_B T`$ per carrier, with coherent dimension at most $`D`$ and any finite amount of classical memory. Supremum is understood throughout. Write $`W_*`$ for the supremum over all finite dimensions.

**Theorem.** For any pair of qubit density operators $`\sigma_0,\sigma_1`$, the following condition is necessary and sufficient for strict improvement at every doubling.

```math
0\lt q\lt 1,\qquad q\ne \tfrac12,\qquad
[\sigma_0,\sigma_1]\ne 0.
```

When the condition holds, for every positive integer $`D`$,

```math
W_D \lt W_{2D} \lt W_* .
```

Otherwise $`W_1=W_*`$. Equality here allows a sequence of larger finite classical records. For pure states the commutator condition means that the absolute inner product is strictly between zero and one.

| Memory at an input boundary | Permitted resource |
|---|---|
| Classical label | A finite set chosen separately for each machine |
| Quantum register | At most $`D`$ dimensions for each label |
| Delayed update | Same register and one extra qubit, with a classical start flag |

The receiver can process the incoming qubit jointly with memory. All information available to the receiver at a later step must pass through its declared memory. A classical label carries no coherence between values. There is no feedback to the generator, shared initial information, or separate record of work outcomes available for future decisions.

## The stream and the machine

Let $`X_t`$ be the bit at tick $`t`$, initially uniform, with symmetric transition matrix having diagonal $`p=1-q`$ and off-diagonal $`q`$. Given the bits, the carriers $`A_t`$ are in the product of their respective states $`\sigma_{X_t}`$. Average this product over the chain **before** computing entropy. The stream is stationary and separable.

Start the memory $`M_1`$ independently. At every step a fixed quantum channel maps $`M_t A_t`$ to $`M_{t+1} O_t`$. Classical registers are block diagonal. Equivalently an instrument for each incoming label chooses an outgoing label and quantum state. The outgoing carrier leaves permanently. An ancillary system that survives the step counts as memory. Finite classical control, including a clock with finitely many states, is permitted.

## What the work measures

We use the [mean work value of Gerhold and Fiderer](../references/README.md). With fully degenerate Hamiltonians at both endpoints and natural logarithms, the value of a step is the entropy increase

```math
w_t=S(M_{t+1}O_t)-S(M_t A_t).
```

For a fixed memory update we can prepare an independent maximally mixed outgoing qubit. This attains the largest output entropy by subadditivity and leaves the memory and future unchanged. For this choice,

```math
w_t=\ln 2-S(A_t)+I(M_t:A_t)
     +S(M_{t+1})-S(M_t).
```

Here $`I(U:V)=S(U)+S(V)-S(UV)`$. Classical records are included in both memory entropies. At fixed machine size the last two terms telescope to a bounded total. With independent thermal outputs each machine therefore has mean value equal to the memoryless baseline plus its mean predictive information,

```math
\overline w=\ln 2-S(A_1)+
\lim_{n\to\infty}\frac{1}{n}\sum_{t=1}^n I(M_t:A_t).
```

For any other output this expression is an upper bound. Take the long-run mean first, then the supremum over machines. This order prevents a growing uncharged tape from absorbing entropy. The value measures a mean free-energy change. Operational realizations in the cited work have separate assumptions about learning or parallel copies. No claim of attaining this value step by step with one engine is needed.

### Existence of the mean

The joint state of hidden bit and memory evolves by a fixed finite-dimensional channel. Each marginal in the entropy formula is a fixed linear image of that state. Powers of the channel are bounded, so unit-modulus eigenvalues have no nontrivial Jordan blocks. Each matrix entry is a finite sum of phases raised to the time index plus a term tending to zero. Polynomials in these entries and their conjugates have convergent time averages by geometric summation. Uniform polynomial approximation of continuous functions on the compact state space gives the same conclusion for entropy, including at zero eigenvalues.

## Proof route

The [block argument](window.md) shows that some predictive information must disappear when a long enough block is processed. [Delaying the update](delay.md) turns that loss into a strict gain with one more qubit. The [limiting cases](limits.md) identify the ceiling and show when classical memory alone can approach it.
