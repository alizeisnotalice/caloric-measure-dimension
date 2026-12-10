"""Rational and independent interval budgets for the 66-bit scale separation."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

folder = Path(__file__).parent
with redirect_stdout(StringIO()):
    cell = run_path(str(folder/"delayed-gate.py"))
    other = run_path(str(folder/"entropy-crosscheck.py"))
pi, pi_hi, v0, L = (cell[k] for k in ("PI_LO","PI_HI","v0","L"))
P, M = 320, 66
theta, d, rho = F(1,2**21), F(1,2**18), F(1,2**M)
q, e = 1+theta, F(3,17*P)
j_min = F(1,16)**3/(3*pi_hi*(1+F(1,256)))
assert (1-3*(1+L)*d)*j_min > F(1,100000)
assert 24*d**4 < v0**6 and 1/pi + 16*d**2/pi**3 < F(1,3)
assert 1+e+(2+4*e)/pi < 2
assert v0*(1+e)+(2+4*e)/pi < 1
assert 1+e+(2+4*e)/(pi*v0) < 2048
assert 1+(1+e)/3+e < 2
relative = 13*(16*d + 24*d**5/v0**4)
tail = 48*d**5/L**2
interference = 20*e + 4*(1+e)/51
remainder = theta*(1024+12*P)/2
net = -(cell["near"]+cell["middle"]+cell["tail"]+relative+tail+interference)-remainder
assert net > F(2,15) and 2**5 < 3**4
iv = other["iv"]
def interval(x):
    return iv.mpf(x.numerator)/x.denominator
independent = -(other["near"]+other["middle"]+other["tail"] +
                interval(relative+tail+interference+remainder))
assert independent.a > interval(F(2,15)).b

alpha = 3/q-2
assert alpha>F(255,256)
hull = d*rho/(1-rho)
assert hull < F(1,2**83) and d/rho*(1-rho/(1-rho)) > 4*2**45
assert 22 < 32 and -40*alpha+13*(1-alpha) < -39
assert F(2048*(2+1/d),P) < 2**21
assert -62*alpha+31*(1-alpha) < -61
assert (64//2)**M > 4/d and F(1,M)<F(1,8)
b=2**(2*M)
assert b-3*(b//P+2) >= b//2 and (b//2)**4 > b**3
assert 4097*F(1,2**(M//2)) < F(1,2)
assert M*(alpha-4*(1-alpha))>64 and 100*(1-alpha)<1
chain = F(4097,2**64)
assert 2*chain/(1-chain) < F(1,2**49)
gamma = theta/(16*P)
assert theta/(15*q*P)-sum(F(1,2**k) for k in (39,61,49)) > gamma
exc, xi = F(1,240000), F(1,240000*1024)
assert M*F(7,10)*theta*(xi+exc*(1-xi)) < F(99,100)*gamma
assert F(2**52*256,gamma) + F(2**14,xi) < 2**160
assert 5*(1+rho**2) < P and F(M,8)>2
print("period 320; endpoint spacing 2^-18; spatial scale ratio 2^-66; q-1=2^-21")
print("rational lower bound for cycle power gain per theta",cell["down"](net))
print("independent 2240-panel enclosure of the gain lower estimate", independent)
print("true stage power loss >=", gamma)
print("all-scale deterministic submeasure exponent", 2+exc)
print("exceptional support dimension upper in 1+1", F(2,M))
