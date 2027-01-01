"""Finite checks for Gaussian Noise Spectroscopy. Run with assertions enabled."""

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

import math
import numpy as np
from fractions import Fraction as F
for m in range(2, 21):
    s = [F((-1) ** j * math.comb(m, j), 2 ** (m - 1)) for j in range(m + 1)]
    assert sum(s) == 0 and sum(map(abs, s)) == 2
    assert sum((abs(sum(s[:j + 1])) for j in range(m))) == 1
    for k in range(m):
        assert sum((p * j ** k for j, p in enumerate(s))) == 0
tau = 0.25
freq = np.array([0.0, 0.33, 0.73])
p = np.array([0.1, 0.27, 0.63])
mass = p * tau ** 2 * np.sinc(tau * freq / (2 * np.pi)) ** 2
a = mass.sum()
for j in range(20):
    cov = mass @ np.cos(j * freq)
    vis = math.exp(cov - a)
    law = sum((math.exp(-a) * a ** k / math.factorial(k) * (cov / a) ** k for k in range(13)))
    assert abs(vis - law) < 1e-13
    if j == 1:
        assert abs(vis - cov / a) > 0.01
for M in range(2, 50):
    v = np.sqrt(2 / (M + 1)) * np.sin(np.pi * np.arange(1, M + 1) / (M + 1))
    assert abs(v @ v - 1) < 1e-12
    assert abs(v[1:] @ v[:-1] - math.cos(math.pi / (M + 1))) < 1e-12
print('19 matched-moment pairs, 20 compound-Poisson harmonics and 48 time registers passed.')

# In a direct Ramsey experiment two disjoint windows sample the
# finite-rank Gaussian field through its sine and cosine coefficients.
for j in range(1,10):
    def row(t):
        x=freq*tau/2
        y=tau*np.sinc(x/np.pi)*np.sqrt(p)
        phase=freq*(t+tau/2)
        return np.r_[y*np.cos(phase),y*np.sin(phase)]
    u,v=row(0.),row(j)
    plus=math.exp(-np.dot(u+v,u+v)/2)
    minus=math.exp(-np.dot(u-v,u-v)/2)
    moment=(math.log(minus)-math.log(plus))/2
    assert abs(moment-mass@np.cos(j*freq))<1e-13
    if j==1:assert abs(moment+mass@np.cos(j*freq))>.01
print("Nine Ramsey lag estimates agree with explicit real Gaussian amplitudes.")
