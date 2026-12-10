"""Directed budgets for the spacing-50 caloric screen. Exact bounds use Fraction."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
from runpy import run_path

folder = Path(__file__).resolve().parent
with redirect_stdout(StringIO()):
    rat = run_path(str(folder / "delayed-gate.py"))
    second = run_path(str(folder / "entropy-crosscheck.py"))
iv = second["iv"]
pi_lo, pi_hi = rat["PI_LO"], rat["PI_HI"]
ln2_hi = rat["LN2_HI"]
d = F(1, 2**18)
v0 = F(1, 2**18)
theta = F(1, 2**17)
q = 1 + theta
P, M, mean_cycle = 50, 48, 51
rho = F(1, 2**M)
extra = F(1, 360)
zeta_bound = F(17, 6)
assert (1+extra)*zeta_bound/(3*7**3) < extra
assert 2/(7*pi_lo) < F(1, 10)
assert (1+extra)*(1/pi_lo - F(1, 4) + 8*d**2/27)+extra < F(9, 100)
assert F(9, 100)*F(109, 100) < F(1, 8)
assert 1+extra+(2+4*extra)/pi_lo < 2
assert v0*(1+extra)+(2+4*extra)/pi_lo < 1
assert F(5, 2)+2*ln2_hi+8/pi_lo < 7
jmin = (1-3*50*d)/(7**3*3*pi_hi*(1+F(1,49)))
assert jmin > F(1, 100000)
assert 1+19*ln2_hi < 15 and rat["log_upper"](F(100000)) < 12

def upper_sum(panels, use_interval):
    def convert(x):
        return iv.mpf(x.numerator)/x.denominator if use_interval else x

    def upper_at(v):
        if use_interval:
            return second["entropy"](second["flux"](convert(v))).b
        return rat["bounds_at"](v)

    total = convert(F(0))
    count = 0
    for power in range(-18, 3):
        base = F(2)**power
        left = base
        left_bound = upper_at(left)
        for step in range(1, panels+1):
            right = min(F(7), base*(1+F(step,panels)))
            right_bound = upper_at(right)
            total += convert(right**2-left**2)*max(left_bound, right_bound)
            count += 1
            if right == 7:
                break
            left, left_bound = right, right_bound
    return total, count

near = 4*v0*(1+18*ln2_hi)
charges = 7*extra + 15*8*d + 4*(1+extra)*d + theta*(1024+6*mean_cycle)/2
rational_sum, count = upper_sum(512, False)
interval_sum, second_count = upper_sum(640, True)
gain = -(near + rational_sum + charges)
overhead = near+charges
second_gain = -(interval_sum + iv.mpf(overhead.numerator)/overhead.denominator)
print("rational panels", count, "cycle gain per theta >", rat["down"](gain))
print("independent interval panels", second_count, "gain lower estimate", second_gain)
cell_bound = F(149656482627, 10**12)
assert gain > cell_bound and second_gain.a > (iv.mpf(cell_bound.numerator)/cell_bound.denominator).b

hull = d*rho/(1-rho)
D = 2**28-1
assert d/rho*(1-rho/(1-rho)) > 4*D
assert 2*F(10,9)*(F(8,D**2)+F(2,D)) < F(5,D)
assert F(64*2,3)+32*hull < 43
assert 2*43*zeta_bound < 7**3
assert 1/pi_lo+16*d**2/pi_lo**3 < F(1,3)
assert F(1,4)+16*d/27 < 1
assert 2*(4/d) < 64**M and F(1,M)<F(1,8)
assert 4/d < 32**M
b = 2**(2*M)
assert b-3*(b//P+2) >= b//2 and (b//2)**4 > b**3
assert 65537**2*rho < F(1,4)
alpha = 3/q-2
boost = F(101,100)
assert max(5*M,100)*(1-alpha) < boost-1
point = F(5,mean_cycle*D)
compact = F(2048,P)*(2+1/d)*hull
assert F(1,2**32) < point < 1 and F(1,2**44) < compact < 1
z = boost*65537*rho
error = boost*(point+compact+z/(1-z))
assert error < F(607, 10**12)
gamma = F(1, 45912000)
assert cell_bound*theta/(mean_cycle*q) - F(607, 10**12) > gamma
assert M*theta*ln2_hi < 11655*gamma
assert 4096**2*rho < 1 and 2**16*rho < F(1,2)
assert 4*385*2 < 2**12 and 21*theta < 1 and 96 < 2**7 and 7*theta < 1
assert F(1,2**14)-F(2**14+1,256**4)-F(1,2**31) > F(1,2**15)
print("q-norm transfer error <", rat["up"](error))
print("true stage q-power loss >=", gamma)
print("dimension excess > 1/11655; Frostman mass in every dimension > 1/32768")
