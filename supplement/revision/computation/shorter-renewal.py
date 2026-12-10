"""Directed scalar and exact transfer checks for the spacing-26 binary screen."""

from fractions import Fraction as F
import sys

import mpmath
from mpmath import iv

iv.dps = 38
ONE = iv.mpf(1)
P = 26
MEAN = P + 1
D = F(1, 2**18)
d = ONE / 2**18
v_min = d
ZETA_UPPER = F(17, 6)
zeta_upper = iv.mpf(17) / 6
TAIL_TERMS = 12
PANELS = 512


def power_tail(r, upper):
    """Enclose the sum of (r+kP)^(-3/2) by partial sums and an integral."""
    partial = sum((r + k * P) ** (-iv.mpf(3) / 2)
                  for k in range(1, TAIL_TERMS + 1))
    cutoff = TAIL_TERMS if upper else TAIL_TERMS + 1
    return partial + 2 / (P * iv.sqrt(r + cutoff * P))


eta = (
    2 * power_tail(-ONE, True) / (3 * iv.pi)
    + 16 * d**2 / iv.pi**3
    * (ONE / (P - 1)**2 + ONE / (P * (P - 1)))
)
amplitude = ONE / (1 - eta)
assert amplitude.b < iv.mpf(101) / 100
assert (1 + amplitude * eta + 2 * amplitude / iv.pi).b < 2
assert (v_min * (1 + amplitude * eta) + 2 * amplitude / iv.pi).b < 1
assert (1 + amplitude * (ONE / iv.pi + 16 * d**2 / iv.pi**3)
        + amplitude * eta).b < 2

# For r >= P-1, the positive excess on the front is at most 3/2 times
# the rear flux, and the rear flux is less than 1/16.
assert (amplitude * (1 + 6 * d**2) / (1 - 3 * d)).b < iv.mpf(3) / 2
tail_rear = (
    amplitude * (1 + 6 * d**2) / (3 * iv.pi)
    * (ONE / 125 + 2 * ONE / (P * 5))
)
assert tail_rear.b < ONE / 16
assert (iv.mpf(3) / 2 * (1 + iv.mpf(3) / 32) - iv.ln(16)).b < 0

# A derivative bound for x log x on the intermediate flux range.
assert F(1, 384 * 125) > F(1, 100000)
assert (1 + 19 * iv.ln(2)).b < 15
assert (iv.ln(100000) - 1).b < 15


def psi(x):
    return (1 + x) * iv.ln(1 + x) + x * iv.ln(x)


def scalar_bounds(v):
    r = v**2
    u = ONE / v
    j = (u - iv.atan2(u, ONE)) / iv.pi
    low = j + (1 - ONE / P) * power_tail(r, False) / (3 * iv.pi)
    high = amplitude * (j + power_tail(r, True) / (3 * iv.pi))
    jitter_weight = max(iv.mpf(0), (-2 - iv.ln(j * (1 + j))).b)
    return max(psi(low).b, psi(high).b), jitter_weight


entropy_upper = iv.mpf(0)
jitter_weight_upper = iv.mpf(0)
panel_count = 0
for octave in range(-18, 3):
    base = iv.mpf(2)**octave
    left = base
    left_value, _ = scalar_bounds(left)
    for j in range(1, PANELS + 1):
        right = min(iv.mpf(5), base * (1 + iv.mpf(j) / PANELS))
        right_value, right_weight = scalar_bounds(right)
        age_length = right**2 - left**2
        entropy_upper += age_length * max(left_value, right_value)
        jitter_weight_upper += age_length * right_weight
        panel_count += 1
        left, left_value = right, right_value
        if right == 5:
            break

near_charge = 4 * v_min * (1 + 18 * iv.ln(2))
spatial_charge = 30 * amplitude * d / iv.sqrt(iv.pi)
jitter_charge = (
    zeta_upper * jitter_weight_upper / (2 * iv.pi * P**(iv.mpf(5) / 2))
)
signed_gain = -(entropy_upper + near_charge + spatial_charge + jitter_charge)
assert signed_gain.a > iv.mpf(205) / 1000

print("Python", sys.version.split()[0], "mpmath", mpmath.__version__)
print("directed panels", panel_count)
print("release density bound", amplitude)
print("proxy entropy upper bound", entropy_upper)
print("near-origin charge", near_charge)
print("point displacement charge", spatial_charge)
print("renewal jitter charge", jitter_charge)
print("signed gain enclosure", signed_gain)
print("uniform Palm gain > 205/1000")

# Exact transfer and reuse conditions. Irrational bounds are certified above
# or checked with the directed interval library before using Fractions.
pi_lower = F(3)
log2_upper = F(693147181, 10**9)
assert iv.pi.a > 3
assert iv.ln(2).b < iv.mpf(log2_upper.numerator) / log2_upper.denominator
assert F(2, 5 * pi_lower) < F(1, 7)
assert F(10, 3)**2 < 4 * pi_lower
assert F(7, 6) * (F(1, 2) + F(6, 5)) < 3
assert F(4, pi_lower) < F(6, 5)**2

# The six nearest source groups and exponentially damped remote groups.
assert 6 * F(3, 2) + F(8, 15) < 10
assert 2 * F(20, 3) * ZETA_UPPER < 125
assert 1 + F(4, MEAN) < 2
assert 1 + F(32, 5 * MEAN) < 2

M = 43
theta = F(5, 2**19)
q = 1 + theta
alpha = 3 / q - 2
rho = F(1, 2**M)
G = 2**(M - 18) - 1
hull = D * rho / (1 - rho)
boost = F(101, 100)
point = F(2, MEAN * G)
compact = F(2048, P) * (2 + 1 / D) * hull
first_edge = F(3, MEAN * 65537)
z = boost * 65537 * rho
assert G >= 4 and D / rho * (1 - rho / (1 - rho)) - D > G
assert 2 * (4 / D) < 64**M and F(1, M) < F(1, 8)
assert 4 / D < 32**M
b = 2**(2 * M)
assert b - 3 * (b // P + 2) >= b // 2 and (b // 2)**4 > b**3
assert 65537**2 * rho < F(1, 4) and 5 * (1 + rho**2) < P
assert F(1, 2**40) < point < 1 and F(1, 2**44) < compact < 1
assert F(1, 2**21) < first_edge
assert max(5*M, 100, 14 + 40, 32 + 44, 21) * (1 - alpha) < boost - 1
error = boost * (point + compact) + boost**2 * first_edge * z / (1 - z)
g = F(205, 1000) - theta * (1024 + 6 * MEAN) / 2
gamma = F(68171701, 10**15)
assert g * theta / (MEAN * q) - error > gamma
assert M * theta * log2_upper < 4170 * gamma
assert 4096**2 * rho < 1 and 2**16 * rho < F(1, 2)
assert 4 * 385 * 2 < 2**12 and 21 * theta < 1
assert 96 < 2**7 and 7 * theta < 1
assert F(1, 2**14) - F(2**14+1, 256**4) - F(1, 2**31) > F(1, 2**15)
print("exact transfer", "P", P, "M", M, "theta", theta,
      "gamma", gamma, "raw norm error", float(error))
print("verified excess > 1/4170; inherited marked mass > 2^-15")

# A second calculation uses rational Taylor series and integer square roots.
# In particular, neither its special functions nor its rounding use mpmath.
from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from math import isqrt
from pathlib import Path
from runpy import run_path

with redirect_stdout(StringIO()):
    elementary = run_path(str(Path(__file__).with_name("delayed-gate.py")))
down, up = elementary["down"], elementary["up"]
pi_lo, pi_hi = elementary["PI_LO"], elementary["PI_HI"]
grid = elementary["GRID"]


@lru_cache(maxsize=None)
def sqrt_bounds(x):
    lo = isqrt(x.numerator * grid**2 // x.denominator)
    return F(lo, grid), F(lo+1, grid)


def sum_bounds(r, upper):
    index = 0 if upper else 1
    subtotal = sum(1 / (t * sqrt_bounds(t)[index])
                   for t in (r + k*P for k in range(1,13)))
    end = r + P*(12 if upper else 13)
    total = subtotal + 2/(P*sqrt_bounds(end)[index])
    return up(total) if upper else down(total)


eta_hi = (2*sum_bounds(F(-1),True)/(3*pi_lo)
          + 16*D**2/pi_lo**3*(F(1,25**2) + F(1,26*25)))
cap = up(1/(1-eta_hi))


@lru_cache(maxsize=None)
def rational_panel_endpoint(v):
    a, b = elementary["atan_bounds"](1/v)
    jlo = down((1/v-b)/pi_hi)
    jhi = up((1/v-a)/pi_lo)
    slow, shigh = sum_bounds(v*v,False), sum_bounds(v*v,True)
    low0 = down(jlo + (1-F(1,P))*slow/(3*pi_hi))
    low1 = up(jhi + (1-F(1,P))*shigh/(3*pi_lo))
    high0 = down(jlo + slow/(3*pi_hi))
    high1 = up(cap*(jhi + shigh/(3*pi_lo)))
    bound = max(elementary["psi_upper"](x) for x in (low0, low1, high0, high1))
    drift = max(F(0), -2 + elementary["log_upper"](1/(jlo*(1+jlo))))
    return bound, drift


signed_upper = drift_upper = F(0)
panels_checked = 0
for octave in range(-18,3):
    base = F(2)**octave
    left = base
    left_cost, _ = rational_panel_endpoint(left)
    for i in range(1,513):
        right = min(F(5), base*(1+F(i,512)))
        right_cost, drift = rational_panel_endpoint(right)
        age = right**2-left**2
        signed_upper += age*max(left_cost,right_cost)
        drift_upper += age*drift
        panels_checked += 1
        left, left_cost = right, right_cost
        if right == 5:
            break
jitter = F(17,6)*drift_upper/(2*pi_lo*P**2*sqrt_bounds(F(P))[0])
origin_cost = 4*D*(1+18*elementary["LN2_HI"])
spatial_cost = 30*cap*D/sqrt_bounds(pi_lo)[0]
rational_gain = down(-(signed_upper+jitter+origin_cost+spatial_cost))
assert rational_gain > F(205,1000)
assert (7*F(1,6))*(rho + F(6,5)) < 3
assert 128-255*M == -10837 and (M-16)*elementary['LN2_LO'] > 1
print("Independent rational panels", panels_checked, "; signed gain >=", rational_gain)
print("Exact margin lower bound for 4170*gamma-43*theta*log(2) =", 4170*gamma-M*theta*log2_upper)
print("PASS")
