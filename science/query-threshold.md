# Exact query threshold

An ordinary channel call to an unknown unitary preserves no global phase. The resulting phase constraint determines the first query count at which the forward and inverse spectral orbits can be told apart. In the [model](model.md), the eigenbasis is hidden and fixed across calls. The two hypotheses have equal prior probability and every trial receives a binary decision.

## The threshold for a given spectrum

Choose a determinant-one representative $`U`$ and write $`e_j=e_j(U)`$ for the elementary symmetric functions of its eigenvalues, with $`e_0=1`$. A vector $`z\in\mathbb Z^d`$ is balanced if $`\sum_j jz_j=0`$. Define its query degree and monomial by

```math
r(z)=\sum_{z_j>0}jz_j=\sum_{z_j<0}j(-z_j),\qquad
M_z(U)=\prod_{z_j>0}e_j^{z_j}\prod_{z_j<0}\overline{e_j}^{-z_j}.
```

The first query count with success probability strictly above $`1/2`$ uniformly in the basis is

```math
k_*(U)=\min\{r(z):\ \sum_j jz_j=0,\ \mathrm{Im}\,M_z(U)\ne 0\}.
```

The minimum is infinite exactly when the spectrum of $`U^\dagger`$ is a common phase times that of $`U`$, as an unordered multiset. A parallel test attains the threshold. Adaptive queries can improve the success probability at the same count, as the [qutrit calculation](qutrit-optimum.md) shows.

One can equivalently use two products with the same weighted degree and permit factors of the same index on both sides. Common factors contribute a nonnegative real multiplier. If the resulting imaginary part is nonzero, cancelling them gives the signed vector above, with degree no larger than before. Balance also makes the monomial insensitive to the choice of determinant-one representative.

### Converse for arbitrary adaptive testers

The acceptance probability of a strategy with $`k`$ ordinary uses is a polynomial of bidegree $`(k,k)`$ in the entries of the queried unitary and their conjugates. Each call contributes one entry of each type through the channel matrix. Known operations, intermediate classical branches and a final measurement form linear contractions of those channel matrices. A strategy that stops early can fill its unused calls with a fresh dummy input and discard its output.

Average this polynomial over unitary conjugation to remove the unknown basis. For a proof of its allowed dependence on the spectrum, view the factors as $`k`$ copies of $`U`$ and $`k`$ copies of $`U^\dagger`$, with the adjoint factors written with their matrix indices transposed relative to the conjugate factors. The coefficient tensor of the average commutes with $`V^{\otimes 2k}`$ for all unitaries $`V`$. Schur–Weyl duality identifies that commutant with the span of permutations of the $`2k`$ factors. The permutations need only span the commutant, so this also applies when $`2k>d`$.

Contracting with a permutation gives one trace for each cycle, of the form $`\mathrm{tr}(U^a(U^\dagger)^b)=\mathrm{tr}(U^{a-b})`$, where $`a`$ and $`b`$ count the two types in that cycle. The total available counts are $`\sum a=\sum b=k`$. Hence the average is a linear combination of balanced products of power sums $`p_j=\mathrm{tr}(U^j)`$ and their conjugates, with weighted degree at most $`k`$ on each side. Cycles with $`a=b`$ contribute only the dimension.

Newton's identities express $`p_j`$ as a polynomial in the elementary coefficients that is homogeneous of weight $`j`$ when $`e_i`$ has weight $`i`$. The reverse conversion has the same weight property. Inversion conjugates every balanced monomial. If all those of degree at most $`k`$ are real, the two Haar-averaged oracle acceptance probabilities agree. The fair-prior average success is then $`1/2`$, which upper bounds the worst-basis success. A fair guess attains it. This averaging method is related to the unitary-testing invariant polynomial approach of [She and Yuen, Proposition 1.10](https://doi.org/10.4230/LIPIcs.ITCS.2023.96). The bidegree constraint here uses ordinary channel access.

### A parallel test using exterior powers

Given a nonreal balanced monomial of degree $`r`$, make two partitions of the $`r`$ signal registers. The positive side has one block of size $`j`$ for each factor $`e_j`$. The negative side has one block of size $`j`$ for each factor $`\overline{e_j}`$. For each side, let $`P_+`$ or $`P_-`$ be the product of the antisymmetric projectors on its blocks, and let $`D_+`$ and $`D_-`$ be their ranks. Write $`|C_\pm\rangle=\mathrm{vec}(P_\pm)/\sqrt{D_\pm}`$, with the second half held as a reference.

Prepare the two flagged branches with equal amplitudes and apply the same $`r`$ ordinary queries to the signal registers. The overlap with the prepared vector in each branch, ignoring the flag amplitude $`1/\sqrt 2`$, is

```math
A_+=\frac{\mathrm{tr}(P_+U^{\otimes r})}{D_+}
=\frac{\prod_{z_j>0}e_j^{z_j}}{D_+},\qquad
A_-=\frac{\mathrm{tr}(P_-U^{\otimes r})}{D_-}
=\frac{\prod_{z_j<0}e_j^{-z_j}}{D_-}.
```

The trace on a $`j`$-register antisymmetric block is the character of the $`j`$-th exterior power, namely $`e_j`$. This makes the two overlaps independent of the hidden basis. In the span of $`|0\rangle|C_+\rangle`$ and $`|1\rangle|C_-\rangle`$, measure in the imaginary superposition basis. Give the two outcomes opposite signs and assign a fair guess to the orthogonal complement. The signed expectation is $`\mathrm{Im}(A_+\overline{A_-})`$, up to the chosen sign convention, and reverses under inversion. With the assignment chosen for the known spectrum, success is

```math
P_{\mathrm{test}}=\frac12+\frac{|\mathrm{Im}\,M_z(U)|}{2D_+D_-}.
```

This circuit uses $`r`$ signal systems, $`r`$ reference systems and a flag qubit. Known preparation and readout operations act on the flagged subspaces. All oracle calls occur unconditionally in both branches. The threshold concerns strictly positive bias. The displayed guarantee can be small because of the character values and the subspace ranks.

### A parallel test using Bell pairs and permutations

The same query threshold also has an implementation using only maximally entangled pairs, permutation gates and a flag readout. Expanding a nonreal $`M_z`$ by Newton's identities gives a nonreal balanced power-sum term. Let its partitions of $`r`$ define cycles of permutations $`S_+`$ and $`S_-`$ on the signals. Prepare $`r`$ maximally entangled signal–reference pairs and a balanced flag. Apply all $`r`$ ordinary queries, then the two known permutations controlled by the flag. Project the pairs onto their joint preparation and use the flag's Pauli $`Y`$ outcome there. On the complementary outcome, assign a fair guess. A permutation with cycle lengths $`a_1,\ldots,a_m`$ contributes overlap $`d^{-r}\prod_{j=1}^m p_{a_j}`$, since the contraction traces the unitary factors around each cycle. The signed mean is the imaginary part of the product of the two normalized overlaps, up to a known sign.

Once the partitions are known, this version uses at most $`2(r-1)`$ flag-controlled swaps of two $`d`$-level registers, $`r`$ Bell-pair preparations, and $`r`$ Bell-pair projections implemented by reversing those preparations. The bound counts oracle invocations and known register operations separately. Finding the partitions from a supplied exact spectrum and achieving a specified confidence can incur additional costs.

## Worst case over spectra

The largest finite threshold in dimension $`d\ge 3`$ is

```math
K_d=\max_{U:\,k_*(U)<\infty}k_*(U)
=\begin{cases}
(d^2-1)/4,& d\ \text{odd},\\
d^2/4-1,& d\equiv 0\pmod 4,\\
d^2/4-4,& d\equiv 2\pmod 4.
\end{cases}
```

For $`d=1,2`$, every determinant-one spectrum and its inverse are projectively the same. Indeed, in dimension two the eigenvalues form a reciprocal pair.

### A finite family of separating monomials

For any set of positive integer weights $`S`$, the kernel of $`z\mapsto\sum_{i\in S}iz_i`$ over the integers is generated by the primitive pair relations

```math
z_i=j/\gcd(i,j),\qquad z_j=-i/\gcd(i,j)\qquad(i\ne j).
```

To see this, divide the weights by their common gcd. For each prime $`p`$, pick a weight $`i`$ not divisible by $`p`$. Over the rationals whose denominators are coprime to $`p`$, the noncentral coordinates freely parameterize the kernel, since $`i`$ is invertible there. The pair relations centered at $`i`$ give a basis in these coordinates, each with a unit on its own coordinate and zeros on the others. The pair-generated subgroup therefore has finite index coprime to every prime in the integer kernel, so its index is one.

For a determinant-one unitary, the coefficients obey

```math
e_d=1,\qquad e_{d-i}=\overline{e_i}.
```

These identities follow by replacing each set of $`i`$ chosen eigenvalues by its complement and using that all eigenvalues have modulus one. Let $`q=\lfloor d/2\rfloor`$. It suffices to test pair relations among the nonzero coefficients with weights $`i\le q`$ and between each of them and weight $`d`$. To prove sufficiency, set $`y_i=\overline{e_i}/e_i`$ on that reduced support. If the pair monomials are real then $`\prod_i y_i^{z_i}=1`$ for all relations on the support. The character $`z\mapsto\prod_i y_i^{z_i}`$ therefore factors through the subgroup of integers generated by the weights. There is a phase $`\lambda`$ with $`y_i=\lambda^i`$ for all retained weights, since any character of a subgroup of the integers extends to the integers by taking a root. As $`y_d=1`$, we have $`\lambda^d=1`$. For any nonzero omitted coefficient, $`y_{d-i}=1/y_i=\lambda^{d-i}`$. Hence $`e_j(U^\dagger)=\lambda^j e_j(U)`$ for all $`j`$, including the zero coefficients. Equality of the corresponding characteristic polynomials gives the common-phase relation between the spectra. Conversely, the common-phase relation makes every balanced monomial real and the two oracle orbits coincide.

A pair among distinct weights $`i,j\le q`$ has degree $`\mathrm{lcm}(i,j)\le q(q-1)`$. For $`i\lt d/2`$, the pair condition for weights $`i,d`$ is that $`(d/\gcd(i,d))\arg e_i`$ be an integer multiple of $`\pi`$. The pair between $`i`$ and $`d-i`$ gives the same condition with degree only $`i(d-i)/\gcd(i,d)`$. The middle coefficient of an even-dimensional spectrum is already real and satisfies the condition with $`d`$.

- For odd $`d=2q+1`$, $`i(d-i)\le q(q+1)`$, so the stated bound follows.
- For $`d=2q`$ with $`q`$ even, $`i(d-i)\le q^2-1`$ when $`i\lt q`$.
- For $`d=2q`$ with $`q`$ odd and $`q\ge 5`$, $`i=q-1`$ has gcd at least two with $`d`$, giving degree at most $`(q^2-1)/2`$. For $`i\le q-2`$ the product is at most $`q^2-4`$, and $`q(q-1)\le q^2-4`$.
- For $`d=6`$, the only low pair whose nominal degree exceeds five is $`(2,3)`$. If the $`(2,4)`$ test is real and $`e_2\ne 0`$, then $`e_2^3`$ is real. The $`(2,3)`$ monomial is consequently real because $`e_3`$ is real. The pairs involving weight one and the complement tests are all of degree at most five.

### Spectra reaching the bounds

Choose positive coprime weights $`j<\ell`$ summing to $`d`$, and set all intermediate coefficients to zero except $`e_j=a`$ and $`e_\ell=\overline a`$. Retain $`e_0=e_d=1`$. Choose $`a`$ sufficiently small with $`\mathrm{Im}(a^d)\ne 0`$.

These coefficients describe a unitary spectrum. The monic characteristic polynomial obeys the reciprocal-conjugate symmetry

```math
z^d\overline{f(1/\bar z)}=(-1)^d f(z).
```

At $`a=0`$ the polynomial is $`z^d+(-1)^d`$, with simple roots on the unit circle. Each root continues uniquely in a small neighborhood as $`a`$ is introduced. The reciprocal conjugate of such a root remains in the same neighborhood for sufficiently small $`a`$ and is also a root. Uniqueness forces equality, placing every continued root on the unit circle. The product of the roots is one by the constant term.

For signed exponents $`x,y,z`$ on the three nonzero weights $`j,\ell,d`$, balance implies $`x+z=\ell t`$ and $`y+z=-jt`$ for some integer $`t`$. The phase of the monomial is $`(x-y)\arg a=dt\arg a`$. Thus a nonreal monomial requires $`t\ne 0`$, and its degree is bounded by

```math
\frac{j|\ell t-z|+\ell|-jt-z|+d|z|}{2}\ge j\ell |t|.
```

The triangle inequality gives this bound, since $`d=j+\ell`$. The choice $`z=0,t=1`$ has degree exactly $`j\ell`$ and monomial $`a^d`$. For odd $`d=2q+1`$, take $`j=q,\ell=q+1`$. For $`d=2q`$ with $`q`$ even, take $`j=q-1,\ell=q+1`$. When $`q`$ is odd with $`q\ge 3`$, take $`j=q-2,\ell=q+2`$. The latter two pairs are coprime because they are odd and have difference two or four, respectively. These choices attain all three upper bounds.

The [threshold verifier](../verification/check_threshold.py) enumerates small-dimensional relations independently of this lower-bound derivation and checks the characteristic roots numerically. It also tests the pair criterion against brute-force phase and degree checks on small coefficient supports.
