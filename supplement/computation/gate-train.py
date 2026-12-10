"""Exact interaction budget for the true delayed-screen train at arbitrary length."""
from fractions import Fraction as F
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
with redirect_stdout(StringIO()):
    cell=run_path(str(Path(__file__).with_name('delayed-gate.py')))
d,L,v0,pi_lo=[cell[k] for k in ('d','L','v0','PI_LO')]
period,root=2**32,2**16
eps=F(64,period*root)
assert root**2==period and eps<1
assert v0*(1+eps)+(2+4*eps)/pi_lo+2*d<1
assert (1+eps)*4/(pi_lo*v0)+1+eps+2*d/v0<2048
assert (1+eps)*(F(2,3)/(pi_lo*16**3)+48*d**5/L**3)+eps<1
extra=13*L*eps*(1+2/v0)+eps*8/(3*pi_lo*16)+(1+eps)*48*d**5/L**2+2*eps*period+72*d*root
end=F(36,root)
total=cell['up'](cell['bound']+extra+end)
assert total < -F(1,5)
print('period',period,'uniform excess attempt density upper',eps)
print('extra per-period entropy cost upper',cell['up'](extra))
print('final tail cost per gate upper',end)
print('signed entropy upper per gate, arbitrary train length',total)
