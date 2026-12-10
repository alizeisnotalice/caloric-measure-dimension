"""Exact constants for the arbitrary-support derivative sum and local flatness."""
from fractions import Fraction as F

assert 2*2**20*3**4 < 2**28
assert 2*5*(16*8**3)*3**4 < 2**28
assert 2**28*(2*4**3 + 4**4) < 2**37
assert F(17,7) < 4
assert 3*12*2*2**37 < 2**50
# h <= 1/10000. log 2 < 1; use exp(-t) <= 2^(-floor(t)).
assert F(10000,96)-F(1,2) > 60
assert 6*52*2**50 < 2**60
assert 2*3+2 < 9
print("unconditional localized derivative sum / (mass times logarithm) <= 2^50")
print("low-height-ratio curvature excess < 1/6 for h <= 1/10000")
print("a large-ratio contributing box has oscillation / supremum <= 9 exp(-K/2)")
