# The shortest useful observation time for a general noise spectrum

**A finite observation window limits how well a quantum sensor can learn an arbitrary Gaussian noise spectrum.** Repeating a fixed-duration experiment helps only logarithmically, even with protected quantum memory.

Take N independent field realizations of duration T≥1. For L=log(eN), the optimal worst-case expected Wasserstein distance has order

```math
\max\!\left\{\frac1{\sqrt N},\min\!\left\{\frac1T,\frac{\log(e+L/T)}L\right\}\right\}.
```

The spectrum is any probability measure on frequencies from zero to one. One bounded sensor coupling samples the classical field. A time horizon of order √N reaches the statistical floor. The construction allows ideal control and an expensive finite classical search.

## How it works

Short experiments use pairs of Ramsey windows. Long experiments put the exposure time into superposition. A Fourier readout then samples a blurred compound Poisson distribution whose convolution logarithm recovers the spectral information.

## Read and reproduce

- [Model and main result](science/result.md)
- [Coherent time sampling and removal of phase distortion](science/time-register.md)
- [Learning guide and 30 milestones](learning/README.md) · [Scientific context](references/README.md)
- [Verification guide](verification/README.md) · [Reader map](llms.txt)

Run `python3 verification/check.py` from the repository root with Python 3.10 or later and NumPy.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
