"""Loose rational budgets for a locally regular one-dimensional exit measure."""
from fractions import Fraction as F
# Unit heat kernel bounds through three spatial derivatives and one time derivative.
assert 64*128*25 < 2**20
assert F(7,8)**4 > F(1,2) and F(3,4)**3 > F(1,4)
# Near annuli with initial outer radius 4R, derivative orders 0 and 1.
assert 2*4**2*2 + 4*4*8 < 2**10
# Far Taylor on annuli, plus the free and exterior smooth remainders.
assert (2**10+4*8*8*4+2) < 2**16
# Compact mollifier, smooth convolution of four uniform interval laws.
moll = 1+8**2+8+8**3
assert moll < 2**10
assert (2**16*2**20*20**2+1)*8*moll + 1 < 2**60
assert 2**20*7**3*4+1 < 2**60
assert 44*(2*21**2+4) < 2**18
assert 2**60*2**18*2*2 == 2**80
assert 12*13*2*2**80 < 2**90
assert 48*90*F(1,2) > 100
print("individual derivative-controlled box amplitude coefficient", 2**60)
print("budget / (exit mass times logarithm) <= 2^80 C/c")
print("regular patch exponent <= 7/3 - 1/(48 log(2^90 C/c))")
