# Exact qutrit discrimination

Two ordinary calls to an unknown qutrit gate suffice to determine its direction with a positive bias whenever the spectrum permits it. Coherently routing the calls achieves a strictly larger bias than any parallel protocol.

Use the [query model](model.md) with equally likely hypotheses $`\mathcal U_W`$ and $`\mathcal U_{W^{\dagger}}`$, where $`W=VUV^{\dagger}`$ has an unknown, fixed eigenbasis. Choose a determinant-one lift $`U\in\mathrm{SU}(3)`$ and write $`t=\mathrm{Tr}(U)`$ and $`m=\mathrm{Im}(t^3)`$. Every determinant-one lift gives the same $`m`$. The optimal probabilities for one call, two parallel calls, and two calls in a fixed time order with arbitrary intermediate processing are

```math
P_1=\frac12,\qquad
P_{2,\mathrm{par}}=\frac12+|m|\left(\frac1{36}+\frac{2}{9\sqrt{10}}\right),
\qquad
P_{2,\mathrm{seq}}=\frac12+\frac{|m|}{6}.
```

These are worst-case success probabilities over the unknown eigenbasis. The two-call difference is positive for every $`m\ne 0`$.

## What one call can reveal

Use the unnormalized vectorization $`|A\rangle\!\rangle=\sum_{o,i}A_{o i}|o\rangle|i\rangle`$. A use of a unitary channel has Choi operator $`|W\rangle\!\rangle\langle\!\langle W|`$. Averaging over $`V`$ with Haar measure reduces this operator to scalar blocks on the identity and traceless subspaces. These are the two irreducible subspaces of qutrit operators under conjugation. Their weights are $`|t|^2/3`$ and $`3-|t|^2/3`$, respectively. Both weights are equal for $`W`$ and $`W^{\dagger}`$, so the averaged hypotheses are identical for every one-call tester.

The same symmetry converts the later two-call optimizations into worst-case results. The Haar-averaged success of any tester bounds its worst-case success from above. A tester can attain its Haar-averaged success for every $`V`$ by conjugating both queries by a shared Haar-random basis change. In particular, the optimum can be computed using invariant testers, with the same random basis change across the two calls.

The spectral criterion follows from the characteristic polynomial $`z^3-tz^2+\overline t z-1`$. When $`m=0`$, either $`t=0`$ or $`\overline t=\omega t`$ for a cube root of unity $`\omega`$. The polynomial then shows that $`U^{\dagger}`$ has the same spectrum as a central multiple of $`U`$. Their two channel orbits coincide, giving worst-case probability $`1/2`$ at every query count. When $`m\ne 0`$, the two-call construction below gives positive bias.

## The two-call circuit

Prepare a control qubit in $`|+\rangle`$, two data qutrits $`A,B`$, and a reference qutrit $`R`$. Initially $`A,R`$ share $`|I_3\rangle\!\rangle/\sqrt 3`$ and $`B`$ is in $`|0\rangle`$. Use the known isometry $`\mathcal E:\mathbb C^3\to\Lambda^2(\mathbb C^3)`$ given by $`\mathcal E|k\rangle=\sum_{i,j}\varepsilon_{k i j}|i,j\rangle/\sqrt2`$.

1. On control $`1`$, encode $`A`$ into the antisymmetric subspace of $`A,B`$ using $`\mathcal E`$.
2. Apply the first oracle call to $`A`$. Swap $`A,B`$ on control $`1`$, and apply the second oracle call to $`A`$.
3. On control $`1`$, undo the swap, decode $`A,B`$, and swap the decoded qutrit $`A`$ with $`R`$.
4. Measure Pauli $`Y`$ on the control.

Decoding is well defined because the antisymmetric subspace is invariant under $`W\otimes W`$. The exterior-power identity is $`\mathcal E^{\dagger}(W\otimes W)\mathcal E=\det(W)\overline W`$. The final swap transposes the matrix in its Choi ket. For a general lift $`W\in\mathrm U(3)`$, the resulting two branches, with the reset $`B`$ omitted, are

```math
\frac{1}{\sqrt 6}
\left(|0\rangle\,|W^2\rangle\!\rangle+
|1\rangle\,\det(W)|W^{\dagger}\rangle\!\rangle\right).
```

Both branches acquire the same phase under $`W\mapsto e^{i\phi}W`$. Every oracle call acts on the same physical wire regardless of the control. The known gates control the routing and encoding. The construction uses the antisymmetric implementation of complex conjugation from [Miyazaki, Soeda and Murao](https://doi.org/10.1103/PhysRevResearch.1.013007) and interferes its transposed Choi ket with the serial branch.

With the usual Pauli $`Y`$ convention, the mean outcome for the first hypothesis is $`-\mathrm{Im}[\mathrm{Tr}(W^3)/\det(W)]/3`$. For the inverse hypothesis it is the opposite. Newton's identity $`\mathrm{Tr}(U^3)=t^3-3|t|^2+3`$ makes these means $`-m/3`$ and $`m/3`$. Assign the outcome with the corresponding sign to each hypothesis. The resulting success probability is $`1/2+|m|/6`$ for every eigenbasis, including the case $`m=0`$ with a fair tie.

## The averaged two-call process

The spectral information available to either tester is contained in the difference

```math
\Delta=\int
  \left(|W\otimes W\rangle\!\rangle\langle\!\langle W\otimes W|
    -|W^{\dagger}\otimes W^{\dagger}\rangle\!\rangle
          \langle\!\langle W^{\dagger}\otimes W^{\dagger}|\right)\,dV.
```

Regroup outputs and inputs, and write $`W\otimes W=W_+\oplus W_-`$ on the symmetric and antisymmetric sectors of dimensions $`6`$ and $`3`$. Under conjugation the operator spaces on these sectors decompose into irreducible representations as

```math
\mathrm{End}(\mathbf 6)=\mathbf 1\oplus\mathbf 8\oplus\mathbf{27},
\qquad
\mathrm{End}(\overline{\mathbf 3})=\mathbf 1\oplus\mathbf 8 .
```

The identity gives the singlet and the induced traceless generators give the adjoint. In the symmetric sector the highest weight $`(2,2)`$ provides the remaining $`27`$ dimensions. Each sector has a Hermitian operator basis respecting these subspaces, so inversion complex conjugates its coordinates and preserves their squared norms. Twirling makes the diagonal blocks equal for the two hypotheses. The only surviving differences lie in the off-diagonal sector coherences for the shared singlet and adjoint.

Write each of these two multiplicity blocks of $`\Delta`$ as a matrix with diagonal zero and entries $`i\kappa_j,-i\kappa_j`$, tensored with the identity on the corresponding irrep. With the positive sector first, the coefficients are

```math
\kappa_1=\frac{2m}{\sqrt{18}},\qquad
\kappa_8=-\frac{m}{3\sqrt5}.
```

For the singlet, the sector characters are $`t^2-\bar t`$ and $`\bar t`$ by the symmetric and antisymmetric trace formulas and $`\mathrm{Tr}(U^2)=t^2-2\bar t`$. The imaginary part of their cross product, using normalized identities, is $`m/\sqrt{18}`$.

For the adjoint, take a traceless Hermitian basis $`T_a`$ with $`\mathrm{Tr}(T_a T_b)=\delta_{ab}`$. Put $`A_a=\mathrm{Tr}(T_a U)`$ and $`B_a=\mathrm{Tr}(T_a U^2)`$. The induced generators $`T_a\otimes I+I\otimes T_a`$ restricted to the two sectors have squared norms $`5`$ and $`1`$. This follows by expanding the square against the sector projectors $`(I\pm\mathrm{SWAP})/2`$. Their normalized coordinates in $`U_+`$ and $`U_-`$ are $`(tA_a+B_a)/\sqrt5`$ and $`tA_a-B_a`$. The traceless-basis completeness relation gives

```math
\sum_a A_a\overline{B_a}=\overline t-\frac{t\,\overline{\mathrm{Tr}(U^2)}}{3},
\qquad
\mathrm{Im}\sum_a(tA_a+B_a)\overline{(tA_a-B_a)}
   =-\frac43m.
```

Division by $`\sqrt5`$ normalizes the symmetric generators, division by $`8`$ is the Schur average, and subtracting the conjugate doubles the imaginary part. This gives $`\kappa_8`$.

## Parallel optimum

A parallel tester has positive outcome operators that sum to $`\Theta= I_{O_2O_1}\otimes \sigma_{I_2I_1}`$, with $`\sigma`$ an input density operator in the Choi convention. For a fixed deterministic sum $`\Theta`$, optimizing its two outcomes gives bias $`\|\sqrt\Theta\,\Delta\sqrt\Theta\|_1/4`$ by Helstrom's formula. This follows by expressing the two positive operators as $`\sqrt\Theta M\sqrt\Theta`$ and $`\sqrt\Theta(I-M)\sqrt\Theta`$ on the support of $`\Theta`$.

An invariant tester has $`\sigma=\lambda_+ \Pi_+ +\lambda_-\Pi_-`$, with $`6\lambda_++3\lambda_-=1`$ and both coefficients nonnegative. Sandwiching $`\Delta`$ by $`\sqrt\Theta`$ multiplies each of its two nonzero sector coherences by $`\sqrt{\lambda_+\lambda_-}`$. The maximum multiplier is $`1/(2\sqrt{18})`$, attained by giving each sector probability $`1/2`$. The trace norm of the difference before normalizing is $`2(|\kappa_1|+8|\kappa_8|)`$. These quantities give $`P_{2,\mathrm{par}}`$ above. A purification of the optimizing $`\sigma`$ followed by the Helstrom measurement realizes the bound without basis calibration.

## A bound for every two-call fixed-order tester

Order the wires as $`O_2,I_2,O_1,I_1`$. The normalization of a deterministic two-round tester has the form

```math
\Theta=I_{O_2}\otimes \Xi,\qquad
\Xi\succeq0,\qquad
\mathrm{Tr}_{I_2}\Xi=I_{O_1}\otimes I_{I_1}/3 .
```

The tester can use arbitrary retained quantum memory and intermediate instruments. Covariance lets us set the first input marginal to $`I/3`$ and take $`\Xi`$ in the commutant on $`I_2,O_1,I_1`$. Let $`S`$ swap the two input factors and let $`E,F`$ be unnormalized Bell projectors on the first two and last two factors, extended by the identity on the unused factor. The commutant has Hermitian basis $`I,S,E,F,SE+ES,i(SE-ES)`$. These six invariant operators are independent, and the representation $`\overline{\mathbf3}\otimes\mathbf3\otimes\overline{\mathbf3}`$ decomposes as $`2\overline{\mathbf3}\oplus\mathbf6\oplus\overline{\mathbf{15}}`$, giving dimension six for its commutant.

For real coefficients write $`\Xi=aI+bS+cE+dF+e(SE+ES)`$. The causal trace conditions become

```math
3a+b+c=1/3,\qquad 3d+2e=0 .
```

Compress $`\Theta`$ to the two sector paths in each shared irrep of $`\Delta`$. The singlet paths are the normalized identities on the two sectors. For the adjoint one can use the normalized induced generators for $`T=\mathrm{diag}(1,-1,0)/\sqrt2`$, since covariance makes the compression identical on each irrep coordinate. In that basis the compressed matrices are

```math
H_1=\begin{pmatrix}
a+b+2c+2d+4e & \sqrt2(d-c)\\
\sqrt2(d-c) & a-b+c+d-2e
\end{pmatrix}.
```

```math
H_8=\begin{pmatrix}
a+b+5(c+d+2e)/4 & \sqrt5(d-c)/4\\
\sqrt5(d-c)/4 & a-b+(c+d-2e)/4
\end{pmatrix}.
```

These are matrix elements of $`I_{O_2}\otimes\Xi`$ in the specified vectors. The [qutrit verifier](../verification/check_qutrit.py) checks all of them by exact tensor contraction. If the imaginary commutant coefficient is present it adds an imaginary off-diagonal element to each matrix. For a Hermitian compression with diagonal $`u,v`$ and off-diagonal $`z`$, sandwiching a block with entries $`i\kappa,-i\kappa`$ gives trace norm $`2|\kappa|\sqrt{uv-(\mathrm{Re}\,z)^2}`$. This follows from the trace and determinant of the resulting $`2\times2`$ Hermitian matrix. Complex-conjugation averaging removes the imaginary coefficient while preserving the causal constraints, positivity, and the objective. Only compressions to the support of $`\Delta`$ enter the trace norm because the sandwich has the same nonzero spectrum as the sandwich using the square root of that compression.

For $`m\ne0`$ the bias divided by $`|m|`$ is therefore

```math
G(a,b,c,d,e)=\frac{\sqrt{\det H_1}}{\sqrt{18}}
          +\frac{4\sqrt{\det H_8}}{3\sqrt5}.
```

This function is concave on the feasible set since $`\sqrt{\det H}`$ is concave for positive semidefinite $`2\times2`$ matrices. For example, it equals the infimum of $`\mathrm{Tr}(KH)/2`$ over positive definite $`K`$ of determinant one, as follows from the arithmetic–geometric mean inequality and continuity. At the feasible point $`x_*=(1,-1,2,0,0)/12`$, both compressions are positive definite, $`G(x_*)=1/6`$, and its gradient is $`(1,0,1/2,3/2,1)`$. Its supporting affine bound, combined with the causal trace conditions, is

```math
G(a,b,c,d,e)\le a+c/2+3d/2+e
                 =\frac16-\frac{a+b}{2}\le\frac16.
```

For the last step, $`a+b\ge0`$ is the expectation of $`\Xi`$ on $`|0,1,0\rangle`$, where the swap acts as identity and the Bell contractions vanish. Feasibility of $`x_*`$ follows directly from $`\Xi_*=(I-S)/12+E/6`$. This proves the upper bound. The control interference circuit attains it.

## An example and the small-angle regime

Take $`U=\mathrm{diag}(e^{2\pi i/9},e^{2\pi i/9},e^{-4\pi i/9})`$. Then $`|m|=3\sqrt3/2`$. The two-call parallel and fixed-order optima are approximately $`0.7547`$ and $`0.9330`$, respectively. More generally, for $`U=\mathrm{diag}(e^{i\theta},e^{i\theta},e^{-2i\theta})`$, the invariant is $`m=2\sin(3\theta)(1-\cos(3\theta))`$. The fixed-order advantage over guessing is $`9|\theta|^3/2+O(|\theta|^5)`$ near the identity.

## Fixed confidence near inversion symmetry

For the projective family $`U_\theta=\mathrm{diag}(1,1,e^{i\theta})`$ with $`0<\theta\le\pi/6`$, the fresh two-call circuit has bias

```math
b_\theta=\frac{\sin\theta(1-\cos\theta)}3=\Theta(\theta^3).
```

For independent repetitions of that readout, the two Bernoulli parameters are $`1/2\pm b_\theta`$. Hoeffding's inequality gives an upper bound of order $`b_\theta^{-2}`$ trials for fixed error. The Bernoulli relative entropy is $`2b_\theta\log((1+2b_\theta)/(1-2b_\theta))=\Theta(b_\theta^2)`$. Additivity under repetitions and Pinsker's inequality give the matching lower bound for that readout. Thus fresh two-call trials use order $`\theta^{-6}`$ oracle calls at fixed confidence.

To amplify the signal coherently, replace each of the two calls in the same circuit by $`\ell`$ consecutive calls on its physical wire, with

```math
\ell=\mathrm{round}\left(\frac{2\pi}{3\theta}\right),\qquad
\ell\theta\in[7\pi/12,3\pi/4] .
```

This implements the protocol on the powered gate, whose bias is at least $`\sqrt2/6`$ throughout the displayed interval. A constant number of repetitions achieves any prescribed constant confidence below one, with order $`\theta^{-1}`$ ordinary calls.

For a matching asymptotic lower bound, restrict the unknown basis to the identity and expand the difference between the final states of any $`q`$-call circuit one oracle slot at a time. Trace-norm contraction and $`\|\mathcal U_{U_\theta}-\mathcal U_{U_\theta^{\dagger}}\|_\diamond\le 2\|U_\theta-U_\theta^{\dagger}\|=4\sin\theta`$ give $`P_{q,\mathrm{seq}}\le 1/2+q\sin\theta`$. A positive fixed bias requires order $`\theta^{-1}`$ calls even with arbitrary ancillas and intermediate processing.
