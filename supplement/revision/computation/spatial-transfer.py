"""Replay the existing elliptic endpoint and check its rational parabolic shift."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys

root = Path(__file__).resolve().parents[2]
source = root / 'bishop-icm-harmonic-measure/paper/d3-2p02/threshold-law/lower.py'
digest = sha256(source.read_bytes()).hexdigest()
assert digest == 'c278794eb2530bcb3a07cb4c94b9e5dfc574441057a559a20462960dbf100654'
env = os.environ.copy()
env['OPENBLAS_NUM_THREADS'] = '1'
run = subprocess.run([sys.executable, '-B', str(source)], env=env,
                     check=True, capture_output=True, text=True)
rows = [line for line in run.stdout.splitlines() if line.startswith('certified excess ')]
assert len(rows) == 1
gain = Fraction(rows[0].split()[-1])
assert gain == Fraction(470563368716529947609,14575479157031742035000000)
decimal_floor = Fraction('0.000032284590')
assert gain > decimal_floor
print('source SHA-256', digest)
print('replayed elliptic excess', gain)
print('exact margin above outward decimal', gain-decimal_floor)
print('input status: prior continuum realization required for the numerical lower bound')
