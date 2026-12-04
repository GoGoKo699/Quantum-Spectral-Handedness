# Quantum Spectral Handedness

**Can you tell whether a quantum device runs forward or in reverse when you know its spectrum but cannot calibrate its eigenbasis?** The answer depends on the first spectral phase combination that survives the global phase ambiguity of an ordinary channel.

The device implements either $`VUV^\dagger`$ or $`VU^\dagger V^\dagger`$ as a channel. The spectrum of $`U`$ is known up to a common phase. The basis $`V`$ is hidden and stays fixed across calls. Each run uses ordinary channel invocations and counts every outcome toward a binary decision.

## Two calls on a qutrit

Write $`t=\mathrm{Tr}(U)`$ for an $`SU(3)`$ representative. The optimal worst-case probabilities under equal priors appear below.

| Access | Optimal probability |
| --- | --- |
| One call | $`1/2`$ |
| Two parallel calls | $`1/2+\lvert\mathrm{Im}(t^3)\rvert(1/36+2/(9\sqrt{10}))`$ |
| Two fixed-order causal calls | $`1/2+\lvert\mathrm{Im}(t^3)\rvert/6`$ |

The attaining circuit uses two data qutrits, a reference qutrit and a control qubit. A known controlled swap routes the second invocation. One branch composes the device twice. The other uses the two-qutrit antisymmetric subspace and a register swap to form the inverse Choi ket, with the determinant supplying the matching global phase. A Pauli $`Y`$ measurement on the control reads the interference. Both branches pay for two ordinary invocations. For the projective spectrum $`(1,1,e^{-2\pi i/3})`$, the parallel score is about 75.5% and the causal score is about 93.3%.

## When the first advantage appears

In general, the first positive bias occurs when a product of characteristic coefficients first has a nonreal phase after balancing the weighted degrees. The [threshold theorem](science/query-threshold.md) gives a parallel circuit at that degree and rules out every causal tester below it. For odd $`d\ge3`$, the hardest distinct inverse spectra require exactly $`(d^2-1)/4`$ calls. The theorem gives the sharp even-dimensional values as well.

The threshold identifies a strictly positive advantage. For $`U=\mathrm{diag}(1,1,e^{i\theta})`$ with small positive $`\theta`$, two calls suffice for positive bias, while constant-confidence discrimination costs $`\Theta(1/\theta)`$ calls. The qutrit account gives both the powered circuit and the matching hybrid bound.

## An unknown real basis

For one four-level gate, the forward and inverse spectra coincide and remain indistinguishable under arbitrary complex basis changes. Restricting the unknown change of basis to real orthogonal matrices makes two calls sufficient. The [exact comparison](science/orthogonal-basis.md) gives two-call worst-case probabilities of 0.765319232262 in parallel and 0.854756228501 with fixed-order adaptive processing.

The paired [Quantum-Orientation-Test](https://github.com/GoGoKo699/Quantum-Orientation-Test) project uses the same real structure to test orientation through the Hodge decomposition.

## Read and reproduce

| Route | Content |
| --- | --- |
| [Model](science/model.md) | Promise, nuisance, scoring and main results |
| [Exact query threshold](science/query-threshold.md) | Balanced invariants, parallel witness and sharp dimension dependence |
| [Qutrit optima](science/qutrit-optimum.md) | Two-call circuit, parallel and causal converses, and fixed-confidence cost |
| [Real-basis inversion](science/orthogonal-basis.md) | Four-level comparison of calibrated, unknown real, and unknown complex bases |
| [Learning route](learning/README.md) | Watrous bridge and 30 milestones |
| [Related work](references/RELATED_WORK.md) | Primary sources and model differences |
| [Verification](verification/README.md) | Reproduction commands and finite scope |

```sh
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
