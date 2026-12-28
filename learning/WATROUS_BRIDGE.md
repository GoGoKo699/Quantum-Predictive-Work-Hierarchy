# From quantum channels to a prediction engine

[Home](../README.md) · [Milestones](MILESTONES.md) · [Science](../science/README.md)

The educational anchor is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge, 2018). Section and theorem numbers refer to the [author's standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf). You can start with a pair of qubits and consult the sections below as needed.

## M01–M06 · Build a two-carrier state

Read §§2.1 and 2.2.2 on states and channel representations. Here a classical choice of a preparation is hidden from the observer. Let the source send $`|0\rangle`$ for zero and $`|+\rangle`$ for one. Use $`P_0,P_1`$ for the two projectors. A quarter of ticks switch the bit. The two-carrier density operator is

```math
\rho_{12}=\tfrac38(P_0\otimes P_0+P_1\otimes P_1)
+\tfrac18(P_0\otimes P_1+P_1\otimes P_0).
```

The coefficients are path probabilities. Each carrier alone is the same equal mixture. Measuring both in the computational basis gives two ones with probability $`3/32`$, whereas independent carriers with the same marginals would give $`1/16`$. The memory exploits correlations even though the state is a mixture of products.

A classical register is a direct sum of branches. In each branch of an encoding followed by a decoding, the matrix product factors through the surviving quantum register. A long list of classical labels increases the number of products. It cannot raise the rank of any single product. This is the distinction used in the [window lemma](../science/window.md).

## M07–M13 · Put an entropy balance on the device

Use §§5.2.1–5.2.3, especially strong subadditivity in Theorem 5.36. The book uses $`H`$ for entropy. Here $`S`$ uses natural logs. Multiply values in bits by $`\ln 2`$ to get nats. The work convention in the [source model](../science/model.md) is an extra physical assumption.

With an independent thermal output the device gains the outgoing entropy $`\ln 2`$ and loses the conditional entropy of the arriving qubit given the memory. Memory entropy changes cancel between consecutive steps. For a receiver that keeps nothing, inserting one parking slot changes the predictive information from zero to

```math
I(A_1:A_2)=2S(\rho_1)-S(\rho_{12}).
```

The tiny two-carrier example already gives a gain of about 0.05282 nats. The optimized classical machine can also exploit correlations. Comparing this number with zero alone would miss the challenge of beating **all** classical strategies.

## M14–M23 · Why the answer involves matrix rank

Return to §2.2.2 and use §4.2.2 for intuition about fixed points. The recovered channel here need not be unital. The [mixed-state proof](../science/mixed.md) derives the commutations it needs using a faithful fixed state.

Imagine that compression preserved all information about the next carrier. Recovery would have to preserve the two operator coefficients of its two possible conditional states. For pure emissions, preserving each last signal forces the corresponding support to stay put. The overlap of the two signal vectors then forces the same action on both prefixes. Repeat until no qubits remain. Two qubits in the block already require four coherent dimensions for exact preservation.

Noise removes that simple support argument. For a full-rank first branch, multiply the second conditional state by the inverse of the first on the right. Right eigenvectors of this ratio can overlap. This explains why the proof uses adjoints of spectral idempotents to find independent vectors in **one** Kraus range. Compare the [commuting control](../verification/README.md), where distinct eigenvalues alone give no such conclusion.

## M24–M30 · Turn local losses into a rate

Review §3.2.3, particularly Theorem 3.33 on fidelity and trace distance. Two additional tools come from the [research references](../references/README.md). Approximate recovery converts a small loss into a small reconstruction error. Conditional entropy continuity converts the accumulated error back into a bound that depends on the dimension of the next carrier.

The delicate point is which reference is preserved. Recovery initially protects only the next qubit. The [dual matrices](../science/delay.md) separate errors for each hidden bit, so the corresponding conditional futures can replace that qubit. This allows the recoveries to be composed backwards over a whole window. If all updates were arbitrarily good, the recovered window would contradict the rank requirement.

Finally, trace both sides of the [ceiling estimate](../science/limits.md). A shift register exploits recent inputs. The random reset in the transition reduces the value of everything older. Together these explain how strict improvements at every finite size coexist with a finite ceiling.

## M30 · Read the clock before taking entropy

For the [reporting constraint](../science/tracking.md), use Watrous §§2.2–2.3 for the instrument and [Theorems 5.35–5.36](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) for data processing. Draw two input boundaries. At the first, the memory predicts the carrier about to arrive. At the second, it already contains the result used to report the earlier sign. Using this later memory to score the earlier arrival gives the predictor information it did not yet have.

Start with the delayed test. Its two small joint eigenvalues have slopes one plus and one minus the overlap. Their sum is two, while the memory's small eigenvalue has slope one. Subtract the entropies. Explain which term survives when comparing with a receiver that makes fewer mistakes.
