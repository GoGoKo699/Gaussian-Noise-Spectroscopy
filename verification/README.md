# Finite checks

Use Python 3.10 or later and NumPy. From the repository root run

```bash
python3 verification/check.py
```

The expected result is

```text
19 matched-moment pairs, 20 compound-Poisson harmonics and 48 time registers passed.
Nine Ramsey lag estimates agree with explicit real Gaussian amplitudes.
```

Nineteen pairs of discrete spectra have matching low moments and exact Wasserstein gaps. At 20 lags the averaged coherence agrees with the truncated compound Poisson series, while the raw spectral coefficients would give a different result. The first cosine moment is checked for 48 time registers. The [mathematical argument](../science/result.md) supplies the general guarantee. These examples test finite identities and implementation assumptions.

[Overview](../README.md) · [Source code](check.py) · [Second part of the proof](../science/time-register.md)
