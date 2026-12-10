"""Directed budgets for the improved point-array coupling and first correction."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

# Recompute the two independent starting quadratures with all old assertions.
with redirect_stdout(StringIO()):
    older = run_path(str(Path(__file__).with_name("short-spacing.py")))
pi_lo = older["pi_lo"]
ln2_hi = older["ln2_hi"]
d = older["d"]
theta0 = older["theta"]
theta = F(7, 2**20)
q = 1 + theta
P, M, cycle = 50, 44, 51
rho = F(1, 2**M)
alpha = 3/q - 2
gain = older["cell_bound"] + (theta0-theta) * F(1024+6*cycle,2)
assert 0 < theta < theta0
G = 2**(M-18) - 1
assert d/rho*(1-rho/(1-rho))-d > G
assert 2/(7*pi_lo) < F(1,10)
assert F(28,9)**2 < 4*pi_lo
assert (F(6,5)**2)*pi_lo > 4
assert F(10,9)*(1 + F(6,5)) < 3

hull = d*rho/(1-rho)
assert F(128,3) + 32*hull < 43
assert 2*43*older["zeta_bound"] < 7**3
assert F(1,M) < F(1,8) and 2*(4/d) < 64**M and 4/d < 32**M
b = 2**(2*M)
assert b-3*(b//P+2) >= b//2 and (b//2)**4 > b**3
assert 65537**2*rho < F(1,4)
point = F(2,cycle*G)
compact = F(2048,P)*(2+1/d)*hull
first = F(3,cycle*65537)
assert F(1,2**40)<point<1 and F(1,2**44)<compact<1 and F(1,2**21)<first<1
boost = F(101,100)
assert max(5*M,100,14+40,32+44,21)*(1-alpha) < boost-1
z = boost*65537*rho
assert 0 < z < 1
error = boost*(point+compact) + boost**2*first*z/(1-z)
assert error < F(593,10**12)
gamma = F(1907983,10**14)
stage = gain*theta/(cycle*q) - error
assert stage > gamma
assert 10671*gamma > M*theta*ln2_hi
assert 4096**2*rho < 1 and 2**16*rho < F(1,2)
assert (M-16)/F(2) > 1 and 128-255*M == -11092
assert 4*385*2 < 2**12 and 21*theta < 1 and 7*theta < 1
mass = F(1,2**14)-F(2**14+1,256**4)-F(1,2**31)
assert mass > F(1,2**15)

def down(value, decimals=20):
    scale = 10**decimals
    return F(value.numerator*scale//value.denominator,scale)

def up(value, decimals=20):
    return -down(-value,decimals)

print("Spacing-50 rational and independent interval quadratures both replayed")
print("First-correction prefactor =",first,"; foreign-site G =",G)
print("Total interpolated error <=",up(error))
print("Stage loss >=",down(stage),">",gamma)
print("10671*gamma - 44*theta*log(2) >=",down(10671*gamma-M*theta*ln2_hi))
print("Dimension excess > 1/10671; actual retained mass > 1/32768; deadline 7")
print("PASS")
