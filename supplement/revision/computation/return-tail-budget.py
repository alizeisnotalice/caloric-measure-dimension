"""Directed rational margins for the true hierarchy with refractory period 320."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

with redirect_stdout(StringIO()):
    cell = run_path(str(Path(__file__).with_name("delayed-gate.py")))
pi, d, v0, L = (cell[k] for k in ("PI_LO", "d", "v0", "L"))
P = 320
root_lo = 17
assert root_lo**2 < P-1 and P-1 >= L
theta, rho = F(1,2**58), F(1,2**384)
q = 1+theta
# Two outer rays plus the two ends of the short pocket.
assert 1/pi+16*d**2/pi**3 < F(1,3)
assert (F(P,P-1))**3 < F(9,4)
e = F(3,P*root_lo)
assert v0*(1+e)+(2+4*e)/pi < 1
assert 1 + (2+4*e)/(pi*v0) + e < 2048
assert 1 + (1+e)/3 + e < 2
# The two sums here have identical units: signed entropy per typical cycle.
old = (1+e)*F(2,3*root_lo)
entropy = cell["bound"] + 48*d**5/L**2 + 20*e + 2*old
gain = -entropy-theta*P*(2**22+20)/2
assert gain > F(2,15)
# Static hit of one's own release position after closure.
assert 2/(pi*root_lo) < F(1,20)
# Earlier compact-group openings: 2*512*sum(kP-1)^(-3/2).
assert F(2*512*3,P*root_lo)*F(3,2) < 1
assert F(2048*(2+1/d),P) < 2**45
assert 2*(3+512*(4+1)) < 8192
# For the point strong bound a direct cycle integration gives <4096.
assert 2*(3+F(512*6,16)) < 4096 and 16**4 < (P-1)**3
assert F(20,19)*(8+2)*2 < 22
alpha = 3/q-2
assert 13-155*alpha < -120 and -255*alpha+31*(1-alpha) < -200
b = 2**768
assert b-3*(b//P+2) >= b//2
assert 2**16 < 4096*root_lo and 4097*F(1,2**192) < F(1,2)
assert 100*(1-alpha)<7 and alpha-4*(1-alpha)>F(27,32)
chain = 4097*F(1,2**324)
assert 2**7*chain/(1-chain) < F(1,2**300)
gamma = theta/(16*P)
errors = sum(F(1,2**j) for j in (120,200,300))
assert theta/(15*P*q)-errors > gamma
exc = F(1,1_400_000)
xi = exc/1024
assert 384*F(7,10)*theta*(xi+exc*(1-xi)) < F(99,100)*gamma
assert F(2**52*256,gamma) + F(2**14,xi) < 2**160
assert 5*(1+rho**2) < P
print("P =", P, "summed long-return density < (1/3) r^(-3/2)")
print("expected signed entropy per cycle <=", cell["up"](entropy))
print("mean power gain per theta >=", F(2,15))
print("true stage power loss >=", gamma)
print("deterministic finite-exit Frostman exponent =", 2+exc)
print("selection cost < 2^160; capture by six > 2^-14")
