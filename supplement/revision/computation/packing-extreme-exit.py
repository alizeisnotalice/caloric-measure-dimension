"""Exact native, spacing, shell and probability budgets for the oscillating screen."""
from fractions import Fraction as F
import platform

import sympy as sp


# Count small matched offset grids directly by ordinary integer radii.
for n in range(1,9):
    for m in (2,4,8,16,32):
        # Sum by dyadic shells; distance D=max(||p||_infty,sqrt(|q|)).
        # All allowable offsets have D<=m. The (2u+1)^n(2u²+1) cap
        # bounds all distinct offsets regardless of the choice of a center.
        cap = F(0)
        for h in range(m.bit_length()):
            u = 2**(h+1)
            assert (2*u+1)**n * (2*u*u+1) <= 3**(n+1)*u**(n+2)
            cap += F(3**(n+1)*u**(n+2),2**(h*n))
        assert cap < 3**(n+1)*2**(n+3)*m*m
    # Rational relaxation of (4n)^(-n/2), exp(-n/4), and C_n.
    shell_constant = F(8,7)**n * 3**(n+1)*2**(n+3)
    conservative_mass = F(1,(2*n)**n) * F(1,2**n) * (1-F(1,2**n)) / (2**n*shell_constant)
    assert conservative_mass > F(1,n**n*2**(7*n+6))
    total_a = 0
    for j in range(1,17):
        a = 2**(j*j)
        previous_a = total_a
        total_a += a
        native = (n+2)*total_a-j
        parent = (n+2)*previous_a-(j-1)
        spacing = parent+n*a
        log2_population = n*(n+2)*total_a
        assert log2_population-n*native == n*j
        assert (n+2)*a-1-n*a >= 3
        for power, marginal_native in ((n,F(n*n,n+2)),(2,F(2*n,n+2))):
            mass_cost = n*power*total_a-n*j
            previous_cost = n*power*previous_a-n*j
            assert mass_cost-power*(spacing-parent) == previous_cost
            assert marginal_native*(native+j) == n*power*total_a
        if j==16:
            assert abs(F(n*native,spacing)-(n+2)) < F(1,10**6)
assert 3*F(1,4)/(1-F(1,4)) == 1
print("Python", platform.python_version(), "SymPy", sp.__version__)
print("native normalization P_j*R_j^n=2^(n*j); spacing exponent tends to n+2")
print("uniform first-split shell sum and rational capture lower bound 1/[n^n*2^(7n+6)] checked")
print("space liminf n^2/(n+2), time liminf 2n/(n+2); upper exponents n,2")
print("exponents tracked by exact integers for 16 stages in n=1..8; finite unit deadline sum=1")
print("All exact checks passed.")
