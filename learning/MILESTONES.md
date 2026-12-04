# Thirty milestones for spectral handedness

The map follows a single question. How many ordinary calls to a unitary channel reveal whether its eigenphases have been reversed when its eigenbasis is hidden? The first 12 milestones connect the relevant physical and mathematical objects into the experiment. The remaining 18 develop the query threshold and the qutrit comparison, with the four-level real-basis example as a second test of the same methods. The [Watrous bridge](WATROUS_BRIDGE.md) identifies the book sections and translates the conventions used here.

## Background and preliminaries

### M01 — Unitaries and eigenphases

**Central question.** What does a unitary's spectrum tell us about a state it acts on?

**Understanding target.** On an eigenvector a unitary contributes one phase factor. A superposition of eigenvectors can register the difference between their phases. An inverse unitary conjugates every eigenvalue.

**Dependencies and story role.** Begin with the gate and its action on a state.

**Conceptual connection.** Reversal is an orientation change of the eigenvalue configuration on the unit circle.

**Source pointers.** Watrous §1.1 and the [model](../science/model.md).

### M02 — A matrix representative of a channel

**Central question.** Why do two matrices separated by a global phase describe one device operation?

**Understanding target.** The phase on a matrix cancels with its conjugate when the device maps a density operator to another density operator. A promise about an ordinary channel specifies a spectrum only up to a common phase.

**Dependencies and story role.** Uses M01. Identify the physical access before assigning spectral data to it.

**Conceptual connection.** The quantities measured later compare amplitudes carrying the same global phase power.

**Source pointers.** Watrous §§2.2.2–2.2.3 and the [channel convention](WATROUS_BRIDGE.md#a-unitary-matrix-and-the-channel-it-supplies).

### M03 — Spectra without an eigenbasis

**Central question.** What remains unknown when the eigenvalues have been calibrated?

**Understanding target.** Unitary conjugation moves every eigenvector together and preserves the unordered eigenvalue list. The same hidden change of basis is used on each call, so the experiment can retain correlations between calls.

**Dependencies and story role.** Uses M01–M02. Turn the single operation into the two promised families.

**Conceptual connection.** Coinciding spectra up to phase make the forward and inverse families identical under arbitrary complex basis changes. The four-level example compares that case with a real orthogonal restriction on the same basis change.

**Source pointers.** Watrous §1.1, the [oracle promise](../science/model.md), and the [basis comparison](../science/orthogonal-basis.md).

### M04 — Query slots and physical resources

**Central question.** What is held fixed when comparing a parallel apparatus and a sequential one?

**Understanding target.** Both have a hard count of ordinary calls and may use ancillas and known operations. Parallel apparatuses prepare all query inputs before using the device. A sequential apparatus can retain quantum data between calls and route an earlier output into a later slot.

**Dependencies and story role.** Uses M02–M03. Establish the charged resource and the allowed difference between strategies.

**Conceptual connection.** The same two visits can yield different success probabilities on a qutrit.

**Source pointers.** Watrous §3.3.3 and the [operational model](../science/model.md).

### M05 — Vectorization and a normalized probe

**Central question.** How can an ordinary call produce a bipartite vector that records the matrix entries?

**Understanding target.** Applying the channel to half of a maximally entangled pair produces its normalized Choi state. For a unitary it is a pure state, and its overlap with the original pair is the unitary trace divided by dimension.

**Dependencies and story role.** Uses M02 and M04. Introduce the state that encodes one invocation.

**Conceptual connection.** The trace amplitude becomes a building block for higher spectral moments.

**Source pointers.** Watrous §2.2.2, Eqs. (2.64)–(2.66), and the [Choi convention](WATROUS_BRIDGE.md#a-unitary-matrix-and-the-channel-it-supplies).

### M06 — How a Choi vector transforms

**Central question.** What acts on the two Choi registers when the input matrix is conjugated?

**Understanding target.** The physical output register transforms by the basis unitary, and its reference transforms by the complex conjugate. The maximally entangled vector is fixed by this joint action.

**Dependencies and story role.** Uses M03 and M05. Translate the hidden basis into a representation on the query state.

**Conceptual connection.** The same conjugation acts diagonally across a whole batch, exposing the tensor symmetries used in the proof.

**Source pointers.** Watrous §2.2.2 and [averaging over one hidden basis](WATROUS_BRIDGE.md#averaging-over-one-hidden-basis).

### M07 — Two outcomes and an equal-prior score

**Central question.** How does an observable turn a sign into a success probability?

**Understanding target.** An effect's expectation is its outcome probability. For a binary observable with outcomes $`+1,-1`$, equal opposite means under the two hypotheses put the success bias at half the absolute mean. Uninformative outcomes can contribute a random guess to keep every run in the score.

**Dependencies and story role.** Uses M04–M05. Define the statistic that the later construction and converse share.

**Conceptual connection.** A small imaginary amplitude produces a small advantage over guessing, even with all trials counted.

**Source pointers.** Watrous §§2.3 and 3.1.1 and the [decision model](../science/model.md).

### M08 — An optimal final measurement

**Central question.** Which feature of two candidate states controls equal-prior discrimination?

**Understanding target.** The Holevo–Helstrom measurement projects according to the sign of the difference of the states. The trace norm of that difference, divided by four, is the excess success probability over one half. This optimization holds once the two final states have been fixed.

**Dependencies and story role.** Uses M05 and M07. Establish the readout benchmark before optimizing the probe.

**Conceptual connection.** The qutrit calculation must still choose a parallel input or a causal tester to maximize this distinguishability.

**Source pointers.** Watrous §3.1.1, Theorem 3.4, and the [qutrit converse](../science/qutrit-optimum.md).

### M09 — Permutation cycles and traces

**Central question.** Why does closing a cycle of matrix indices produce a power trace?

**Understanding target.** A cycle contracts each output index with the next matrix's input index and closes the last pair. The contraction is the trace of the product around that cycle. Disjoint cycles give the product of their traces.

**Dependencies and story role.** Uses M05–M06. Introduce the scalar quantities behind the moment calculation.

**Conceptual connection.** A tensor permutation of queried registers can read a moment without having to compose every call on the same signal.

**Source pointers.** Watrous §§7.1.1–7.1.2 and the [permutation bridge](WATROUS_BRIDGE.md#from-permutation-operators-to-phase-information).

### M10 — Exterior powers and characteristic coefficients

**Central question.** What is the trace of a repeated unitary on an antisymmetric input space?

**Understanding target.** A wedge of $`j`$ eigenvectors carries the product of their $`j`$ eigenvalues. Summing over all choices yields the elementary symmetric coefficient $`e_j`$. The number of choices is the dimension of the wedge space.

**Dependencies and story role.** Uses M01 and M09. Add a physical probe for the characteristic-polynomial basis.

**Conceptual connection.** A second exterior power also supplies the conjugate representation in the qutrit routing circuit.

**Source pointers.** Watrous §7.1.1, Corollary 7.9, and the [exterior-power bridge](WATROUS_BRIDGE.md#from-permutation-operators-to-phase-information).

### M11 — Averaging an unknown common basis

**Central question.** What can a Haar average tell us about a single device with a fixed but unknown eigenbasis?

**Understanding target.** The least favorable score is at most its Haar average. A common known random relabeling of the device's basis makes the averaged score constant in the hidden basis. Averaging every call separately would describe a different device.

**Dependencies and story role.** Uses M03, M06 and M08. Reconcile the unknown-basis promise with a calculable symmetric experiment.

**Conceptual connection.** A Haar-averaged process with a fixed basis retains the multi-call information from which handedness emerges.

**Source pointers.** Watrous §7.2.1, [model](../science/model.md) and [Haar bridge](WATROUS_BRIDGE.md#averaging-over-one-hidden-basis).

### M12 — The complete discrimination experiment

**Central question.** How do the oracle, tested alternatives, query count and score fit in one experiment?

**Understanding target.** A trial chooses a sign with equal prior and uses one fixed hidden basis. The experimenter designs known input and control operations, spends the allowed calls to the resulting ordinary channel and returns one sign. A projective coincidence gives a blind case at all budgets.

**Dependencies and story role.** Uses M01–M11. Combine the prerequisites into the promised minimax task.

**Conceptual connection.** This same experiment underlies the first detectable query and the exact finite-budget qutrit optimum.

**Source pointers.** Watrous §§3.1.1, 3.3.3 and 7.2.1 and the [model](../science/model.md).

## Narrative and innovation

### M13 — One call loses the sign

**Central question.** Why does a known spectrum with genuinely distinct inverse orientation still give a blind first call?

**Understanding target.** The one-call twirl is a mixture on the span of the maximally entangled vector and its orthogonal complement. The weights depend on the magnitude squared of the trace, which the inverse shares.

**Dependencies and story role.** Uses M05–M06 and M11–M12. Find the first obstruction in the smallest query budget.

**Conceptual connection.** An imaginary relative phase across multiple visits is the information the one-call twirl loses. In the real-basis example, the scalar, symmetric traceless and skew-symmetric one-call blocks have equal weights for the two hypotheses, while two calls retain a transpose contraction.

**Source pointers.** Watrous §7.2.1, [one-query bridge](WATROUS_BRIDGE.md#averaging-over-one-hidden-basis), the [qutrit calculation](../science/qutrit-optimum.md), and the [real one-call twirl](../science/orthogonal-basis.md#one-call-equality-and-an-explicit-two-call-test).

### M14 — One operator records all fixed-order tests

**Central question.** When does equality of twirled Choi tensors imply blindness even with adaptive quantum memory?

**Understanding target.** A fixed-order circuit's two decision probabilities are linear in the tensor of the ordinary Choi operators for its slots. A control step between calls can change the linear test applied to that tensor. If the averaged tensors coincide, both decision probabilities coincide for all such tests.

**Dependencies and story role.** Uses M04–M06 and M11–M13. Extend the obstruction from one call to arbitrary fixed budgets.

**Conceptual connection.** This is how a parallel witness can attain the earliest detectable budget of a larger causal strategy class.

**Source pointers.** Watrous §2.2.2 and the [query criterion](../science/query-threshold.md).

### M15 — The equality of weighted degrees

**Central question.** Which spectral products can the ordinary channel encode at a given query count?

**Understanding target.** The Choi tensor has one forward and one conjugate matrix factor per slot. Reordering tensor factors converts the Haar twirl to a permutation commutant. A mixed cycle reduces to a net trace power because $`W`$ is unitary. The total positive degree equals the total negative degree, each no greater than the query budget.

**Dependencies and story role.** Uses M02, M09 and M14. Identify every possible scalar contribution to the averaged tensor.

**Conceptual connection.** Reality of all products of allowed weight makes the moment tensor invariant under reversal.

**Source pointers.** Watrous §7.1.2, Theorem 7.15, and the [invariant criterion](../science/query-threshold.md).

### M16 — Turning an imaginary product into a test

**Central question.** What would an apparatus do with a spectral product that changes under the adjoint?

**Understanding target.** Prepare coherent branches that generate the two trace amplitudes of equal weight. Read their imaginary cross term, which conjugation negates. Every trial is recorded, including outcomes outside the readout subspace.

**Dependencies and story role.** Uses M05, M07, M09–M10 and M15. Convert an algebraic criterion into attainable positive bias.

**Conceptual connection.** Permutations give one set of amplitudes and antisymmetric probes give another. Both use the same query accounting.

**Source pointers.** Watrous §§2.3 and 7.1.1 and the [constructive proof](../science/query-threshold.md).

### M17 — Two bases for the same criterion

**Central question.** Why can the proof switch from power traces to characteristic coefficients without costing queries?

**Understanding target.** Newton identities express each set through the other using real coefficients and preserving the weighted degree. Consequently, all balanced products up to a given degree are real in both descriptions, or some product is nonreal in each description.

**Dependencies and story role.** Uses M10 and M15–M16. Choose coefficients that expose the inverse relation on the unit circle.

**Conceptual connection.** The permutation argument yields power traces directly, while sparse examples are easier to see in characteristic coefficients.

**Source pointers.** [Weighted coefficient criterion](../science/query-threshold.md).

### M18 — Phase relations between nonzero coefficients

**Central question.** How does the absence of an imaginary product constrain the individual coefficient phases?

**Understanding target.** Use the support of the coefficient list and attach weight $`j`$ to $`e_j`$. A product from any integer relation between these weights compares a signed sum of coefficient phases to zero modulo $`\pi`$. Primitive two-weight relations generate the integer kernel, so pair conditions suffice for the full phase consistency check.

**Dependencies and story role.** Uses M15 and M17. Replace a search over products by finitely many phase comparisons.

**Conceptual connection.** The least common multiple of two weights is the query degree of their primitive pair comparison.

**Source pointers.** [Integer relations and pair witnesses](../science/query-threshold.md).

### M19 — The complement relation on the unit circle

**Central question.** Why can high-index coefficients be recovered from lower-index ones for a unitary spectrum?

**Understanding target.** Choose a determinant-one representative. Taking the product of all eigenvalues and conjugating the product on a selected subset yields the product on its complement. Hence $`e_{d-j}=\overline{e_j}`$, and a midpoint coefficient in even dimension is real.

**Dependencies and story role.** Uses M01–M03 and M17–M18. Exploit the physical unit-circle restriction to lower the cost of the pair tests.

**Conceptual connection.** Comparing a small weight with its complement checks the same phase condition as comparing that weight with the determinant.

**Source pointers.** [Complementary coefficient relations](../science/query-threshold.md).

### M20 — A finite ceiling for any distinct inverse pair

**Central question.** How does comparing low weights and complementary weights bound the search uniformly in dimension?

**Understanding target.** It suffices to compare the weights up to half the dimension to one another, and each to the determinant through its complement. Their least common multiples are bounded by $`\lfloor d^2/4\rfloor`$. Parity and common factors explain the sharper even-dimensional ceilings.

**Dependencies and story role.** Uses M18–M19. Convert phase consistency into a dimension-dependent query bound.

**Conceptual connection.** To make this bound sharp we need spectra whose first useful pair has two large coprime complementary weights.

**Source pointers.** [Dimension-dependent upper bound](../science/query-threshold.md).

### M21 — Sparse coefficients with genuine unitary roots

**Central question.** How can two isolated coefficients describe an actual spectrum of a unitary?

**Understanding target.** Perturb the characteristic polynomial of a determinant-one regular polygon by a small conjugate pair of complementary coefficients. The polynomial is self-inversive. Each simple root stays near its original root and must equal its own reciprocal conjugate, placing it on the unit circle.

**Dependencies and story role.** Uses M01 and M19–M20. Build a physical lower-bound family from the desired phase pattern.

**Conceptual connection.** The roots give a concrete gate promise, so an arithmetic obstruction translates to a query obstruction.

**Source pointers.** [Sparse unit-circle spectra](../science/query-threshold.md).

### M22 — The cost of the first nonreal comparison

**Central question.** Why do two coprime complementary weights force a quadratic budget?

**Understanding target.** Let the only interior weights be coprime $`j`$ and $`k`$ with $`j+k=d`$. The determinant can balance phases only through relations that cost at least $`jk`$ if they have a nontrivial phase. An imaginary comparison between the two complementary coefficients attains that degree for a generic perturbation phase.

**Dependencies and story role.** Uses M18–M21. Match the cost ceiling with a witness of blindness at every smaller degree.

**Conceptual connection.** Taking nearly equal coprime weights gives the worst dimension scaling, with different choices needed in the two even congruence classes.

**Source pointers.** [Sharp lower-bound construction](../science/query-threshold.md).

### M23 — The threshold theorem across dimensions

**Central question.** How do the local tests and sparse examples yield a worst-case statement?

**Understanding target.** A given distinct inverse spectrum has an exact first detectable degree. The largest such degree in a dimension is attained by a sparse unitary spectrum. In dimension two every projective spectrum coincides with its inverse, so there is no distinct-pair case there.

**Dependencies and story role.** Uses M13–M22. Synthesize the general criterion, construction and converse before returning to signal size.

**Conceptual connection.** The theorem determines when a bias first appears. The qutrit analysis then asks how large that bias can be at the first useful budget.

**Source pointers.** [Threshold theorem](../science/query-threshold.md) and [qutrit optimum](../science/qutrit-optimum.md).

### M24 — The qutrit's single cubic statistic

**Central question.** Why does the phase of the trace cubed control both exact two-call scores?

**Understanding target.** For a determinant-one qutrit with trace $`t`$, the second characteristic coefficient is $`\overline t`$. The degree-two product $`e_1^2\overline{e_2}`$ is $`t^3`$. Its imaginary part is invariant under the remaining cubic roots of unity and is nonzero exactly when the inverse projective orbits differ.

**Dependencies and story role.** Uses M17, M19 and M23. Specialize the existence theorem to a parameter controlling attainable probabilities.

**Conceptual connection.** The same statistic is the imaginary part of $`\mathrm{Tr}(W^3)/\det W`$, which can be read with serial/exterior-square interference.

**Source pointers.** [Qutrit invariant](../science/qutrit-optimum.md) and the [worked example](WATROUS_BRIDGE.md#a-qutrit-with-two-equal-eigenvalues).

### M25 — The optimal parallel input balance

**Central question.** What does a parallel qutrit test have to balance to read the largest possible phase signal?

**Understanding target.** The two input registers split into symmetric and antisymmetric sectors. The inverse sign is stored in the coherence between equivalent components of those sectors after the twirl. For the allowed positive input weights, equally occupying the two sectors maximizes that cross coherence.

**Dependencies and story role.** Uses M08, M10–M11 and M24. Optimize the first useful parallel budget.

**Conceptual connection.** The parallel result fixes a numerical benchmark for the same two ordinary calls under causal routing.

**Source pointers.** Watrous §§3.3.3 and 7.1.1 and the [parallel optimum](../science/qutrit-optimum.md).

### M26 — Coherently routing two calls

**Central question.** What information can be placed in superposition when the device itself is available only as an ordinary channel?

**Understanding target.** Prepare a control qubit that selects between two known routing patterns. One sends the same signal through both calls. The other queries both parts of an antisymmetric encoding. Each branch visits the same ordinary channel twice, and both share the same phase under a change of matrix representative.

**Dependencies and story role.** Uses M04–M06, M10 and M24–M25. Build the causal circuit with explicit resources.

**Conceptual connection.** The alternate routes create two matrix-vector states whose overlap directly carries the cubic sign.

**Source pointers.** [Causal circuit](../science/qutrit-optimum.md) and the [worked example](WATROUS_BRIDGE.md#a-qutrit-with-two-equal-eigenvalues).

### M27 — The control-qubit readout

**Central question.** Where does the sign appear after the two routes interfere?

**Understanding target.** Exterior-square decoding followed by the exchange of Choi registers gives the vector of $`(\det W)W^\dagger`$. The serial branch gives the vector of $`W^2`$. The control qubit's imaginary off-diagonal entry therefore reads the imaginary part of $`\mathrm{Tr}(W^3)/(3\det W)`$ up to the outcome-label convention.

**Dependencies and story role.** Uses M05, M07, M24 and M26. Translate the circuit into a basis-independent success probability.

**Conceptual connection.** A Pauli $`Y`$ readout achieves the optimal causal value once the tester bound is established.

**Source pointers.** [Readout derivation](../science/qutrit-optimum.md) and the [worked example](WATROUS_BRIDGE.md#a-qutrit-with-two-equal-eigenvalues).

### M28 — A causal converse for the qutrit

**Central question.** What prevents a different sequential strategy from beating the routing test?

**Understanding target.** The sum of the tester's outcome operators obeys trace constraints that enforce the order of the two uses. Basis symmetry reduces the relevant input normalization to a small commutant, and the sign sits in two reduced blocks. A supporting inequality bounds their trace-norm contribution over the full causal normalization set.

**Dependencies and story role.** Uses M08, M11, M14, M25 and M27. Match the circuit with a converse for unrestricted fixed-order inter-call control.

**Conceptual connection.** The resulting success probability is exact even when a sequential tester uses more memory than the attaining circuit. The four-level example uses the same causal partial trace condition and a different commutant.

**Source pointers.** [Qutrit causal normalization and optimum](../science/qutrit-optimum.md) and [orthogonal skew blocks](../science/orthogonal-basis.md#reduction-to-four-skew-blocks).

### M29 — Two exact scores at the same spectrum

**Central question.** What does the equal-eigenvalue example show about memory between calls?

**Understanding target.** For the spectrum $`(1,1,e^{-2\pi i/3})`$, one query gives one half, two parallel calls give about $`75.5\%`$, and the causal route gives about $`93.3\%`$. The comparison holds at fixed calls, equal priors and the same unknown-basis promise. It measures the value of coherent intermediate routing at this budget.

**Dependencies and story role.** Uses M23–M28. Put existence, achievability and optimality into a single concrete experiment.

**Conceptual connection.** Parallel access attains the earliest detectable budget, while causal access can improve the available signal at that budget. Compare the two exact four-level scores with the qutrit scores to see the same advantage under a different basis promise.

**Source pointers.** [Exact qutrit scores](../science/qutrit-optimum.md), [four-level scores](../science/orthogonal-basis.md), and the [worked example](WATROUS_BRIDGE.md#a-qutrit-with-two-equal-eigenvalues).

### M30 — From first signal to reliable decisions

**Central question.** What can we conclude about an unknown-basis device from its first detectable query budget and its achievable signal size?

**Understanding target.** The first bias can be small. For the qutrit spectrum $`(1,1,e^{i\theta})`$ at small $`\theta`$, repeating the two-call readout costs order $`\theta^{-6}`$ calls at fixed confidence. Coherently accumulating phase before measuring gives a constant bias with order $`\theta^{-1}`$ calls. The converse changes one oracle slot at a time and bounds the total change by the sum of the per-call distances.

**Dependencies and story role.** Uses M12, M23 and M29. Integrate the charged experiment, the general first-detection theorem and the exact test comparison.

**Conceptual connection.** The dimension theorem determines when a signal first appears. The qutrit results show both the best signal at that onset and how a longer coherent experiment can turn it into a reliable decision.

**Source pointers.** Watrous §3.3.3, [dimension theorem](../science/query-threshold.md) and [fixed-confidence analysis](../science/qutrit-optimum.md#fixed-confidence-near-inversion-symmetry).
