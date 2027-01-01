# Coherent time sampling and removal of phase distortion

[Overview](../README.md) · [Model and theorem](result.md) · [Coherent time sampling and removal of phase distortion](time-register.md) · [Sources](../references/README.md)

## Long horizons from one coherent time sample

For T≥L use M=floor(min(T,√N)) time levels and τ=1/4. Treat M≤1 by the trivial bound. Prepare amplitudes uⱼ=√(2/(M+1)) sin(π(j+1)/(M+1)), j=0,...,M−1. In the interval [j,j+τ] flip the sensor from |0⟩ to |1⟩ and back only on register label j. Every branch sees the same baseline and gains the relative phase Y_j from its own window. This uses M controlled windows with one sensor and ceil(log₂ M) persistent qubits within the shot. No simultaneous field samples, state-preparation oracle or inverse dynamics are needed.

Let ρ be the symmetric measure on the angle circle obtained from μ by assigning ±ω equal probability and multiplying by τ²w(ω), let a be its total mass and put

```math
P=e^{-a}\sum_{l\ge0}\frac{\rho^{*l}}{l!},
```

where ∗ means circular convolution and the zeroth power is a point mass at zero. Since the field is Gaussian, the averaged j,k coherence multiplier equals exp(K_(j−k)−V), exactly the (j−k)-th Fourier coefficient of P with unit lag spacing. Thus the register equals a mixture of ordinary phase states with angle law P. A covariant Fourier phase measurement yields a sample from P blurred by the density |Σ uⱼ exp(ijx)|²/(2π). A uniformly randomized offset of the discrete Fourier basis realizes this measurement. The first cosine moment of the blur is Σ uⱼ u_(j+1)=cos(π/(M+1)), so its mean circular distance from zero is O(1/M). Rounding measured angles to a grid of mesh O(1/M) preserves the order. One can equivalently implement a finite binned phase POVM by integrating each effect over its bin.

The empirical angle law from N shots has expected circular Wasserstein distance O(1/M+1/√N) from P. Indeed on a cut circle the integral of expected absolute empirical cumulative error is at most 2π/(2√N), and circular distance only shortens transport.

## Undoing the phase statistics

For a signed measure of total mass zero let ||·|| be its dual norm against unit Lipschitz functions on the circle. Convolution by a finite signed measure multiplies this norm by at most its total variation norm. Write U=P−δ₀. Its total variation norm is ≤2(1−exp(−a))≤2τ²<1. The absolutely convergent convolution logarithm

```math
\log P=\sum_{l\ge1}\frac{(-1)^{l+1}}l U^{*l}=\rho-a\delta_0.
```

follows by Fourier coefficients and uniqueness. Telescoping powers gives ||log P−log P'|| ≤ ||P−P'||/(1−2τ²) for two physical laws. To recover a Lipschitz test f of μ, subtract f(0), divide by τ²w, extend evenly from [−1,1] and continue constantly to ±π. The resulting test is uniformly Lipschitz up to an absolute factor and vanishes at zero. Consequently W₁(μ,μ') is at most a constant times W₁(P,P'). This also recovers the missing zero-frequency mass by normalization.

Fit the observed empirical measure by minimum circular Wasserstein distance over the physical family. The logarithm is used only on two candidate laws, never on the raw empirical distribution. For a finite implementation take spectra with M equal-weight atoms on a mesh 1/M. Rounding quantiles and positions costs O(1/M) on [0,1]. This costs O(1/M) on P as well since the weighted symmetric difference after subtracting its mass at zero is bounded by the original Wasserstein distance times a constant by testing Lipschitz functions. The convolution exponential is Lipschitz on this bounded total-variation ball by telescoping its powers. Enumerate the finite candidates, truncate each Poisson series with remaining mass ≤1/M placed at zero, and compare transport costs to O(1/M). The triangle inequality and inverse bound prove the result. The search may be exponential in M. No efficiency claim for it is needed for the shot and time laws.

[Reproduction and finite checks](../verification/README.md)
