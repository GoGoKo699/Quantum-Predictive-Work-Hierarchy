# Prior work and proof dependencies

[Home](../README.md) · [Proof map](../science/README.md) · [BibTeX](references.bib)

## What is inherited

**Franz Gerhold and Lukas J. Fiderer, [The Thermodynamic Value of Prediction with Quantum Memory](https://arxiv.org/pdf/2612.29371), version 1.** Sections II–III and Theorem 1 give the free-energy convention, its decomposition into baseline and prediction, and convergence of recent-input memories to the entropy-rate ceiling. Section IV, Theorem 2 and Corollary 1 treat a pure-state perturbed coin. A one-bit classical strategy reaches the classical optimum. Deferring its measurement lets a one-qubit transducer beat every finite classical memory. Their Appendix F distinguishes operational settings for mean work value. In particular, our [model](../science/model.md) does not identify that value with work delivered by a single sequential engine at every step.

The new comparison is between two **optimized** classes that can both use coherent storage and arbitrary finite classical records. Deferring an update gives a nonnegative gain by data processing. The [uniform block gap](../science/window.md) and [backward reconstruction](../science/delay.md) make the gain strictly positive even after taking suprema. The [noisy-state proof](../science/mixed.md) identifies the role of noncommutation without assuming pure emissions.

[Ruo Cheng Huang and collaborators](https://arxiv.org/abs/2207.03480) study predictive extraction with information from observed work outcomes. Those observations influence subsequent decisions. Here the only route from one step to the next is the declared memory channel. [David Gier and James P. Crutchfield](https://arxiv.org/abs/2303.00162) distinguish the information in separable hidden-Markov streams from the information available after measurement. This distinction motivates keeping the quantum inputs in the comparison.

## Sufficiency and compression

- [Loomis and Crutchfield, Theorem 1](https://arxiv.org/pdf/2001.02258) analyze local operations preserving mutual information. [Kato](https://arxiv.org/abs/2309.07434) studies exact local compression, including [exact coarse graining of matrix product density operators](https://arxiv.org/abs/2410.22696). Exact sufficiency alone leaves open whether a sequence of smaller machines could approach the same mean value.
- [Wolff and collaborators](https://arxiv.org/html/2611.28361v1), especially Appendices F–I, establish incompressibility in quantum information problems, including a binary bottleneck with an information constraint. [Song and Zong](https://arxiv.org/abs/2612.03046) describe binary ensembles resisting dimension reduction. The present task fixes a single source across memory budgets, charges the dimension at successive times and compares long-run values.
- [Quantum Learning Dissipation](https://github.com/GoGoKo699/Quantum-Learning-Dissipation/blob/8fb43e5cd5a67c9987a40ecd373e771767dbec1c/science/coherent_memory.md) uses recovery and branchwise Kraus ranks to study the finite cost of processing identical copies of an unknown qubit. Its spin-sector argument uses permutation symmetry. Here the hidden bit changes, and the proof instead uses the recursion of the conditional states.

## Inequalities used in the proof

1. [Fawzi and Renner](https://arxiv.org/abs/1410.0664) relate conditional mutual information to recovery fidelity. The delay proof applies their result to an isometric extension, uses root fidelity, and converts the bound to natural logarithms.
2. [Winter, Lemma 2](https://arxiv.org/pdf/1507.07775) controls conditional entropy using the dimension of the unconditioned system. In the window comparison that system is the next qubit, regardless of the amount of memory.
3. [Watrous, 2018](https://cs.uwaterloo.ca/~watrous/TQI/) supplies the background on channels, entropy and fidelity. The [learning bridge](../learning/WATROUS_BRIDGE.md) specifies the sections and notation.

The comparison concerns these models and results. It does not claim an exhaustive priority search. The numerical examples test particular receivers and finite matrices.

## Prediction with a reporting deadline

[Quantum Tracking Latency](https://github.com/GoGoKo699/Quantum-Tracking-Latency/blob/258b0f6460a5842eafd72ee40a16338e965ec725/science/prediction.md) supplies the one-tick instrument, sharp error coefficient and proof that equality fixes the surviving overlaps. The [work calculation](../science/tracking.md) applies the conditional-entropy convention to this constrained problem. The delayed test at zero furnishes a comparison value. Its optimality for unrestricted prediction is unnecessary.
