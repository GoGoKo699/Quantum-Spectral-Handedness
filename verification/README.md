# Verification

From the repository root, use Python 3.10 or later.

```sh
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

| Check | What it reproduces |
| --- | --- |
| [Query threshold](check_threshold.py) | Exact enumeration of the first nonreal sparse witness in dimensions 3 through 23, numerical unit-circle roots, and exact pair-compatibility comparisons on small coefficient supports |
| [Qutrit optima](check_qutrit.py) | Antisymmetric encoding, spectral invariants, two-copy blocks, exact causal normalization and compression, supporting tangent, and the powered near-inverse example |
| [Real-basis numerical bounds](verify_orthogonal_handedness.py) | Exact Haar coefficients, reduced skew blocks, and rational lower and upper bounds for both two-call regimes |
| [Real-basis algebraic optimum](verify_adaptive_root.py) | Isolates the adaptive polynomial root and verifies the positivity and supporting normal derivative of the optimal tester |

Run each script directly to inspect one calculation. The threshold verifier reports the number of phase-support cases tested, and the qutrit verifier reports the exact tensor and symbolic checks it completed. These checks exercise finite instances and the algebra used in the proofs. The [threshold theorem](../science/query-threshold.md) and the [qutrit derivation](../science/qutrit-optimum.md) supply the quantifiers over all admissible dimensions and spectra. The [real-basis proof](../science/orthogonal-basis.md) derives the four-block reduction and optimality for the specified four-level gate.
