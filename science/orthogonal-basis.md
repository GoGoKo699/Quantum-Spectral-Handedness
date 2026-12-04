# Two forward calls distinguish inverse gates in an unknown real basis

The test uses the four-level gate

```math
U=\mathrm{diag}\!\left(\frac{1+i}{2}\begin{pmatrix}1&1\\-1&1\end{pmatrix},-i,1\right).
```

A trial supplies the ordinary channel of $`W_\pm=Q U^{\pm1} Q^{\mathsf T}`$, with $`Q\in O(4)`$ fixed and unknown. Use equal prior probabilities and score every trial. Known controls, auxiliary systems and memory are allowed.

| Basis promise | One call | Two parallel calls | Two fixed-order calls |
| --- | ---: | ---: | ---: |
| Calibrated conjugating basis $`Q`$ | $`1`$ | $`1`$ | $`1`$ |
| Unknown $`Q\in O(4)`$ | $`1/2`$ | $`0.765319232262183\ldots`$ | $`0.854756228500919\ldots`$ |
| Unknown $`Q\in U(4)`$ | $`1/2`$ | $`1/2`$ | $`1/2`$ |

For the calibrated case, query $`Q(e_3+e_4)/\sqrt2`$ with coordinates indexed from $`1`$. The two output states are orthogonal. For the complex case, replace $`Q^{\mathsf T}`$ by $`Q^\dagger`$. The inverse and forward orbits coincide because the eigenvalue multiset $`\{1,1,i,-i\}`$ is invariant under inversion. Haar averaging gives chance success at every query count.

## One-call equality and an explicit two-call test

Use unnormalized vectorization $`|A\rangle\rangle=\sum_{o,i}A_{oi}|o,i\rangle`$, with $`J(A)=|A\rangle\rangle\langle\langle A|`$. A Haar average gives an upper bound on the worst-case score. Pre- and post-conjugating both calls by the same randomly drawn real orthogonal basis change makes this average constant in $`Q`$. The Haar-average and worst-case optima therefore agree for each access model. This argument works even when the nuisance bases can differ under the two hypotheses.

The representation on $`|W\rangle\rangle`$ splits into the scalar, symmetric traceless and skew-symmetric matrix spaces, of dimensions $`1,9,6`$. Denote their projections by $`P_0,P_{\rm s},P_{\rm a}`$. For either sign the squared projection norms are $`1,2,1`$, so both one-call averages equal

```math
P_0+\frac29P_{\rm s}+\frac16P_{\rm a}.
```

For an explicit two-call test, send the two inputs of a canonical purification of $`\rho=P_0/2+P_{\rm a}/12`$ through the oracle in parallel. Define $`\phi=|I_4\rangle\rangle/2`$ and the real orthonormal vectors $`a=\phi_{\rm out}\otimes\phi_{\rm ref}`$ and $`b=|P_{\rm a}\rangle\rangle/\sqrt6`$, grouping the outputs together. Before the input filter, their amplitudes are

```math
\begin{aligned}
\langle a|W_\pm\otimes W_\pm\rangle\rangle
&=\frac{\mathrm{Tr}(W_\pm W_\pm^{\mathsf T})}{4}=\pm i/2,\\
\langle b|W_\pm\otimes W_\pm\rangle\rangle
&=\frac{(\mathrm{Tr}W_\pm)^2-\mathrm{Tr}(W_\pm^2)}{2\sqrt6}
=\frac{2}{\sqrt6}.
\end{aligned}
```

The input filter multiplies these by $`1/\sqrt2`$ and $`1/\sqrt{12}`$, respectively. Measure $`i|a\rangle\langle b|-i|b\rangle\langle a|`$, with a fair guess on the zero eigenspace. This succeeds with probability $`7/12`$ for every $`Q`$, under either hypothesis.

## Reduction to four skew blocks

Order the wires as $`O_2,I_2,O_1,I_1`$. Define

```math
\Delta=\int\bigl[J(QUQ^{\mathsf T})^{\otimes2}
-J(QU^\dagger Q^{\mathsf T})^{\otimes2}\bigr]\,dQ.
```

A real reflection of the first plane conjugates $`U^\dagger`$ to $`\overline U`$, so $`\Delta=iD`$ for a real skew matrix $`D`$. Average a tester with its complex-conjugate, label-swapped tester to make the deterministic normalization real without changing the objective. An invariant fixed-order tester has normalization

```math
T=I_{O_2}\otimes\Xi,\qquad \Xi\succeq0,\qquad
\mathrm{Tr}_{I_2}\Xi=I_{O_1 I_1}/4.
```

For parallel access $`T=I_{O_2O_1}\otimes\rho_{I_2I_1}`$ in grouped order. The optimal measurement for fixed $`T`$ gives success $`1/2+\|\sqrt T\Delta\sqrt T\|_1/4`$, by factoring the two positive outcome operators against their sum $`T`$.

The adaptive normalization has a direct implementation. Use an initial normalized Bell state on $`I_1`$ and a reference. Between calls, apply the isometry with matrix entries $`K_{i_2 m,o_1 i_1}=2(\sqrt\Xi)_{m,i_2o_1i_1}`$. The partial trace condition gives $`K^\dagger K=I`$. The second call acts on $`I_2`$. The final state on $`O_2,m`$ is $`\sqrt T\,|W\rangle\rangle^{\otimes2}`$, so the final measurement can be the sign of its averaged-state difference. This circuit uses the supplied forward channel on both invocations.

The Haar projection can be computed exactly. For each pairing $`\pi`$ of eight slots, let $`P_\pi`$ be the tensor with entries $`\prod_{(a,b)\in\pi}\delta_{i_ai_b}`$, and put the 105 tensors into the columns of $`P`$. The pairings span the invariant tensors and their Gram matrix is nonsingular here. For $`v=|U\rangle\rangle^{\otimes2}`$,

```math
\mathrm{vec}D=P(P^{\mathsf T}P)^{-1}P^{\mathsf T}
\mathrm{vec}\bigl(2\mathrm{Im}(vv^\dagger)\bigr).
```

Let $`C=-\sum_{a\lt b}(\sum_{r=1}^4(E_{ab}-E_{ba})_r)^2`$, the total orthogonal Casimir, and let $`D_c`$ be the part of $`D`$ on the eigenspace $`C=c`$. The only contributing values are $`c=0,4,8,12`$. The nonzero eigenvalues of $`\sqrt T\,iD_c\sqrt T`$ are $`\pm\sqrt{q_c}`$, each with multiplicity $`d_c=1,6,9,10`$, respectively. Set $`q_c=0`$ when a block vanishes. These block identities follow from

```math
(D_cT)^3=-q_cD_cT,\qquad q_c=-\mathrm{Tr}((D_cT)^2)/(2d_c).
```

They can be checked by polynomial coefficient comparison with the normalizations below. Equivalently, under the spin cover of $`SO(4)`$, the four active Casimir values correspond to $`(0,0)`$, $`(1,0)\oplus(0,1)`$, $`(1,1)`$ and $`(2,0)\oplus(0,2)`$, respectively. The exact unweighted skew ranks are $`2,12,18,20`$. Reflections exchange the two spins in each paired sector, so the skew rank is two on the multiplicity coordinates of each contributing irreducible sector. The trace identity follows after any invariant input weighting. The weighted skew blocks then give success $`1/2+\tfrac12\sum_c d_c\sqrt{q_c}`$.

## Parallel optimum

Write $`\rho=xP_0+(y/9)P_{\rm s}+(z/6)P_{\rm a}`$ with $`x+y+z=1`$. In Casimir order,

```math
(q_0,q_4,q_8,q_{12})=
\left(\frac{36xy+81xz+yz}{729},\frac{2yz}{729},
\frac{y^2+9xy+27xz+6yz}{6561},\frac{2yz}{18225}\right).
```

Define $`f(x,y,z)=\sqrt{36xy+81xz+yz}+8\sqrt{2yz}+3\sqrt{y^2+9xy+27xz+6yz}`$. The exact optimum is $`P_{\rm par}=\frac12+f(x,y,z)/54`$ at the unique interior stationary point of $`f(1-y-z,y,z)`$. The square roots are concave, as square roots of two-dimensional positive compression determinants. The first is strictly concave on the simplex by the reversed Cauchy–Schwarz inequality for its Lorentzian quadratic form. The boundary values are below $`13`$, while $`f(1/3,1/6,1/2)\gt14`$. Thus the interior stationary point exists and is unique. The weights begin $`(0.3580795574263,0.1934058154057,0.4485146271680)`$.

## Fixed-order optimum

Let $`s`$ be the unique root in $`(0.96972028327915012554,0.96972028327915012555)`$ of

```math
\begin{aligned}
0={}&49600s^{10}-1185600s^9+12227792s^8-70688576s^7
 +248054404s^6-529335220s^5\\
 &+628609399s^4-261752078s^3-223984657s^2+270864264s-73272104.
\end{aligned}
```

Then with $`f_s=1+2s-s^2`$, $`B=(4s^2-14s+4)/(21-6s)`$ and $`D_s=48f_s+4B^2+12(B+2)^2`$, the exact result is

```math
P_{\rm ad}=\frac12+\frac{\sqrt{D_s}+12-2B}{48\sqrt{f_s}}.
```

Here is the invariant normalization and face computation underlying the formula. On $`I_2,O_1,I_1`$, use the slot indices $`0,1,2`$. Let $`F_{ij}`$ exchange two slots and $`C_3`$ cycle all three. Let $`E_j`$ place a vector into slot $`j`$ with an unnormalized Bell vector on the other slots, and put $`B_{ij}=E_iE_j^{\mathsf T}`$. A real invariant trace-normalized $`\Xi`$ is

```math
\begin{aligned}
\Xi(t)={}&t_0 I+t_1(4F_{01}-I)+t_2(4F_{02}-I)\\
&+t_3(4(C_3+C_3^{\mathsf T})-2F_{12})\\
&+t_4(4B_{11}-I)+t_5(4B_{22}-I)\\
&+t_6(4(B_{01}+B_{10})-2B_{00})+t_7(4(B_{02}+B_{20})-2B_{00})\\
&+t_8(4(B_{12}+B_{21})-2F_{12}),
\qquad t_0=1/16.
\end{aligned}
```

The real symmetric pairing commutant has dimension 11, and the partial trace imposes three independent equations. The eight directions here span the kernel. The coefficient rows below describe $`q_c=k_c(A_c B_c-\gamma_c L_c^2)`$ as forms in $`(t_0,\ldots,t_8)`$.

| $`c`$ | $`d_c`$ | $`k_c`$ | $`\gamma_c`$ |
| ---: | ---: | ---: | ---: |
| 0 | 1 | $`32/27`$ | $`3/2`$ |
| 4 | 6 | $`4/27`$ | $`3`$ |
| 8 | 9 | $`8/81`$ | $`32/9`$ |
| 12 | 10 | $`4/675`$ | $`12`$ |

| $`c`$ | Form | Coefficients in order |
| ---: | --- | --- |
| 0 | $`A_c`$ | $`1,3,0,3/2,8,-1,27/2,-9/2,-1/2`$ |
| 0 | $`B_c`$ | $`1,-5,1,-5,5,-1,-15,-3,-1`$ |
| 0 | $`L_c`$ | $`0,0,2,1,6,0,3,3,1`$ |
| 4 | $`A_c`$ | $`1,-1,3,0,-1,5,-3,9,0`$ |
| 4 | $`B_c`$ | $`1,-1,-5,0,-1,1,-1,-5,0`$ |
| 4 | $`L_c`$ | $`0,0,0,0,0,2,1,1,0`$ |
| 8 | $`A_c`$ | $`1,3,3,6,13/3,13/3,8,8,26/3`$ |
| 8 | $`B_c`$ | $`1,-3,-3,-6,-1/3,-1/3,-4,-4,-2/3`$ |
| 8 | $`L_c`$ | $`0,0,0,0,1,1,0,0,2`$ |
| 12 | $`A_c`$ | $`1,-3,-3,-6,-1,-1,0,0,-2`$ |
| 12 | $`B_c`$ | $`1,1,1,-2,-1,-1,0,0,2`$ |
| 12 | $`L_c`$ | $`0,1,-1,0,0,0,0,0,0`$ |

To reproduce the quadratic coefficients, scale $`D_c=G_c/b_c`$ to a primitive integer matrix $`G_c`$. Put $`w=G_c e_j`$ and $`v=G_c w`$, with zero-based indices $`j=0,1,0,5`$ in the four blocks. Then the trace expression for $`q_c`$ equals

```math
\frac{(v^{\mathsf T}Tv)(w^{\mathsf T}Tw)-(v^{\mathsf T}Tw)^2}
{b_c^2(w^{\mathsf T}w)^2}.
```

The equality is coefficientwise for the normalizations above. This form shows the concavity of $`\sqrt{q_c}`$ on the feasible domain.

The optimum lies on the face with $`h=t_0+3t_1+3t_2+6t_3-t_4-t_5-2t_8=0`$, since $`h`$ is the eigenvalue on the fully symmetric traceless three-tensor space. The exact candidate has $`\Xi\succeq0`$, positive $`q_c`$, and satisfies

```math
\nabla_{t_1,\ldots,t_8}\Bigl(\sum_c d_c\sqrt{q_c}\Bigr)=-\mu\nabla h,\qquad \mu\gt0.
```

For every feasible $`t'`$ we have $`h(t')\ge0`$, so concavity bounds the objective at $`t'`$ by its candidate value minus $`\mu h(t')`$. The univariate root certificate reconstructs the feasible stationary point, checks the normal derivative and proves the stated exact algebraic value.

For the explicit root construction, use the following seven coordinates on the face, writing $`h_*=t_0+3t_1+3t_2+6t_3-t_4-t_5-2t_8`$ for the face eigenvalue and $`h`$ for a coordinate:

```math
\begin{aligned}
e&=-2t_6-2t_7,\\
h&=t_0-t_1-t_2-2t_3-t_4-t_5-2t_8,\\
q&=4t_1+6t_3-2t_8,\qquad w=4t_1+4t_3,\\
b&=4t_4-q/3,\qquad c'=4t_6+w/3,\\
d&=e+t_0-t_1-t_2-t_4-t_5+q/3.
\end{aligned}
```

On $`h_*=0`$, these coordinates determine $`t_1,\ldots,t_8`$. With $`N=16t_0`$ the four radicands become

```math
\begin{aligned}
X&=b(e+h/3)-(c')^2,\\
Y&=d(N-4b-4d+4e-4h+28q/3-8w)\\
 &\quad-4(c'+d+e+(q-w)/3)^2,\\
Z&=(e+h)(N-12(e+h))-4e^2,\\
V&=-hq-w^2.
\end{aligned}
```

The excess success on this face is $`S=2\sqrt X+\sqrt Y+\sqrt Z+\tfrac23\sqrt V`$. At the isolated root let $`L=1/\sqrt{D_s}`$, $`a=e+h/3`$, and take

```math
\begin{aligned}
e&=(B+2)L/4,& h&=(1-2BL)/24-e,\\
q&=-h(10-4s)/(7-2s)^2,& w&=h(s-3)/(7-2s),\\
d&=(q-w-sh)/(3(s-1))-e,\\
b&=a(1+2s),& c'&=-as.
\end{aligned}
```

Substituting gives $`\sqrt X=a\sqrt{f_s}`$, $`\sqrt Y=2d\sqrt{f_s}`$, $`\sqrt Z=L\sqrt{f_s}`$ and $`\sqrt V=h\sqrt{f_s}/(7-2s)`$. The vanishing tangent derivatives reduce to the auxiliary identity

```math
L=
\frac{3(2s-7)(20s^3-152s^2+344s-191)}
{2(40s^5-732s^4+4978s^3-16081s^2+24741s-14332)}.
```

Squaring it and imposing $`L^2 D_s=1`$ yields the displayed polynomial. The isolated interval fixes the positive sign and the companion verifier checks the identities, positivity on the face complement and the negative normal derivative. Euler's identity at $`N=1`$ gives $`S=\partial_N S=1/(4\sqrt{f_s})+(e+h)/(2L\sqrt{f_s})`$, which is the formula above.

## Certified numerical bounds

The independent numerical-bounds verifier constructs feasible rational normalizations for both regimes. It bounds the resulting values with integer square roots. For each regime it constructs $`\Omega=\sum_c -D_cT D_c/s_c\succeq\pm iD`$, where $`0\lt s_c\le\sqrt{q_c}`$ is rational. The individual inequalities follow from the two nonzero eigenvalues of each weighted skew block. Therefore for every competing $`T'`$,

```math
\|\sqrt{T'}\Delta\sqrt{T'}\|_1\le\mathrm{Tr}(\Omega T').
```

For parallel access the verifier bounds the output partial trace of $`\Omega`$ by a scalar. For adaptive access it checks $`I_{I_2}\otimes Y\succeq\mathrm{Tr}_{O_2}\Omega`$, giving $`\mathrm{Tr}(\Omega T')\le\mathrm{Tr}(Y)/4`$. Fraction-free elimination proves these upper bounds.

| Model | Lower bound | Upper bound |
| --- | ---: | ---: |
| Parallel | $`0.7653192322621785`$ | $`0.7653192322623750`$ |
| Fixed order | $`0.8547562285008655`$ | $`0.8547562285019290`$ |

Run [verify_orthogonal_handedness.py](../verification/verify_orthogonal_handedness.py) for the rational bounds, and [verify_adaptive_root.py](../verification/verify_adaptive_root.py) for the univariate certificate. They use NumPy and, for the univariate certificate, SymPy with mpmath. They use no optimization solver or sampled basis average.

## Relation to the two projects

Both representatives here have determinant $`+1`$. The inversion test uses the known real structure through $`\mathrm{Tr}(WW^{\mathsf T})`$, which is related to the real structure used by the Hodge test in [Quantum-Orientation-Test](https://github.com/GoGoKo699/Quantum-Orientation-Test). The [arbitrary complex basis promise](model.md) identifies the inverse and forward orbits in this example. Its causal tester formalism applies after restricting the basis group, with a strict adaptive advantage.

- John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018), §§3.1.1 and 3.3.1–3.3.2. [Author’s edition](https://cs.uwaterloo.ca/~watrous/TQI/)
- G. Chiribella, G. M. D’Ariano and P. Perinotti, *Theoretical framework for quantum networks*, Phys. Rev. A **80**, 022339 (2009). [Paper](https://arxiv.org/abs/0904.4483)
- B. Collins and S. Matsumoto, *On some properties of orthogonal Weingarten functions*, J. Math. Phys. **50**, 113516 (2009). [Paper](https://arxiv.org/abs/0903.5143)
