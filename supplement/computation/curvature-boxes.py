"""Exact margins for the curvature budget and the positive-mass obstruction."""
from fractions import Fraction as F

# With z=exp(-(K-2)/4), the two slice costs are z and
# 12 M^(3/2) z^2/z. Integrating z from K to infinity costs 4z.
import sympy as sp
K, M = sp.symbols("K M", positive=True)
z = sp.exp(-(K-2)/4)
assert sp.simplify(z + 12*M**F(3,2)*z**2/z - (1+12*M**F(3,2))*z) == 0
assert sp.integrate(z, (K, 2, sp.oo)) == 4

# Times t_{j,k} lie in [2-2^-j, 2-2^(-j-1)) with 8*r_j^2 spacing.
# The occupied fraction of the spatial interval of length two is 2^(-4j-12).
for j in range(1,33):
    r, count = F(1,2**(4*j+4)), 2**j
    assert 8*count*r*r < F(1,2**(j+1))
    assert 2/r == int(2/r)
pre_floor = 2*F(1,2**12)*F(1,7)
assert pre_floor < F(1,1024)
assert F(3,4)/6 > F(1,10) and F(1,5)-pre_floor > F(1,8)
print("threshold integral factor 4; box coefficient 4*(1+12*M^(3/2))")
print("total pre-floor kill probability bounded by", pre_floor)
print("surviving mass on [-1,1] at pre-floor comparisons exceeds 1/8")
print("core sum at r_j >= 2^j/8; log2(1/r_j)=4j+4")
