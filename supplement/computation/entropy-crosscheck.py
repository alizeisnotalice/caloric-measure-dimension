"""Independent outward interval enclosure of the separated two-screen entropy."""
from mpmath import iv

iv.dps = 40
one = iv.mpf(1)
zero = iv.mpf(0)
d = one / 2**32
v0 = one / 1024
tail_start = 16
panels = 160


def flux(v):
    x = one / v
    return (x - iv.atan2(x, one)) / iv.pi


def entropy(j):
    return (one+j)*iv.ln(one+j) + j*iv.ln(j)


# Convexity of the labelled entropy and monotonicity of flux in v.
middle = zero
for octave in range(-10, 4):
    base = iv.mpf(2)**octave
    left = base
    previous = entropy(flux(left))
    for i in range(1, panels + 1):
        right = base * (one + iv.mpf(i)/panels)
        current = entropy(flux(right))
        upper = max(previous.b, current.b)
        middle += (right**2 - left**2) * upper
        left, previous = right, current

near = 4*v0*(one-iv.ln(v0))
spatial = 13*tail_start**2*(2*d + d/(2*v0))
tail = 8/(3*iv.pi*tail_start)
total = near + middle + spatial + tail
assert total.b < -iv.mpf(23)/100
print("interval precision (decimal places)", iv.dps)
print("subintervals", 14*panels)
print("enclosure of the independent upper sum", total)
print("signed single-cell integral < -23/100")
