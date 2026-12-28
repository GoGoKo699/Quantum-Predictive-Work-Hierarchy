# Predicting the next qubit while reporting the last sign

[Overview](../README.md) · [Work convention](model.md) · [Numerical checks](../verification/README.md)

A receiver has one persistent qubit and a sign bit. It can use them to predict the next input, and it must also announce the previous sign at every tick. How much prediction does the best possible tracking allow?

Use the [tracking source and deadline](https://github.com/GoGoKo699/Quantum-Tracking-Latency/blob/258b0f6460a5842eafd72ee40a16338e965ec725/science/model.md). In this section $`p`$ is the **flip** probability called $`q`$ in the [hierarchy](model.md). The fair hidden sign emits $`|0\rangle`$ or $`|+\rangle`$ with overlap $`c=1/\sqrt2`$. Set $`s=c`$. Score the arriving carrier against the entire memory just before it arrives. Process it and make an irrevocable classical report about the preceding sign, without feedback or a true label. Count every report after startup.

Write $`L`$ for mean error and $`W=\ln 2-\mathrm{mean}_i S(A_i\mid M_i)`$ in nats. The report carries no separate work credit or debit. Take the long-time means before sending $`p`$ to zero. Write

```math
 C_p=\frac{W-\ln 2+p\ln(1/p)+p}{p}.
```

| Receiver | Limit of $`L/p`$ | Limit of $`C_p`$ |
| --- | ---: | ---: |
| Sharp tracking, $`r=r_*`$ | 0.718437975 | 0.357438418 |
| Delayed test, $`r=0`$ | 1 | 0.553303300 |

**The largest possible upper limit of the work coefficient at the sharp error slope is the first row.** The second row is an achievable benchmark. Even allowing more finite memory cannot reconcile these two objectives at that endpoint.

## How the same qubit serves both tasks

Start with a fair independent sign guess and memory $`E=|0\rangle\langle0|`$. Relative to the stored sign, the matching signal is $`a`$ and the other is $`b=ca+sa_\perp`$. The [two-qubit update](https://github.com/GoGoKo699/Quantum-Tracking-Latency/blob/258b0f6460a5842eafd72ee40a16338e965ec725/science/receiver.md) has silent matrices $`B,A`$ respectively. For $`0\le r\lt1`$ let $`u=\sqrt{1-r^2}`$ and use

```math
 B=\begin{pmatrix}1&0\\0&-cr\end{pmatrix},
 \qquad A=\begin{pmatrix}c&0\\su&-r\end{pmatrix}.
```

Silence updates the memory with the corresponding matrix. A click toggles the stored sign and resets the qubit to $`E`$. Report the updated sign. These matrices describe the conditional evolution under the two possible emissions. The unitary is controlled by the stored guess alone. At zero, the first changed input cannot click from $`E`$. A nonzero $`r`$ lets part of the amplitude trigger an early report.

Let $`R,M`$ be post-update memory matrices for the guess matching and missing the current sign, with their probabilities included. Symmetry makes the two guess sectors equivalent. **Before** the next update the two weights are

```math
 F=(1-p)R+pM,\qquad H=pR+(1-p)M.
```

The joint density matrix in either guess sector is $`F\otimes aa^\dagger+H\otimes bb^\dagger`$. Its memory marginal is $`F+H`$. The classical guess entropy cancels, since it occurs in both entropies. Discarding the guess before forming the conditional states would give a different score.

## Where the linear terms come from

With $`A^j|0\rangle=(c^j,y_j)^{\mathsf T}`$, the tracking stationary recursion gives $`M=p\sum_{j\ge1} A^j E(A^\dagger)^j+O(p^2)`$ and $`R=(1-\mathrm{tr}\,M)E+O(p^2)`$. At $`p=0`$ the mismatch block contracts because $`c,r\lt1`$, and the other off-baseline factors are $`-cr,c^2r^2`$. Thus the normalized stationary pair is attracting and analytic near zero. Adding the current flip to form $`H`$ includes **age zero**, so

```math
\begin{aligned}
 H&=p\sum_{j\ge0} A^j E(A^\dagger)^j+O(p^2)
   =p\begin{pmatrix}2&V\\V&w\end{pmatrix}+O(p^2),\\
 V&=\frac{u}{1+cr},\qquad w=\frac{1-cr}{1+cr}.
\end{aligned}
```

To see the sums, use $`y_{j+1}=su c^j-r y_j`$ and $`y_0=0`$. Multiplying by $`c^{j+1}`$ and summing gives $`V=u-crV`$. Squaring instead gives $`w=u^2-2surV+r^2w`$.

The memory's small eigenvalue is $`pw+O(p^2)`$. For the joint state project off $`|0,a\rangle`$. The first-order perturbation lives on $`|0,a_\perp\rangle,|1,b\rangle`$ with matrix

```math
 D=\begin{pmatrix}1&sV\\sV&w\end{pmatrix},
 \qquad d_\pm=\frac{1+w\pm\sqrt{(1-w)^2+4s^2 V^2}}2 .
```

The two small eigenvalues are $`p d_\pm+O(p^2)`$ and the fourth eigenvalue is $`O(p^2)`$. A small eigenvalue $`px`$ and the corresponding reduction in the large eigenvalue contribute $`px[\ln(1/p)+1]-px\ln x`$ to entropy at this order. Because $`d_++d_--w=1`$, subtraction gives

```math
\begin{aligned}
 W&=\ln2-p\ln(1/p)-p+pC(r)+O(p^2\ln(1/p)),\\
 C(r)&=d_+\ln d_+ + d_-\ln d_- - w\ln w .
\end{aligned}
```

For $`r=0`$, $`d_\pm=1\pm 1/\sqrt2`$ and $`w=1`$. For the sharp receiver use the positive solution of $`r_*(1+cr_*)^2=c`$, about 0.420242764. The error coefficient is $`w+r^2`$. The expansion is for fixed $`r`$ and is not uniform up to one.

## Why keeping extra records cannot close the gap

The two rows alone would only compare two devices. The [all-instrument converse](https://github.com/GoGoKo699/Quantum-Tracking-Latency/blob/258b0f6460a5842eafd72ee40a16338e965ec725/science/prediction.md) supplies the extra step. On a block containing a single flip consider the arrival of the first report opposite the starting sign. At the sharp error slope, equality in the tracking bound uniquely fixes the limiting Gram matrix for this event. Summing the remaining first-report alternatives gives the overlaps of the prefixes still reporting the old sign. Even if the proof retains the entire environment of each silent update, these overlaps reduce in the limit to

```math
 G_{jk}=c^{j+k}+y_j y_k
```

at $`r_*`$. Removing the unchanged component leaves the rank-one matrix $`yy^\dagger`$ for memory. With the next carrier included, its overlap with the unchanged emission is only $`c`$, so one adds $`s^2(c^j c^k)_{jk}`$. The resulting two nonzero eigenvalues are exactly $`d_\pm`$. Discarding the extra proof registers cannot improve prediction. Growing blocks and eigenvalue interlacing control the entropy error even for instruments depending on $`p`$.

Thus $`\liminf_{p\downarrow0}(W_0-W)/p\ge0.195864881840\ldots`$ for sharp trackers, where $`W_0`$ here denotes the $`r=0`$ receiver. The [doubling theorem](delay.md) optimizes over machines without the report requirement at each fixed switching rate. Its delayed update can miss the deadline. The present bound concerns a constrained endpoint and leaves the rest of the tradeoff open.
