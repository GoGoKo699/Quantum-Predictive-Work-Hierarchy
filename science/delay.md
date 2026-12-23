# From a missed prediction to more work

[Proof map](README.md) · [Window lemma](window.md) · [Ceiling and exceptions](limits.md)

**Delay the update, not the output.** Take any admissible receiver. Store the first arrival untouched beside its original initial memory. On each subsequent arrival apply the original update to the old memory and the parked qubit. Park the fresh arrival in the freed slot. Emit an independent thermal qubit every time. A classical flag handles startup, so this is one fixed channel with coherent dimension $`2D`$.

## The gain

Write $`C_i`$ for the original update after tracing out its outgoing carrier. At the boundary before $`A_{i+1}`$, the new machine holds the original $`M_i A_i`$ instead of $`M_{i+1}=C_i(M_i A_i)`$, with the correct joint state with future inputs. This follows by induction because the source receives no feedback. The gain in predictive information is

```math
g_i=I(M_i A_i:A_{i+1})-I(M_{i+1}:A_{i+1})\ge 0.
```

Data processing gives the sign. Equality is possible for individual steps, for example when an empty register stores the entire first qubit. Strictness of the **supremum** requires a uniform positive lower bound on sums over windows. In particular, a strict gain shown for each individual machine with no uniform bound would leave the question unanswered.

## Recover one step, then the future

Use the [Fawzi–Renner recovery inequality](../references/README.md) in nats. If a channel applied to $`U`$ loses $`g`$ of its mutual information with $`V`$, there is a channel on its output that recovers the joint state with root fidelity at least $`e^{-g/2}`$. Indeed dilate the channel to an isometry with output and environment. The loss is the conditional mutual information between environment and reference given the output. Recover the environment and apply a left inverse of the isometry, extended by a fixed state off its image. Fidelity cannot decrease in this last operation.

With $`d(\rho,\tau)=\|\rho-\tau\|_1/2`$, the fidelity bound gives $`d\le\sqrt{1-e^{-g}}\le\sqrt g`$. Let $`R_i`$ be this recovery for $`C_i`$ with reference $`A_{i+1}`$. We must still explain why it works with *more* than this single reference.

Write $`U=M_i A_i`$, and let $`T_x`$ be its subnormalized state on the event $`X_i=x`$. Set $`E_i=R_i C_i`$. The error with the next input is

```math
\Delta=\sum_x (E_i(T_x)-T_x)\otimes\omega_x,
\qquad \|\Delta\|_1\le 2\sqrt{g_i},
```

where $`\omega_x=p\sigma_x+q\sigma_{1-x}`$. Define the two dual matrices, using the inverse of the two-by-two Gram matrix,

```math
G_{xy}=\mathrm{Tr}(\omega_x\omega_y),\qquad
F_x=\sum_y (G^{-1})_{xy}\omega_y.
```

Then $`\mathrm{Tr}(F_x\omega_y)=\delta_{xy}`$. These are linear probes in a proof. A receiver need not measure them. Testing against an arbitrary norm-one observable tensored with $`F_x`$ gives

```math
\|E_i(T_x)-T_x\|_1\le\|F_x\|_\infty\|\Delta\|_1.
```

Conditionally on $`X_i`$, the whole subsequent stream is independent of $`U`$. Replace the next-carrier state in each summand by the normalized conditional state of any future block. The triangle inequality bounds the resulting half trace distance by $`K\sqrt{g_i}`$ with $`K=\sum_x\|F_x\|_\infty`$. This finite number depends only on the source.

For pure signals of overlap $`c`$, a convenient alternative dual pair is

```math
F_x=\frac12\left(I+
\frac{(-1)^x(\sigma_0-\sigma_1)}
{(1-2q)(1-c^2)}\right).
```

It gives $`K=1+1/(|1-2q|\sqrt{1-c^2})`$. At independence or identical signals the missing inverse has physical meaning. The next carrier ceases to distinguish hidden alternatives.

## Undo a window in reverse order

Take $`B,N,Y`$ from the [window lemma](window.md), with $`N=M_{t+L}`$. Apply recoveries in reverse time order, keeping later recovered carriers untouched. At each comparison the ideal intermediate state consists of the actual memory at that cut and the untouched remaining carriers, including $`Y`$. The next recovery contracts the accumulated trace distance and introduces at most its one-step error on the ideal state. Induction gives a recovered block $`\widehat B`$ with

```math
\epsilon=d(\rho_{BY},\rho_{\widehat B Y})
\le K\sqrt{L\sum_{i=t}^{t+L-1}g_i}.
```

No conditioning on a recovered classical label is used. This matters because that label could have been discarded.

By data processing $`I(\widehat B:Y)\le I(N:Y)`$. The marginal of $`Y`$ is unchanged. [Winter's conditional entropy bound](../references/README.md), with the dimension of **one qubit**, therefore gives

```math
\delta_D\le I(B:Y)-I(N:Y)
\le S(Y\mid\widehat B)-S(Y\mid B)\le h(\epsilon),
```

```math
h(u)=2u\ln 2+(1+u)h_2\!\left(\frac{u}{1+u}\right).
```

Here $`h_2`$ is binary entropy in nats. The function is continuous, strictly increasing on the unit interval and zero at zero. The common block loss thus forces a uniform average gain

```math
\frac1L\sum_{i=t}^{t+L-1}g_i
\ge \eta_D=\frac{[h^{-1}(\delta_D)]^2}{K^2 L^2}>0.
```

Partition a long run into disjoint windows. The startup flag, final incomplete window and telescoping memory entropy have zero effect on the limiting mean. The delayed machine beats its parent by at least $`\eta_D`$. Since this bound is independent of the parent and its finite classical alphabet, taking suprema gives $`W_{2D}\ge W_D+\eta_D`$. No maximizing machine was assumed to exist.
