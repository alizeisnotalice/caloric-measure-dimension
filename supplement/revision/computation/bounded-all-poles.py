"""Exact strip-crossing and polar-exception margins for the bounded screen."""
from fractions import Fraction

p = Fraction(1, 2**13)
spatial_escape = Fraction(8*14*4, 4096**2)
assert spatial_escape < Fraction(1, 2**15)
assert p-spatial_escape > Fraction(1, 2**14)
# 0 < W <= 1 gives 14 (W/16)^2/W <= 14/16^2.
assert Fraction(14, 16**2) < 1
rho = Fraction(1, 2**66)
assert 5*(1+rho**2) < 101
assert Fraction(2, 66) < 1
assert Fraction(1, 2**18)/(1-rho) < Fraction(1, 2)
print("conditional probability of leaving a spatial strip during the test <=", spatial_escape)
print("success probability before next spatial midplane >=", p-spatial_escape)
print("success probability per complete time strip >=", p)
print("planar irregular-set dimension <=", Fraction(2, 66))
