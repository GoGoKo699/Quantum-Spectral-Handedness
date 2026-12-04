# From Watrous to spectral handedness

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018, DOI 10.1017/9781316848142. Section and page references below use the book numbering in the author's standard-layout chapter PDFs. [Book and chapter PDFs](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information)

| Read in Watrous | Use in this project |
| --- | --- |
| §2.2.2, pp. 77–90, especially Eqs. (2.65)–(2.66) | Turn a linear map into a Choi operator and recover the map from it. [Chapter 2](https://jhwatrous.github.io/TQI.2.pdf#page=20) |
| §3.1.1, p. 125 onward, especially Theorem 3.4 | Convert the trace norm of a difference of two candidate states into an equal-prior success probability. [Chapter 3](https://jhwatrous.github.io/TQI.3.pdf#page=2) |
| §3.3.3, p. 175 onward | Treat a parallel batch as a single channel with a larger input. Optimize the input and the readout jointly. [Chapter 3](https://jhwatrous.github.io/TQI.3.pdf#page=52) |
| §§7.1.1–7.1.2, pp. 391–407, especially Corollary 7.9 and Theorem 7.15 | Identify the symmetric and antisymmetric subspaces. Use permutations to span the operators commuting with a repeated change of basis. [Chapter 7](https://jhwatrous.github.io/TQI.7.pdf#page=2) |
| §7.2.1, p. 408 onward | Use Haar averaging to eliminate the unknown basis while preserving the fixed relation across uses. [Chapter 7](https://jhwatrous.github.io/TQI.7.pdf#page=19) |

## A unitary matrix and the channel it supplies

Write $`W`$ for the matrix in a circuit description of the device, so its channel sends $`X`$ to $`WXW^\dagger`$. Each phase multiple $`e^{i\theta}W`$ has the same action. If $`W=VUV^\dagger`$, the hidden basis is $`V`$, and forward and reverse promises use the spectra of $`U`$ and $`U^\dagger`$ up to this phase. A laboratory operation may depend on those promised spectra. It has no access to $`V`$.

Watrous writes $`J(\Phi)`$ for an unnormalized Choi operator. In this project one ordinary query on half of a normalized maximally entangled pair produces the state $`J(\Phi_W)/d`$. With output first in the tensor order, its vector is

```math
|w\rangle=(W\otimes I)|\Omega_d\rangle,
\qquad
|\Omega_d\rangle=\frac{1}{\sqrt d}\sum_{a=1}^{d}|a\rangle\otimes|a\rangle.
```

The overlap $`\langle\Omega_d|w\rangle=\mathrm{Tr}(W)/d`$ is an amplitude. A projection onto $`|\Omega_d\rangle`$ reads its magnitude squared. Comparing complex amplitudes requires coherence between two paths. All paths of a $`k`$-call protocol acquire the same factor $`e^{ik\theta}`$ under a change of matrix representative, so their relative phase is meaningful. [Oracle and score](../science/model.md)

## Averaging over one hidden basis

Conjugating $`W`$ by $`V`$ acts on the Choi vector as $`V\otimes\overline V`$. For one query, averaging over the hidden basis produces a state with weight $`|\mathrm{Tr}(W)|^2/d^2`$ on $`|\Omega_d\rangle`$ and the remaining weight spread uniformly on the orthogonal subspace. These weights are identical for $`W`$ and $`W^\dagger`$. Every one-query experiment therefore gives the same averaged statistics under the two promises.

For several calls, one basis transformation acts simultaneously on every slot. Averaging once over that common transformation keeps tensor correlations. The worst-basis score is bounded above by the Haar average. A circuit designed to attain the averaged optimum can be randomized by a common known change of laboratory basis on every call, making its score constant in the unknown basis. This is the step from a textbook discrimination problem for averaged objects to the minimax device problem. [Minimax model](../science/model.md)

## From permutation operators to phase information

The commutant in Watrous §7.1.2 supplies permutations for contracting the indices. A cycle of length $`j`$ on identical matrix copies produces $`p_j(W)=\mathrm{Tr}(W^j)`$. When a cycle contains $`W`$ and $`W^\dagger`$, opposite powers can cancel. Every term in the resulting calculation has matching positive and negative total weight, with weight no larger than the charged query count on each side. Its value is invariant under a global phase of $`W`$. For example, both sides of $`p_1(W)^2\overline{p_2(W)}`$ have weight two. Taking the adjoint conjugates the product and reverses the sign of its imaginary part.

Antisymmetric subspaces give an equivalent way to build amplitudes. The trace of $`W^{\otimes j}`$ on the $`j`$-fold antisymmetric subspace is $`e_j(W)`$, the sum of all products of $`j`$ distinct eigenvalues. Its dimension is $`\binom dj`$. This follows by expanding that subspace in wedges of eigenvectors. A maximally entangled probe for this subspace turns the trace divided by its dimension into an overlap. In either basis of spectral polynomials, compare two products of equal weight by preparing the two branches coherently and reading their relative imaginary component. [Invariant criterion and parallel witness](../science/query-threshold.md)

Three ingredients beyond the textbook make the criterion quantitative. First, exact charge balance follows from the ordinary-channel access rule. Second, the integer relations between characteristic coefficients determine how long a product needs to be before it detects a sign. Third, the resulting worst-case thresholds are attained by spectra whose characteristic polynomials have only two nonzero interior coefficients. The permutation and Haar facts alone do not determine those thresholds. [Upper and lower bounds](../science/query-threshold.md)

## A qutrit with two equal eigenvalues

Take the promised forward spectrum $`(1,1,e^{-2\pi i/3})`$. Its inverse spectrum has $`e^{2\pi i/3}`$ as the third eigenvalue. A single query reports no handedness even though the two inverse spectra remain distinct up to phase. To see what changes at two calls, assign a control qubit to a coherent choice between applying both calls to one signal and applying them to the two parts of an antisymmetric encoding.

The serial branch yields the normalized Choi vector of $`W^2`$. In the other branch, decoding the exterior square yields the conjugate representation with its determinant factor. Swapping the Choi registers transposes the encoded operator and produces the normalized vector of $`(\det W)W^\dagger`$. For the two branches, the imaginary part of the relevant overlap has magnitude

```math
\left|\mathrm{Im}\left(\frac{\mathrm{Tr}(W^3)}{3\det W}\right)\right|
=\left|\mathrm{Im}(e^{2\pi i/3})\right|=\frac{\sqrt 3}{2}.
```

A Pauli $`Y`$ measurement on the control yields a binary decision with success $`1/2+\sqrt 3/4\approx 93.3\%`$. The best parallel score is approximately $`75.5\%`$ for the same spectrum and two ordinary calls. The known controls route which register visits the second call. Each branch contains both visits, and no trials are discarded. [Circuit and optimality proof](../science/qutrit-optimum.md)

Watrous's discrimination theorem evaluates the final measurement after a strategy has selected its inputs and operations. The project also optimizes over the strategy. The parallel proof uses the symmetric and antisymmetric blocks. Its sequential counterpart allows memory between calls, so its converse uses causal normalization constraints in addition to a trace-norm calculation. [Qutrit converse](../science/qutrit-optimum.md)

## Compare basis promises on four levels

Apply the Choi convention and the Haar averaging argument to the same four-level oracle under three basis promises. A calibrated basis makes the two outputs of one probe orthogonal. An arbitrary unknown complex basis puts the forward and inverse matrices into the same conjugacy orbit. For a fixed, unknown real orthogonal basis, the one-call average has three blocks and still loses the sign. The joint two-call experiment retains the relative phase between the trace-squared amplitude and the transpose contraction $`\mathrm{Tr}(WW^{\mathsf T})`$.

Watrous §§2.2.2 and 3.1.1 connect the averaged Choi tensors to the optimal final measurement. For the real basis, the pairing tensors supply the Haar projection and the two-call tester normalization determines which input weights are operationally available. Recover the parallel and adaptive scores from the four skew blocks, then use the rational verifier to bound them without sampling bases. [Four-level proof and reproduction](../science/orthogonal-basis.md)

## Amplify before measuring

For the qutrit spectrum $`(1,1,e^{i\theta})`$ with small positive $`\theta`$, the two-call readout has bias proportional to $`\theta^3`$. Repeating that measurement independently therefore needs order $`\theta^{-6}`$ calls for fixed confidence. A different strategy composes ordinary calls on the same wire before each of the two readout slots, charging every call. Choose the number of compositions so the powered gate has a phase near $`2\pi/3`$ and gives a constant bias. This uses order $`\theta^{-1}`$ calls. A hybrid argument that changes one oracle slot at a time proves the matching order over all fixed-order strategies for that family. [Fixed-confidence analysis](../science/qutrit-optimum.md#fixed-confidence-near-inversion-symmetry)

Continue with the [30 milestones](MILESTONES.md).
