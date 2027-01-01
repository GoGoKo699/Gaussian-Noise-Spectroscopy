# Learning guide

## Source bridge

[P. Szańkowski, G. Ramon, J. Krzywda, D. Kwiatkowski and Ł. Cywiński, Environmental noise spectroscopy with qubits subjected to dynamical decoupling, arXiv v1 (2017)](https://arxiv.org/pdf/1705.02262v1)

Read pages 4–5 on qubit dephasing, environmental noise and filtering. The field in this problem has unit variance, with positive and negative frequencies folded onto one probability law. Two signed windows isolate a single filtered covariance. A superposition of window labels turns all lags into a phase distribution.

The first 13 milestones develop the background needed to answer “What makes this a uniform sensing problem?” The last 17 connect the mechanism and its limits to the question “Which observation horizon reaches the sampling limit?”

## Background

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M01 · start | What does a noise realization supply? | A bounded coupling samples one trajectory of a real stochastic field for at most T time units. [Model](../science/result.md) |
| M02 · M01 | What information does stationarity preserve? | Two-time covariance depends on the lag between the observations. [Source](https://arxiv.org/pdf/1705.02262v1) |
| M03 · M02 | Why assume a centered Gaussian process? | A covariance function then fixes the complete finite-dimensional field law. [Source](https://arxiv.org/pdf/1705.02262v1) |
| M04 · M03 | What is the unknown spectrum? | Represent the covariance as a cosine integral of a probability law on the unit frequency band. [Model](../science/result.md) |
| M05 · M04 | Why allow point masses? | A single coherent spectral line and a continuous distribution are both admissible. [Model](../science/result.md) |
| M06 · M05 | How does a qubit register a field integral? | Opposite energies of two branches turn one exposure into a relative phase. [Source](https://arxiv.org/pdf/1705.02262v1) |
| M07 · M06 | What is the Gaussian coherence factor? | The characteristic function of a centered normal gives an exponential of minus half its variance. [Source](https://arxiv.org/pdf/1705.02262v1) |
| M08 · M07 | How do sign choices isolate a covariance? | Subtract logs for two windows with the same and opposite coupling signs. [Model](../science/result.md) |
| M09 · M08 | What determines the frequency weight of a window? | Integrating a sinusoid over a rectangle produces a sinc factor in each covariance argument. [Model](../science/result.md) |
| M10 · M09 | Why measure transport distance? | Moving a spectral line a short distance should incur a similarly small error. [Model](../science/result.md) |
| M11 · M10 | Which tests control this distance? | Use the dual class of unit Lipschitz functions after anchoring them at zero. [Model](../science/result.md) |
| M12 · M11 | Why count fresh realizations separately from time? | Longer access can resolve more structure without generating new independent field coefficients. [Model](../science/result.md) |
| M13 · M12 | What makes this a uniform sensing problem? | One scheme must work on the entire probability simplex of spectra against every allowed atomic or diffuse law. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M14 · M13 | What limits even complete access to a trajectory? | Two spectral lines with nearby weights reduce the task to estimating a small Gaussian variance difference. [Model](../science/result.md) |
| M15 · M14 | How can distinct spectra look almost identical? | Place alternating binomial masses on equally spaced frequencies so their low moments agree. [Check](../verification/README.md) |
| M16 · M15 | What is their exact transport gap? | Integrate the alternating partial sums over frequency intervals of width one over m. [Model](../science/result.md) |
| M17 · M16 | How is the covariance gap transferred to the receiver? | Differentiate a controlled measurement twice and bound the two commutator insertions. [Model](../science/result.md) |
| M18 · M17 | Why sum over frequencies before estimating magnitudes? | The covariance difference only appears after the signed frequency contributions combine. [Model](../science/result.md) |
| M19 · M18 | How does the number of trials enter? | Replace averaged trials one at a time, retaining all memory and future tests in the bound. [Model](../science/result.md) |
| M20 · M19 | What fixes the short-horizon resolution? | Balance exponential suppression of the covariance difference against the number and duration of observations. [Model](../science/result.md) |
| M21 · M20 | How are the experimental moments fitted? | Estimate clipped log coherences and solve a minimum residual problem over a positive spectral grid. [Model](../science/result.md) |
| M22 · M21 | How do short lags approximate arbitrary Lipschitz tests? | Use the scaled sine coordinate and an even polynomial with controlled cosine coefficients. [Model](../science/result.md) |
| M23 · M22 | Why does the degree stop growing? | Coefficient amplification eventually exceeds the precision supplied by independent measurement shots. [Model](../science/result.md) |
| M24 · M23 | How can one sample many lags coherently? | Control the exposed time window from one register prepared with sine amplitudes. [Proof](../science/time-register.md) |
| M25 · M24 | Which phase law reproduces every register coherence? | Expand the Gaussian exponential as a compound Poisson characteristic function. [Check](../verification/README.md) |
| M26 · M25 | Why choose the sine amplitudes? | The adjacent amplitude sum controls the mean angular blur after a Fourier measurement. [Proof](../science/time-register.md) |
| M27 · M26 | How accurately do empirical angles estimate the blurred law? | Integrate the mean absolute error of the empirical distribution on a cut circle. [Proof](../science/time-register.md) |
| M28 · M27 | Why is the inverse stable? | Small total jump intensity gives an absolutely convergent logarithm in the convolution algebra. [Proof](../science/time-register.md) |
| M29 · M28 | How is a finite physical fit obtained? | Enumerate quantized candidate spectra, truncate the Poisson tails and compare finite transport costs. [Proof](../science/time-register.md) |
| M30 · M29 | Which observation horizon reaches the sampling limit? | Combine the lower bounds and both observation protocols to recover the square-root time threshold. [Model](../science/result.md) |

[Overview](../README.md) · [Scientific context](../references/README.md)
