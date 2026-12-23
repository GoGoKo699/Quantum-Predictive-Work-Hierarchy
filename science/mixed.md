# Why noisy qubits still need growing memory

[Proof map](README.md) · [Window lemma](window.md) · [Rate proof](delay.md)

Pure signals leave distinct supports. Adding noise can make both supports identical. We recover the obstruction from eigenvectors of a ratio of the two conditional states. The crucial feature is their nonorthogonality.

Use the [window notation](window.md). Assume the two qubit states do not commute and at least one has full rank. Relabel to make $`\sigma_0`$ invertible. We prove that if a channel fixes both $`B_L^0,B_L^1`$, **every Kraus representation has a matrix of rank at least** $`L+1`$.

## Two fixed states constrain each Kraus matrix

Restrict to the initial sum support tensored with the block. The matrix $`A=B_L^0`$ is positive definite there. Indeed the first prefix mixture is faithful on the initial support, and at each step the sum contains the faithful zero branch. Put $`B=B_L^1`$ and $`R=BA^{-1}`$. Each Kraus matrix preserves the support because the channel fixes $`A`$. Thus the restriction remains trace preserving. Denote its Kraus matrices by $`K_a`$ and the channel by $`E`$.

We need commutation with **both** $`R`$ and its adjoint. First expand

```math
\sum_a (K_aR-RK_a)A(K_aR-RK_a)^\dagger
= E(RAR^\dagger)-RAR^\dagger .
```

This uses $`RA=AR^\dagger=B`$ and the two fixed states. The right side has trace zero. The left is positive, so every matrix commutes with $`R`$. Consequently $`E^\dagger(R)=R`$ by trace preservation. The adjoint fixes $`R^\dagger`$ as well. For $`X=R^\dagger`$ we have

```math
\sum_a (XK_a-K_aX)^\dagger(XK_a-K_aX)
=E^\dagger(X^\dagger X)-X^\dagger X.
```

Taking the trace against $`A`$ gives zero since $`E(A)=A`$. Faithfulness gives commutation with $`R^\dagger`$. This second step matters for a nonnormal ratio.

## A recursion for the spectrum

For $`j\ge 1`$ define $`R_j=B_j^1(B_j^0)^{-1}`$. Put

```math
V=\sigma_1\sigma_0^{-1},\qquad
f(x)=\frac{q+p x}{p+q x}.
```

Then $`R_1=H\otimes V`$, where

```math
H=(qB_0^0+pB_0^1)(pB_0^0+qB_0^1)^{-1}.
```

Right factoring the preceding zero branch in numerator and denominator yields

```math
R_j=f(R_{j-1})\otimes V\qquad (j\ge 2).
```

Each ratio is similar to a positive semidefinite matrix, by conjugating with the square root of the denominator. Hence it is diagonalizable. The eigenvalues of $`H`$ are positive. Those of $`V`$ are $`0\le a\lt b`$. Equality would make $`V`$ scalar. Its two unit right eigenvectors $`u_a,u_b`$ have nonzero inner product. Orthogonality would make $`V`$ Hermitian, forcing the signals to commute.

Starting with any eigenvalue $`r`$ of $`H`$, a word with letters $`s_j\in\{a,b\}`$ gives the eigenvalue sequence and right eigenvector

```math
x_1=s_1 r,\qquad x_j=s_j f(x_{j-1}),\qquad
v\otimes u_{s_1}\otimes\cdots\otimes u_{s_L},
```

where $`Hv=rv`$. These product vectors span. The function $`f`$ is positive and strictly monotone on the nonnegative axis, since $`p\ne q`$. For fixed $`r`$ the first two values are distinct. At every further step the branch $`b f`$ retains the number of distinct values, and the smallest value of the $`a f`$ branch is smaller than all of them. Thus at least $`L+1`$ values survive, even allowing collisions.

## One Kraus range must see all those values

First isolate an eigenspace belonging to a single word and initial eigenvalue, allowing multiplicity inside the initial eigenspace.

- If $`a>0`$, take the largest final value. Its last letter must be $`b`$, and the predecessor is the largest or smallest possible value according to the sign of monotonicity. The smallest positive extreme similarly forces the letter $`a`$. Repeat to reach a unique word and initial eigenvalue. This works for either bias toward staying or toward switching.
- If $`a=0`$, take the all-$`b`$ word for any fixed $`r`$. The positive final value forces the last letter. Injectivity gives the previous value, also positive along this word. Repeating excludes every word that ever reached zero and fixes $`r`$.

Write this eigenspace as $`E_r\otimes u_w`$, using $`u_w`$ for the tensor product. Trace preservation gives a Kraus matrix $`K`$ nonzero on some vector there. By commutation with $`R_L`$, its image is $`y=v'\otimes u_w`$ for some nonzero $`v'\in E_r`$.

For each distinct final eigenvalue $`x`$ from this same $`r`$, choose a word $`z`$ attaining it. Its spectral idempotent $`P_x`$ is a polynomial in $`R_L`$ by interpolation. It need not be an orthogonal projection. We have

```math
\langle v'\otimes u_z,P_x^\dagger y\rangle
=\|v'\|^2\langle u_z,u_w\rangle\ne 0 .
```

Since $`K`$ commutes with $`P_x^\dagger`$, all these nonzero vectors $`P_x^\dagger y`$ lie in its range. They have distinct eigenvalues for $`R_L^\dagger`$, so they are independent. This proves the rank bound and completes the [window argument](window.md).

## A stronger bound with two full-rank signals

When $`a>0`$, the number of required dimensions in this exact block problem grows at least exponentially with length. After the first step all log values lie in a fixed compact interval, since the spectrum of $`H`$ lies between $`q/p`$ and $`p/q`$ by positive-matrix comparison. Take the interval spanning the logs of the smaller ratio times $`a`$ and the larger times $`b`$.

Each map $`y\mapsto\ln s+\ln f(e^y)`$ preserves this interval. Its absolute derivative is at most $`|p-q|`$, since

```math
(p+qx)(q+px)-x=pq(x-1)^2\ge 0.
```

The two contractions have different fixed points because their difference is the nonzero constant $`\ln(b/a)`$. Choose a fixed integer $`m`$ large enough that their separate $`m`$-fold images of the interval are disjoint. Starting from one first letter, each run of $`m`$ equal letters now doubles the number of distinct values, by injectivity within each image and disjointness across images. Append any remaining letters using one fixed injective branch. The rank is at least $`2^{\lfloor(L-1)/m\rfloor}`$. This sharper statement concerns exact preservation. It gives no matching law for the size of the mean work increment.
