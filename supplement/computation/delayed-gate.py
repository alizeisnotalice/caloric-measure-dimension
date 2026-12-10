"""Rational upper bound for the signed entropy of a delayed rear screen."""
from fractions import Fraction as Q
from functools import lru_cache

GRID = 10**12

def down(x):
    return Q(x.numerator*GRID//x.denominator, GRID)

def up(x):
    return -down(-x)

def atan_small(x):
    assert 0 <= x <= Q(1,2)
    lo = sum((-1)**n*x**(2*n+1)/(2*n+1) for n in range(16))
    return lo, lo+x**33/33

l5,u5 = atan_small(Q(1,5))
l239,u239 = atan_small(Q(1,239))
PI_LO,PI_HI = down(16*l5-4*u239),up(16*u5-4*l239)
assert 3 < PI_LO < PI_HI < Q(22,7)

def atan_bounds(x):
    if x > 1:
        lo,hi = atan_bounds(1/x)
        return PI_LO/2-hi,PI_HI/2-lo
    if x > Q(1,2):
        lo,hi = atan_small((1-x)/(1+x))
        return PI_LO/4-hi,PI_HI/4-lo
    return atan_small(x)

def log_unit(u):
    v = (u-1)/(u+1)
    assert 0 <= v <= Q(1,3)
    lo = 2*sum(v**(2*n+1)/(2*n+1) for n in range(12))
    return lo,lo+2*v**25/(25*(1-v*v))

LN2_LO,LN2_HI = log_unit(Q(2))

def log_upper(x):
    k=x.numerator.bit_length()-x.denominator.bit_length()
    u=x/(Q(2)**k)
    if u < 1:
        u *= 2
        k -= 1
    assert 1 <= u < 2
    return up(k*(LN2_HI if k>=0 else LN2_LO)+log_unit(u)[1])

def psi_upper(j):
    assert j>0
    return up((1+j)*log_upper(1+j)+j*log_upper(j))

@lru_cache(None)
def bounds_at(v):
    x=1/v
    al,ah=atan_bounds(x)
    lo,hi=down((x-ah)/PI_HI),up((x-al)/PI_LO)
    return max(psi_upper(lo),psi_upper(hi))

v0, L, d = Q(1,1024), 256, Q(1,2**32)
# Signed integral after the pulse. psi is convex, j(v^2) decreases in v.
middle=Q(0)
for power in range(-10,4):
    v=Q(2)**power
    for n in range(64):
        left,right=v*(1+Q(n,64)),v*(1+Q(n+1,64))
        middle+=(right**2-left**2)*max(bounds_at(left),bounds_at(right))
near=4*v0*(1+10*LN2_HI)
assert 24*d**4 < v0**6
j_min=Q(1,16)**3/(3*PI_HI*(1+Q(1,256)))
assert j_min-d/(2*v0)>Q(1,100000)
assert log_upper(Q(100000)) < 12 and log_upper(Q(2048)) < 8
perturb=L*13*(2*d+d/(2*v0))
# j(r)<=1/(3*pi*r^1.5), and (1+2j)log(1+2j)<=4j at r>=L.
tail=Q(8,3*16)/PI_LO
bound=up(near+middle+perturb+tail)
assert bound == -Q(224629669307,10**12) and bound < -Q(1,5)
print('rear displacement',d,'duration',L)
for name,val in [('near',near),('middle',middle),('separation error',perturb),('tail',tail),('total',bound)]:
    print(name,'upper bound',up(val))
print('signed stationary entropy integral strictly below -1/5')
