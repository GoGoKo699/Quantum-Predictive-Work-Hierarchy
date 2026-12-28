# A 30-milestone route through predictive work

[Home](../README.md) · [Watrous bridge](WATROUS_BRIDGE.md) · [Proof map](../science/README.md)

The first 11 questions build a common language for the source, the receiver and the work account. The next 19 follow the proof from a single delayed update through the two rank arguments to the optimized long-run result. The section numbers point to [Watrous, 2018](https://cs.uwaterloo.ca/~watrous/TQI/). Each linked science page supplies the application.

## Background and preliminaries

### M01 · What carries a signal?

A qubit density operator describes preparations with the same measurement statistics. Identify which features survive averaging over the hidden bit.

Starting point · Watrous §2.1 · [Work model](../science/model.md)

### M02 · Can one basis read both states?

Diagonalize commuting signals together. For a nonorthogonal pure pair, explain why measuring one projector can disturb the other signal.

Builds on M01 · Watrous §2.1–2.3 · [Ceiling and exceptions](../science/limits.md)

### M03 · What does the generator remember?

Follow a sample path of the fair bit. Its transition fixes the next-bit distribution once the current bit is known.

Builds on M01 · Watrous §1.2.2 · [Work model](../science/model.md)

### M04 · Which state enters an entropy?

Form the weighted sum of product states before taking entropy. Distinguish a separable stream from a stream of independent qubits.

Builds on M01, M03 · Watrous §2.1 · [Window lemma](../science/window.md)

### M05 · Where can information persist?

Resolve a channel into classical outcomes and a residual quantum register. Count every quantum system carried across a boundary.

Builds on M01 · Watrous §2.2–2.3 · [Work model](../science/model.md)

### M06 · How does dimension constrain a channel?

Factor a decoded Kraus matrix through one memory branch. Explain why many small branches need not sum to a low-rank channel matrix.

Builds on M05 · Watrous §2.2.2 · [Window lemma](../science/window.md)

### M07 · How is prediction measured?

Express mutual information as the reduction of next-carrier entropy when memory is supplied. Include correlations inaccessible to a chosen measurement.

Builds on M04, M05 · Watrous §5.2.1 · [Work model](../science/model.md)

### M08 · What can processing destroy?

Dilate an update and identify its information loss with a conditional mutual information. Use strong subadditivity to fix its sign.

Builds on M05, M07 · Watrous §2.2.2, 5.2.3 · [Delay proof](../science/delay.md)

### M09 · When can we undo an update?

Connect high root fidelity with small trace distance. Separate the existence of a recovery map from a physical operation of the engine.

Builds on M08 · Watrous §3.2.3 · [Delay proof](../science/delay.md)

### M10 · What survives in a long run?

Sum the memory entropy changes at fixed size and bound the endpoint term. Explain why increasing the register during a run changes the accounting.

Builds on M05, M07 · Watrous §5.2.2 · [Work model](../science/model.md)

### M11 · How does work become prediction?

Combine the optimal discarded output, entropy balance and memory budget into a single optimization. Distinguish work value from per-run delivery.

Builds on M07, M08, M10 · Watrous §5.2 · [Work model](../science/model.md)

## Narrative and innovation

### M12 · Why wait one arrival?

Track the parked qubit through two ticks. Verify that the output leaves on time and the extra register costs one qubit.

Builds on M11 · Watrous §2.2 · [Delay proof](../science/delay.md)

### M13 · Where does the extra work come from?

Write the difference in the two predictive informations as the loss of the original update. A fresh register can make this difference vanish once.

Builds on M08, M12 · Watrous §5.2 · [Delay proof](../science/delay.md)

### M14 · Why compare whole windows?

Distinguish improvement of each controller from improvement of the supremum. Identify the need for a uniform positive bound.

Builds on M11, M13 · Watrous §5.2 · [Window lemma](../science/window.md)

### M15 · How can classical labels be unlimited?

Copy the incoming label to the final observer and condition on it. Check which way the information loss changes.

Builds on M05, M14 · Watrous §5.2.1 · [Window lemma](../science/window.md)

### M16 · What does a window preserve?

Propagate two subnormalized initial matrices with the hidden transition. Recover the window state by summing the final branches.

Builds on M04, M15 · Watrous §2.1 · [Window lemma](../science/window.md)

### M17 · Why is one future qubit enough?

Use the independent conditional next states to separate two operator coefficients. Identify the transition that would make the separation singular.

Builds on M09, M16 · Watrous §1.1, 2.2 · [Window lemma](../science/window.md)

### M18 · What does a pure signal force?

Track the support of a fixed positive operator through each Kraus matrix. Use a nonzero inner product to align the two prefix actions.

Builds on M02, M06, M17 · Watrous §2.2.2 · [Window lemma](../science/window.md)

### M19 · How does one qubit force the whole block?

Invert the mixing matrix and repeat the support argument. A coherent register that preserves all prediction must pass the whole pure block.

Builds on M18 · Watrous §2.2.2 · [Window lemma](../science/window.md)

### M20 · What replaces a pure support under noise?

Restrict to the faithful zero branch. Derive commutation with the ratio and with its adjoint from two positive sums.

Builds on M06, M17 · Watrous §4.2.2 · [Mixed signals](../science/mixed.md)

### M21 · How do signal words enter the spectrum?

Use the ratio recursion to count distinct eigenvalues. A monotone map can reverse order without merging different inputs.

Builds on M16, M20 · Watrous §1.1 · [Mixed signals](../science/mixed.md)

### M22 · Why does a single branch need high rank?

Follow an extremal eigenvector through one Kraus matrix. Apply adjoint spectral idempotents and explain why commuting signals defeat this test.

Builds on M02, M20, M21 · Watrous §1.1, 4.2.2 · [Mixed signals](../science/mixed.md)

### M23 · How can a gap be uniform?

Maximize recovered fidelity over initial pairs and the compact set of bounded-rank Kraus decompositions. Use either rank obstruction to exclude one.

Builds on M09, M15, M19, M22 · Watrous §2.2.2, 3.2 · [Window lemma](../science/window.md)

### M24 · How do we recover more than the next carrier?

Construct dual matrices, isolate the two conditional errors and reattach their respective futures. No physical measurement of a dual is required.

Builds on M09, M17 · Watrous §3.2.3 · [Delay proof](../science/delay.md)

### M25 · Can successive errors be controlled?

Trace a backward reconstruction through the window, retaining the recovered suffix. Use contractivity before adding the next error.

Builds on M14, M24 · Watrous §3.1–3.2 · [Delay proof](../science/delay.md)

### M26 · Why does the classical alphabet disappear?

Apply continuity to the conditional entropy of the next qubit. Combine this dimension-independent control with the block gap.

Builds on M23, M25 · Watrous §5.2 · [Delay proof](../science/delay.md)

### M27 · How do the two optima separate?

Partition into disjoint windows, remove bounded endpoint terms, then take the supremum. The same constant applies to all smaller machines.

Builds on M10, M13, M26 · Watrous §5.2 · [Delay proof](../science/delay.md)

### M28 · How fast can a buffer approach the ceiling?

Split the transition into a permutation and a random reset. Bound residual predictive information and interpret the numerical buffer example.

Builds on M03, M08, M27 · Watrous §5.2.3 · [Ceiling and exceptions](../science/limits.md)

### M29 · When can a classical register suffice?

Compare common-basis readout, independent bits and a deterministic trajectory. Distinguish an approached supremum from an attained maximum.

Builds on M02, M03, M28 · Watrous §2.3, 5.2 · [Ceiling and exceptions](../science/limits.md)

### M30 · What makes a one-bit generator hard to exploit?

Combine physical access, strict optimized gains, the shrinking residual and the exceptions. State which optimal finite-memory values remain unknown.

Builds on M11, M27, M28, M29 · Watrous §2.2, 5.2 · [Work model](../science/model.md)

Now impose a [one-tick deadline](../science/tracking.md). Use the M07–M13 entropy account to recover both work coefficients and explain why the delay proof alone does not guarantee compatibility with the deadline.
