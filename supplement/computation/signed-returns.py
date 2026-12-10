"""Two enclosures for the signed two-label return estimate at spacing 101."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

folder = Path(__file__).parent
with redirect_stdout(StringIO()):
    rat = run_path(str(folder/"delayed-gate.py"))
    other = run_path(str(folder/"entropy-crosscheck.py"))
iv = other["iv"]
pi_lower, v0 = rat["PI_LO"], rat["v0"]
d, theta, p, wait, cutoff = F(1, 2**18), F(1, 2**21), 101, 4, 100
q, e = 1+theta, F(1, 990)
# zeta(3/2) <= 1+2^(-3/2)+integral_2^infty x^(-3/2) dx.
assert F(1, 8) < F(3, 8)**2 and 2 < F(10, 7)**2
assert 1+F(3, 8)+F(10, 7) < F(17, 6)
zeta = F(17, 6)
assert (1+e)*zeta/(3*1000) < e
assert F(256*2,3)+128*F(1, 2**83) < 171
assert 2*171*zeta < 1000
assert 2/(10*pi_lower) < F(1, 15)
assert 2*F(15, 14)*10 < 22
assert F(1, 4) + 16*d/27 < 1
side = (1+e)*(1/pi_lower - F(1,4) + 8*d*d/27)+e
assert side < F(9, 100) and side*(1+side) < F(1, 8)
# euler^2 < 8 by geometric domination of the exp(2) series after index 4.
assert 1+2+2+F(4,3)+F(2,3) + F(4,15)/(1-F(1,3)) < 8
assert v0*(1+e)+(2+4*e)/pi_lower < 1
assert 1+e+(2+4*e)/(pi_lower*v0) < 2048
assert 1+e+(2+4*e)/pi_lower < 2
assert (1-3*(1+cutoff)*d)*F(1,10)**3/(3*rat["PI_HI"]*(1+F(1,100))) > F(1,100000)
assert 24*d**4 < v0**6
assert 1/pi_lower+16*d*d/pi_lower**3 < F(1,3)
relative = 13*(10*d + 24*d**5/v0**4)
cost = relative + 18*e + 4*(1+e)*d + theta*(1024+6*(p+wait))/2

def upper_sum(panels, interval=False):
    result = iv.mpf(0) if interval else F(0)
    count = 0
    convert = (lambda v: iv.mpf(v.numerator)/v.denominator) if interval else (lambda v:v)
    def value(v):
        if interval:
            return other["entropy"](other["flux"](convert(v))).b
        return rat["bounds_at"](v)
    for octave in range(-10,4):
        base = F(2)**octave
        left = base
        previous = value(left)
        for j in range(1, panels+1):
            right = min(F(10), base*(1+F(j,panels)))
            current = value(right)
            result += convert(right**2-left**2)*max(previous,current)
            count += 1
            if right == 10:
                break
            left, previous = right,current
    return result, count

middle, count = upper_sum(64)
imiddle, icount = upper_sum(160, True)
net = -(rat["near"]+middle+cost)
inet = -(other["near"]+imiddle+iv.mpf(cost.numerator)/cost.denominator)
print("rational panels", count, "lower cycle gain per theta", rat["down"](net))
print("separate interval panels", icount, "lower gain enclosure", inet)

gamma = theta/560
alpha = 3/q-2
assert net > F(19,100) and inet.a > (iv.mpf(19)/100).b
assert F(2048*(2+1/d),p) < 2**23
assert -60*alpha + 32*(1-alpha) < -59
assert F(19,100)*theta/((p+wait)*q) - sum(F(1,2**k) for k in (39,59,47)) > gamma
assert 2**132 - 3*(2**132//p + 2) >= 2**131
exc = F(1,26000)
xi = exc/1024
assert 66*F(25,36)*theta*(exc*(1-xi)+xi) < F(99,100)*gamma
assert 2**52*256/gamma + 2**14/xi < 2**160
print("pure cycle gain per theta > 19/100")
print("true stage power loss >=",gamma)
print("all-scale Frostman exponent at the deterministic pole",2+exc)
