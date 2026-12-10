"""Integer budgets for a bounded obstacle-potential test in one space dimension."""
from fractions import Fraction as F
assert 128-42 > (128+20)/4
assert 20**2*3*4**3*2**20 < 2**42
assert (2*150+2)*(2*150**2+2) < 2**24
assert 2*2**24*2*2 <= 2**27
assert 2**42*3*12*2+2**50 < 2**52
assert 156*2*2**52 < 2**62
assert 48*62*F(1,2)>100
print("near-ball multiplicity < 2^24")
print("combined height and derivative budget <= 2^52 (1+D)")
print("local upper dimension <= 7/3 - 1/[48 log(2^62 (1+D))]")
