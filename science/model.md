# The forward-or-inverse promise

The spectrum of a unitary can be calibrated independently of the frame in which a device acts. This experiment asks whether that spectral information suffices to decide the direction of the supplied dynamics. A single call measures an averaged channel when the basis is hidden. With a stable basis, several calls can compare different spectral phases coherently.

## Oracle and score

Fix the eigenvalues of a unitary $`U\in U(d)`$, known as an unordered multiset up to a common phase. The two hypotheses supply the channels

```math
\mathcal{U}_{s,V}(X)=VU^sV^\dagger X VU^{-s}V^\dagger,
\qquad s\in\{+1,-1\}.
```

The experimenter knows the labelled alternatives and has a stable laboratory basis. The nuisance $`V\in U(d)`$ is arbitrary, unknown, and fixed for every call. Every invocation applies the supplied channel on one $`d`$-level signal register. Known controls and local ancillary systems are allowed. The experimenter has no supplied controlled version of the channel, extra inverse access, or coherent bypass of an invocation. Known controls may route registers through an ordinary invocation. Each invocation is charged, including invocations on different registers in parallel.

The hypotheses have equal prior probabilities. Every run produces a guess, including runs with no informative outcome. We maximize the worst-case equal-prior probability of a correct guess over $`V`$, and call its excess above $`1/2`$ the **bias**. This value also holds if the eigenbasis can differ under the two hypotheses. An upper bound follows by Haar averaging each hypothesis. A tester attaining the Haar average becomes basis independent by averaging over a laboratory change of basis. The explicit protocols below already have basis-independent scores.

Parallel testers prepare a joint probe, make all their invocations, then measure. Fixed-order causal testers may process outputs coherently or classically between successive invocations. The lower bound on the first positive bias permits all such causal processing. The analytic qutrit probabilities refer to the indicated arrangement of two calls.

## When a decision is possible

The forward and inverse promises describe the same channels up to basis changes exactly when the unordered eigenvalues of $`U^\dagger`$ are a common phase times those of $`U`$. In that case the Haar-averaged channels agree at every query count and the minimax bias is zero. In dimension two every spectrum has this symmetry.

For distinct orbits, the first positive bias is the first degree at which a phase-balanced product of spectral coefficients is nonreal. The degree counts ordinary calls. The theorem gives an explicit parallel witness at that degree and a converse for all causal testers at smaller degrees.

| Dimension $`d`$ | Maximum first-positive query count over distinct inverse orbits |
| --- | ---: |
| Odd $`d\ge3`$ | $`(d^2-1)/4`$ |
| $`d\equiv0\pmod 4`$, $`d\ge4`$ | $`d^2/4-1`$ |
| $`d\equiv2\pmod 4`$, $`d\ge6`$ | $`d^2/4-4`$ |

At $`d=3`$, two calls reach that threshold for every distinct pair, and the fixed-order causal optimum strictly exceeds the parallel optimum. The [qutrit proof](qutrit-optimum.md) also studies the fixed-confidence cost as the two promises approach each other.

## Restricting the basis group

The same scoring and access rules apply when the conjugating basis is calibrated or is restricted to a fixed, unknown real orthogonal matrix. The basis group changes which tensor contractions survive averaging. For the [four-level real-basis example](orthogonal-basis.md), the eigenvalue multiset is invariant under inversion. The arbitrary complex basis model therefore gives chance success at every budget. The real orthogonal model retains an additional transpose contraction and separates the two signs with two ordinary calls. The calibrated model resolves the sign with one call.

| Question | Scientific account |
| --- | --- |
| What is the first spectral invariant that can be measured? | [Exact query threshold](query-threshold.md) |
| How does the two-call circuit work, and what is its optimal score? | [Qutrit optima](qutrit-optimum.md) |
| When does a fixed unknown real basis change the outcome? | [Four-level real-basis inversion](orthogonal-basis.md) |
| Which parts use established theory? | [Related work](../references/RELATED_WORK.md) |
| How can the finite calculations be reproduced? | [Verification](../verification/README.md) |
