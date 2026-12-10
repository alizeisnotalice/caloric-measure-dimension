"""Exact checks for a shorter refractory period and the true-exit exponent."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

with redirect_stdout(StringIO()):
    cell = run_path(str(Path(__file__).with_name("delayed-gate.py")))
d, L, v0, pi = (cell[k] for k in ("d", "L", "v0", "PI_LO"))
P, root = 2**26, 2**13
rho, theta = F(1, 2**384), F(1, 2**58)
q = 1 + theta
eps = F(64, P * root)
assert root**2 == P and P > L+1
assert v0*(1+eps)+(2+4*eps)/pi+2*d < 1
assert (1+eps)*4/(pi*v0)+1+eps+2*d/v0 < 2048
assert (1+eps)*(F(2,3)/(pi*16**3)+48*d**5/L**3)+eps < 1
extra = (13*L*eps*(1+2/v0) + eps*8/(3*pi*16)
         + (1+eps)*48*d**5/L**2 + 2*eps*P + 72*d*root)
train = cell["up"](cell["bound"] + extra + F(36,root))
assert train < -F(1,5)
assert 600**2 < P-1 and 1024**2 < P-1
gain = F(1,5)-2*eps*P-theta*(2**22+20)*P/2
assert gain > F(1,7)
assert 2*512*3*3 < P*root and F(2048*(2+1/d),P) < 2**45
# Row/column opening envelopes and the averaged strong norms.
assert 2*(3+F(512*4,2**18)) < 4096
assert 2**25 * (1+F(32,5)+1) < 2**30
alpha = (1/q-F(2,3))/(1-F(2,3))
assert 13-155*alpha < -120 and -255*alpha+31*(1-alpha) < -200
assert F(100,99)*(8+2) < 11
b = 2**768
assert b-3*(b//P+2) >= b//2
assert F(2**16,root) == 8 and 9*F(1,2**192) < F(1,2)
assert alpha > F(15,16) and 100*(1-alpha) < 7
assert alpha-4*(1-alpha) > F(11,16)
base = F(9,2**264)
assert 2**7*base/(1-base) < F(1,2**245)
errors = sum(F(1,2**k) for k in (120,200,245))
gamma = theta/(15*P)
assert theta/(14*q*P)-errors > gamma
power = F(1,2**38)
xi = power/1024
log2_hi = F(7,10)
assert sum(log2_hi**j / k for j,k in enumerate((1,1,2,6))) > 2
cost = 384*log2_hi*theta*(xi+power*(1-xi))
assert cost < F(99,100)*gamma
assert F(1,200) > F(1,256)
assert F(2**52*256,gamma) + F(2**14,xi) < 2**160
assert 5*(1+rho**2) < P
print("P =", P, "period entropy upper =", train)
print("renewal cycle power gain per theta >", F(1,7))
print("ancestor visit factor 9; corrected power loss at least", gamma)
print("dimension excess", power, "gain over 2^-51 =", power*2**51)
print("scale-cost / true power loss <", F(99,100))
print("mean deterministic selection cost < 2^160")
