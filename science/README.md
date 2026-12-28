# How the proof fits together

[Home](../README.md) · [Learning map](../learning/MILESTONES.md) · [Sources](../references/README.md)

A short source description can conceal a long predictive history. The generator knows which bit it holds. An engine receives only the states that bit selects. For noncommuting signals, even the information relevant to the very next carrier can require a large coherent register.

1. **[Set the work convention](model.md).** Thermalize the discarded output and telescope the memory entropy. What remains to optimize is mutual information with the next arrival.
2. **[Focus on a block](window.md).** Suppose one could compress a whole block without sacrificing prediction. Recovery would have to preserve two conditional states simultaneously. For pure emissions it must carry every qubit through intact. Compactness upgrades impossibility to a positive gap independent of the number of classical labels.
3. **[Handle noise](mixed.md).** When the conditional supports cease to distinguish the signals, their matrix ratio still has nonorthogonal eigenvectors. They force a single Kraus matrix to have growing rank. This step is optional on a first reading of the pure case.
4. **[Convert the gap into work](delay.md).** If each update lost almost nothing, one could undo a window in reverse order while preserving its correlation with the future. This contradicts the block result. Parking one extra qubit converts the unavoidable loss into a gain.
5. **[Locate the ceiling](limits.md).** A rolling buffer approaches the entropy-rate value exponentially in the number of stored qubits for fixed mixing probability. A common measurement basis or a predictable hidden trajectory changes what classical records can do.

The [finite examples](../verification/README.md) measure gains of explicit machines. They illustrate the argument without assuming those machines are optimal.

## Add a reporting constraint

With [one-tick reports](tracking.md), predicting the next carrier and identifying the previous sign use the same memory. Work through the two small spectra to see why even unrestricted finite memory cannot keep the delayed test's work coefficient at the optimal tracking slope.
