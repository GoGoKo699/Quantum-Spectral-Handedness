# Learn spectral handedness

A device applies a unitary whose spectrum is known and whose eigenbasis is hidden. The task is to identify which way the eigenphases run. Each use applies the supplied channel, and the same hidden basis persists through the experiment.

Start with the [model](../science/model.md) for the promise and the query budget. The [Watrous bridge](WATROUS_BRIDGE.md) explains how to represent a call as a state, remove the unknown basis by averaging and read a sign through interference. It includes a qutrit example with an explicit spectrum.

The [30 milestones](MILESTONES.md) follow the argument from observable phase to exact query thresholds and the two-call comparison. The routes below connect the general threshold, the qutrit calculation, and the four-level comparison of basis promises.

| Scientific result | What to understand |
| --- | --- |
| [Exact query threshold](../science/query-threshold.md) | The first measurable phase difference is the imaginary part of a product with equal total spectral weight on both sides. A parallel circuit detects it as soon as it exists. |
| [Optimal qutrit tests](../science/qutrit-optimum.md) | Parallel and sequential strategies both detect the sign with two calls. Routing the second call coherently improves the score. For a small-angle family, composing many calls before reading the control gives an optimal fixed-confidence query law. |
| [Real-basis inversion](../science/orthogonal-basis.md) | Compare the complex and real Haar averages, identify the transpose contraction, and impose different normalization constraints for parallel and fixed-order tests. |

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. Read the sections identified in the bridge for channels, state discrimination, tensor symmetries and Haar averaging. [Author's chapter PDFs](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information)
