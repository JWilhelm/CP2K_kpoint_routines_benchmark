"""Compare all text files that the same regtests wrote with two builds.
Usage: compare_outputs.py <work folder before> <work folder after>
Prints per file the largest relative difference of numbers (files with other text or > 1e-6 only)."""
import os, re, sys
from multiprocessing import Pool
A, B = sys.argv[1:3]
NUM = re.compile(r'[-+]?\d+\.\d*(?:[EeDd][-+]?\d+)?')
SKIP = re.compile(r'generated|Determinant|total size|alltoall|allgather|isendrecv|sendrecv|bcast|allreduce|sync|\d\d:\d\d:\d\d|2026-12|time|date|memory|PROCESS ID|started|ended|SPEED|MiB|\bGB\b|seconds|cp2k_|/tmp/|CPU|revision|flops|messages|bytes|DBCSR\||COUNTER|\bs$|MEMORY|performance|marketing|\*\*\*\*|MP_|wall', re.I)
TIMING = re.compile(r'^\s*-+\s*$|T I M I N G|^ SUBROUTINE')
def lines(p):
    try: t = open(p, errors='strict').read()
    except UnicodeDecodeError: return None
    t = re.split(r'DBCSR STATISTICS|MESSAGE PASSING|FFT_|T I M I N G|M E S S A G E|P E R F O R M', t)[0]
    t = re.sub(r'(?m)^( +\d+ \S.{13,18}?\d\.\d\dE[+-]\d\d +)\d+\.\d( )', r'\1\2', t)
    return [l for l in t.split('\n') if l.strip() and not SKIP.search(l)]
def comp(rel):
    a, b = os.path.join(A, rel), os.path.join(B, rel)
    if not os.path.exists(b): return rel, 'missing after', 0
    x, y = lines(a), lines(b)
    if x is None or y is None: return rel, 'binary', os.path.getsize(a) - os.path.getsize(b)
    if len(x) != len(y): return rel, 'lines', len(x) - len(y)
    worst, text, where = 0.0, 0, ''
    for l, m in zip(x, y):
        if l == m: continue
        u, v = ([float(s.replace('D', 'E').replace('d', 'e')) for s in NUM.findall(q)] for q in (l, m))
        if len(u) != len(v): text += 1; where = l; continue
        for p, q in zip(u, v):
            d = abs(p - q)/max(1.0, abs(p))
            if d > worst: worst, where = d, l + ' || ' + m
    return rel, 'text %d' % text if text else 'num', worst, where[:230]
rels = [os.path.relpath(os.path.join(d, f), A) for d, _, fs in os.walk(A, followlinks=True) for f in fs if not re.search(r'\.(wfn|kp|restart|inp|bak.*|cube|RESTART.*)$|error_summary', f)]
with Pool(6) as p: r = p.map(comp, rels, chunksize=8)
print('files', len(r)); kinds = {}
for x in r: kinds.setdefault(x[1].split()[0], []).append(x)
print({k: len(v) for k, v in kinds.items()})
big = [x for x in kinds.get('num', []) if x[2] > 1e-8]
print('relative difference above 1e-12, 1e-10, 1e-8, 1e-6:', [sum(x[2] > e for x in kinds.get('num', [])) for e in (1e-12, 1e-10, 1e-8, 1e-6)])
for x in sorted(big, key=lambda x: -x[2])[:45]: print(x)
for k in kinds:
    if k not in ('num', 'binary'): print(k); [print('  ', x) for x in kinds[k][:25]]
print('binary size differs:', [x[0] for x in kinds.get('binary', []) if x[2]][:20])
