"""Exact budgets in the passage from stage powers to real exit balls."""
from fractions import Fraction as F

M = 384
rho = F(1, 2**M)
theta = F(1, 2**58)
gamma = theta / (256 * 2**32)
xi = eps = F(1, 2**51)
s = 2 + eps
assert 385 == 11 * 35
assert 385 * 4 * 8 * 2**32 < 2**52
loss = M * theta * (xi + eps)
assert loss == 3 * gamma / 8
assert loss < gamma / 2
assert xi < F(1, 2) and rho < F(1, 4)
assert gamma == F(1, 2**98)
assert 96 * xi < 1 and 96 * xi / 4 >= xi
assert 2**52 * 4 / gamma + 2**14 / xi < 2**153
print("stage power loss", gamma)
print("upper bound on scale cost relative to loss", loss / gamma)
print("Frostman exponent in one space dimension", s)
print("certified excess in every space dimension", eps)
