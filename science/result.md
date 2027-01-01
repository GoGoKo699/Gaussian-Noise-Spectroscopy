# The shortest useful observation time for a general noise spectrum

Each of N independent trials supplies a fresh real, centered, stationary Gaussian process ξ(t) over an interval of length T≥1. Its covariance is K(t)=∫ cos(ωt) μ(dω). The unknown one-sided spectral law μ is any probability measure on [0,1], including point masses. The normalization fixes the field variance. A probe couples through ξ(t) Z/2 with controllable on/off and sign. Allow arbitrary noise-independent controls, finite ancillas, measurements and quantum storage across trials. A lower bound will even allow any time-dependent controlled Hermitian coupling of norm at most 1/2 to the same scalar field. The controls can be dilated to coherent bounded coupling with feedback records, with arbitrary finite pulse schedules. Only one fresh field is accessed at a time.

The loss is the expected 1-Wasserstein distance between μ and an output classical probability law. Let L=log(eN). The minimax loss has order

```math
\max\!\left\{\frac1{\sqrt N},\min\!\left\{\frac1T,\frac{\log(e+L/T)}L\right\}\right\}.
```

At a fixed horizon even ideal coherent control leaves a log log N / log N resolution limit. At intermediate times resolution is set by 1/T. A coherent time register of order √N levels suffices to reach the sampling floor for T≥√N. This is a statistical resource statement. The estimator below is finite but can have expensive classical postprocessing. It assumes exact ideal control and independently restarted noise, with no sparsity or smooth density assumption.

## The universal lower bounds

First take the two laws with atoms at zero and one, and mass at one equal to 1/2±c/√N. A complete realization can be generated from three independent standard normals with amplitudes √(1−p),√p,√p multiplying 1,cos t,sin t. Even revealing the three scaled coefficients per trial leaves the two models at total variation distance bounded away from one by the Gaussian divergence formula and Pinsker's inequality for small fixed c. The Wasserstein difference is 2c/√N.

For the finite horizon obstruction put respective binomial weights binom(m,j)/2^(m−1) on even and odd grid indices j/m. Their Wasserstein distance is exactly 1/m. Indeed the alternating partial sums are signed binom(m−1,j)/2^(m−1), and in one dimension the distance is the integral of the absolute cumulative difference. By expanding (1−exp(it/m))^m their covariance gap on the observed interval is at most 2(T/(2m))^m.

Here covariance closeness constrains every allowed receiver. For either of these finite spectral laws write the random signal as a finite linear combination of sine and cosine functions with Gaussian coefficients, using the union of both frequency grids. Given a field path, dilate controls and records to unitary dynamics and a final effect. In the field-independent control picture differentiating its outcome probability twice in coefficient directions inserts two time-ordered commutators, one for each frequency function and each time order. The commutator norm on trace-class states is bounded by twice the coupling norm, hence by one. Interpolate the two Gaussian coefficient covariances linearly. Gaussian differentiation gives one half the sum of the coefficient covariance differences times the expected second derivatives. This identity follows by differentiating the Gaussian density and integrating by parts twice, with added variance tending to zero for singular covariances. Before taking absolute values, summing the coefficient differences against the two inserted frequency functions produces exactly ΔK(t−s). All other evolution factors at a fixed realization are shared. Thus a trial changes any event probability by at most T² sup|ΔK|/2. This remains true with an entangled memory input and arbitrary future tests. Replacing trials one at a time multiplies the bound by at most N.

Set m=ceil(20 max{T,L/log(e+L/T)}). Then m log(2m/T) dominates log(4NT²). For example with x=L/T and y=log(e+x), when x≥1, y≤2√x and e+x≤4x, hence log(40x/y)≥y/2. For x<1 the T term alone suffices. The two observation laws therefore have total variation distance at most 1/4. Selecting the nearer of two candidate spectra converts any accurate estimator into a test, so expected loss is at least a constant times 1/m.

## Short horizons from Ramsey windows

For T≤L take m=floor(cL/log(e+L/T)) with c>0 small, δ=min(1,T/(2m)) and τ=δ/2. Small N or m<1 cost only a constant. Use pairs of rectangular windows of length τ with starting times separated by jδ, 1≤j≤m. Call their field integrals Y₁,Y₂. A Ramsey X measurement after same-sign or opposite-sign windows has mean

```math
\exp[-V\mp K_j],\qquad K_j=\tau^2\int w(\omega)\cos(j\delta\omega)\,\mu(d\omega),
```

```math
w(\omega)=\mathrm{sinc}^2(\tau\omega/2),\qquad V=K_0.
```

Here sinc(x)=sin(x)/x with value one at zero. All means lie in [exp(−2τ²),1]. Split shots equally between the 2m settings. Clip empirical means to this interval and use log sums and differences to recover V and all Kⱼ. With failure probability at most N^(−2), Hoeffding and the Lipschitz log give uniform error O(√(mL/N)/τ²) in the weighted cosine moments. Output any probability law on [0,1] fitting these to the same order, e.g. minimize maximum residual on a mesh of spacing N^(−3). Moving the true measure to this mesh changes the moments by O((m+1)N^(−3)), so a finite linear program suffices.

For the stability estimate let f be 1-Lipschitz with f(0)=0. On x∈[0,1] substitute ω=2 arcsin(x sin(δ/2))/δ. The even extension of f(ω)/w(ω) to x∈[−1,1] has uniformly bounded norm and Lipschitz constant. An even polynomial of degree at most 2m approximates it to O(1/m). For completeness, compose with x=cos u and convolve on the circle with the normalized kernel [sin((m+1)u/2)/sin(u/2)]^4. The unnormalized integral is of order (m+1)^3 by the bounds O(min(m+1,1/|u|)^4) and the central arc lower bound. Its normalized first absolute moment is O(1/m), proving the estimate. Even cosine harmonics alone remain. The Chebyshev recurrence bounds the sum of absolute monomial coefficients by C^m since each Fourier coefficient is bounded. Replace x² by (1−cos(δω))/(2 sin²(δ/2)). Expanding powers of cosine into harmonics now costs at most (C'/δ)^(2m) in absolute coefficient sum. Thus moment error α implies Wasserstein error O(1/m)+α(C'/δ)^(2m) by Lipschitz duality. Since log(C'/δ)=O(log(e+L/T)), small fixed c makes the second term O(1/m). This establishes the short-horizon upper bound.

## A pair of spectra with matching moments

Compare equal masses at 0 and 1 with a unit atom at 1/2. Their total mass and first moment agree but their transport distance is 1/2. The covariance gap at time t is (1+cos t)/2−cos(t/2), of order t² near zero. Increasing the number of alternating grid points generalizes this cancellation.

Continue with [coherent time sampling and removal of phase distortion](time-register.md).

[Overview](../README.md) · [Model and theorem](result.md) · [Coherent time sampling and removal of phase distortion](time-register.md) · [Sources](../references/README.md)
