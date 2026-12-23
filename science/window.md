# What an entire window must forget

[Proof map](README.md) · [Source](model.md) · [Mixed states](mixed.md) · [From a block to a rate](delay.md)

A tiny loss on a specific input would say little about the best machine. We need a positive minimum loss even after varying the incoming memory, its correlation with the source, and the number of classical outcomes. The fact that the next carrier is only a qubit makes this a surprisingly strong requirement.

Throughout this proof the transition probabilities are positive, $`p\ne q`$, and the two signals do not commute.

## The window lemma

Let $`B=M_t A_t\cdots A_{t+L-1}`$ be the incoming memory and a block of $`L`$ untouched carriers. Let $`Y=A_{t+L}`$. Compress $`B`$ by **any** channel into a classical label and a register of dimension at most $`D`$, together denoted by $`N`$. There is a number $`\delta_D>0`$, depending only on the source and dimension, such that

```math
I(B:Y)-I(N:Y)\ge\delta_D .
```

We take $`L=\lfloor\log_2 D\rfloor+1`$ for two pure states. If at least one state has full rank, $`L=D`$ suffices. The processor can act jointly on the block. The bound therefore applies to the composition of the actual causal updates as well.

## Remove the initial classical label

Write the initial memory as a label $`Z`$ and a quantum register of dimension $`D`$, padding smaller branches. A copy of $`Z`$ can be supplied to the final receiver. Since this can only increase its information, the loss is at least

```math
I(B:Y\mid Z)-I(N:Y\mid Z).
```

This is an average over starting labels. Fix any one with positive probability. Let $`B_0^i`$ be the unnormalized initial register state for previous hidden bit $`i`$, conditional on the label. Their traces sum to one. At the first tick one can extend the stationary chain back one tick and take the independent initial memory. The next emissions are conditionally independent of earlier operations given this previous bit.

Append carriers in time order. The two subnormalized states classified by the newest bit obey

```math
B_j^i=(pB_{j-1}^i+qB_{j-1}^{1-i})\otimes\sigma_i.
```

Define $`\omega_i=p\sigma_i+q\sigma_{1-i}`$. The joint state with the next carrier in this branch is

```math
\Omega=\sum_{i=0}^1 B_L^i\otimes\omega_i .
```

The two $`\omega_i`$ are distinct trace-one matrices, hence linearly independent. This is where the one-step prediction target sees both hidden alternatives.

## Why a small quantum register cannot be sufficient

If a channel on the block loses zero mutual information, a recovery on its output restores $`\Omega`$. The [recovery inequality](delay.md) below also gives this exact statement. Denote the composite channel by $`E`$. Independence of the two coefficients on the next carrier implies

```math
E(B_L^i)=B_L^i\qquad (i=0,1).
```

Every such compression followed by decoding has a Kraus representation in which **each matrix has rank at most** $`D`$. Resolve the classical outcome, then multiply one encoder Kraus matrix by one decoder Kraus matrix in the order decoder times encoder. Each product factors through a space of dimension at most $`D`$. The number of products is immaterial.

For pure signals we now show that some matrix must have rank at least $`2^L`$. For noisy signals the [ratio argument](mixed.md) forces at least $`L+1`$. Both contradict the chosen window length.

## Pure signals force every qubit through

Write $`\sigma_i=|\psi_i\rangle\langle\psi_i|`$. Let $`S`$ be the support of the sum of the initial two states. The sum at step $`j`$ has support $`S`$ tensored with all $`j`$ qubits. Indeed both coefficients of each mixture are positive and the two signal vectors span the qubit. In particular the two prefix mixtures at the last step have the same full prefix support.

If a positive matrix is fixed, each Kraus matrix sends its support into that support. To see this, test the output against an orthogonal vector. Each contribution is nonnegative and their sum vanishes. Thus on the prefix support every Kraus matrix $`K_a`$ satisfies

```math
K_a(v\otimes\psi_i)=T_{ai}v\otimes\psi_i .
```

Trace preservation evaluated on vectors carrying either equal or different signals gives

```math
\sum_a T_{ai}^\dagger T_{ai}=I,\qquad
\sum_a T_{a0}^\dagger T_{a1}=I .
```

The second identity divides by the nonzero overlap. Hence the sum of the positive matrices $`(T_{a0}-T_{a1})^\dagger(T_{a0}-T_{a1})`$ vanishes. Each pair coincides. Since the vectors span the qubit, $`K_a=T_a\otimes I_2`$ on the support.

The prefix channel now fixes both prefix mixtures. Inverting the two-by-two transition matrix, whose determinant is $`p-q`$, shows that it fixes the two preceding states individually. Iterate. Every restricted Kraus matrix has the form $`U_a\otimes I_{2^L}`$, and some $`U_a`$ is nonzero by trace preservation. This proves the rank claim. Equivalently a decoder would have to transmit arbitrary entanglement on all the block qubits, even though the source itself is separable.

## Turn impossibility into a uniform gap

The input space at a fixed label has dimension $`m=D\,2^L`$. Vary the two initial positive matrices over the compact set with total trace one. Also vary $`E`$ over channels on this space admitting Kraus matrices of rank at most $`D`$. This set is compact. Its normalized Choi matrices are the convex hull of projectors onto unit vectors obtained by vectorizing matrices of rank at most $`D`$, intersected with the trace-preserving marginal constraint. The rank condition is closed, and a convex hull of a compact set in finite dimension is compact. This argument places no bound on the original alphabet.

Let $`F`$ denote root fidelity. The maximum

```math
f_D=\max_{B_0^0,B_0^1,E}
 F\bigl(\Omega,(E\otimes\mathrm{id})(\Omega)\bigr)
```

is attained and strictly below one by the rank contradiction, including singular initial states. The maximum is positive, for instance by a full-rank replacement on the block. Recovery applied to the actual encoder gives loss at least $`\delta_D=-2\ln f_D>0`$. The constant works for each starting label. Averaging proves the lemma. This variational certificate need not be easy to evaluate.
