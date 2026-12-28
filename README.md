# Every extra qubit improves predictive work

A source needs one classical bit to generate a stream of qubits. How much memory does an engine need to use all of the stream's correlations?

**No finite number of qubits suffices when the two signals do not commute and the bit switches randomly with nonzero temporal correlation.** Even with arbitrarily many finite classical records, adding one qubit strictly raises the best long-run mean work value. The result covers pure and noisy qubits.

The bit starts fair, emits one of two known states, and flips with probability $`q`$ at each step. The engine sees the carriers, never the bit. Let $`W_D`$ be the supremum of the mean free-energy decrease per carrier in units of $`k_B T`$ for coherent memory dimension $`D`$. Let $`W_*`$ be the unrestricted supremum.

| Source | Best achievable mean values |
|---|---|
| Noncommuting states, $`0\lt q\lt 1`$, $`q\ne 1/2`$ | $`W_D\lt W_{2D}\lt W_*`$ for every finite $`D`$ |
| States diagonal in a common basis | Classical memory can approach $`W_*`$ |
| Independent bits or deterministic transitions | Classical memory can approach $`W_*`$ |

## What the extra qubit does

Keep one arriving qubit intact beside the old memory. When the next carrier arrives, apply the original update to the parked qubit and old memory, then park the fresh carrier. The output still leaves on every step. Delaying the update preserves information that the original machine would have discarded.

A single update can lose nothing. The key result is that **within every sufficiently long window, some loss is unavoidable**, uniformly over all machines of the smaller size. This is why the comparison survives optimization, even if no finite machine attains a supremum.

[Gerhold and Fiderer](https://arxiv.org/abs/2612.29371) established the work–prediction identity and a one-qubit advantage over all finite classical memories for the pure-state source. Here the improvement continues at every doubling of quantum dimension. Its exact size remains open. The work convention concerns a mean free-energy change with degenerate endpoint Hamiltonians. It does not guarantee that a single engine delivers that value at each tick.

## What if the engine must also report a sign?

[Quantum Tracking Latency](https://github.com/GoGoKo699/Quantum-Tracking-Latency) requires an answer about the preceding sign at every tick. For the pure signals below, the best tracking error forces a loss of at least $`0.19586488`$ nats per expected flip in the rare-switch limit compared with a delayed test. One qubit attains this bound. The [work calculation](science/tracking.md) explains why retaining more records cannot remove the loss.

## Read and reproduce

| Start with | Go to |
|---|---|
| Assumptions and precise theorem | [Source and work model](science/model.md) |
| Why the strict inequality holds | [Proof map](science/README.md) · [Window lemma](science/window.md) · [Delay](science/delay.md) |
| What changes under noise | [Mixed signals](science/mixed.md) · [Ceiling and exceptions](science/limits.md) |
| Worked learning route | [30 milestones](learning/MILESTONES.md) · [Watrous bridge](learning/WATROUS_BRIDGE.md) |
| Prior results and dependencies | [Related work](references/README.md) · [Bibliography](references/references.bib) |
| Examples and check boundaries | [Reproduction guide](verification/README.md) |

With Python 3 and NumPy installed, run

```sh
python3 verification/check.py
python3 verification/ratios.py
python3 verification/tracking.py
```

For a switch probability of one quarter and signals $`|0\rangle`$ and $`|+\rangle`$, a buffer storing the latest qubit gives about **0.32947** per carrier. Storing the last two gives **0.33280**. These are achievable buffer values. The proof compares the full classes of machines.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
