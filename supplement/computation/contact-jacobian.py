"""Exact checks for the space-time contact determinant at unit diffusivity."""
from fractions import Fraction
from random import Random
import sympy as sp

rng = Random(351217)
for n in range(1, 7):
    for j in range(12):
        a = sp.Integer(1+j%3)
        mat = sp.Matrix(n, n, lambda i, k: rng.randrange(-4, 5))
        hess = a*sp.eye(n) if j == 0 else mat + mat.T
        grad, mixed = [sp.Matrix([rng.randrange(-4, 5) for _ in range(n)]) for _ in range(2)]
        vt = rng.randrange(-4, 5)
        top = sp.eye(n) - hess/a
        jac = top.row_join(-mixed/a).col_join(
            (grad.T*top/a).row_join(sp.Matrix([[1+vt/a-grad.dot(mixed)/a**2]])))
        assert jac.det() == (1+vt/a)*top.det()
        assert sp.trace(top)+1+vt/a == n+1-(sp.trace(hess)-vt)/a
gap = Fraction(2, 3)
assert (2-gap)/2 == gap
print("SymPy", sp.__version__, "seed 351217; 72 exact determinant and trace checks")
print("ambient gap", gap, "one-space upper bound", 3-gap)
