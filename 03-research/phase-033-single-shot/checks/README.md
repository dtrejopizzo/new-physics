# Single-shot checks

Original deterministic checks for the [design](../DESIGN.md). Read the proofs first and compare each run with the [outputs](../experiments/).

Run with Python 3.9.6 as specified below. The independent scripts use only the standard library. No downloads, external executables, random seeds or data files. Relative paths in these notes refer to the phase.

1. [tails.py](tails.py) uses fixed point to check the third component at common Fourier zeros in [ST2](../TAILS.md). Run `python3 -I -S -B checks/tails.py` from the phase directory.
2. [visibility.py](visibility.py) uses the printed [phase 032 table](../../phase-032-three-packets/experiments/nine.txt), rational inversion, fixed-point quadrature, polynomial interval signs and integrated 20-bit controls in [SVC1](../CERTIFICATE.md), [SL2–4](../LOSS.md) and [SEV2](../TRIAL.md). Run `python3 -I -S -B checks/visibility.py` from the phase directory.
3. [free.py](free.py) checks the ideal window witness for [SF2a](../FREE.md). Run `python3 -I -S -B checks/free.py` from the phase directory.

## Independent finite-event audit

After the main proofs, this supplementary command from the project root checked the sign convention and the [additional control](../TRIAL.md) without reusing the polynomial sign algorithm. It uses binary64 Simpson integration in k, 1536 panels for each Fourier amplitude, 128 for each Fourier bin and 512 per spectral subinterval. The 124 inputs count coefficient triples before quotienting by scalar multiples. It uses the recorded mixed reference masses and the first eight slopes plus the printed ninth row. This is a finite regression test with no certified integration error. It is outside the three replay programs.

```sh
python3 -I -S -B - <<'PY'
from pathlib import Path
from math import pi, cos, sqrt, exp
from cmath import exp as cis
from itertools import product
ref=Path("03-research/phase-032-three-packets/experiments/nine.txt").read_text().splitlines()
reader=[[float(t) for t in r.split()] for r in ref[9:18]]
events=Path("03-research/phase-033-single-shot/experiments/visibility.txt").read_text().splitlines()
rate=.959*.2062859249+.041*.0026385088
print('closest deterministic rule',min((abs(d-rate),r) for r in product(range(2),repeat=9) for d in [sum(i*y[0] for i,y in zip(r,reader))]))
assert 2*exp(-240000*.0094**2)<2e-9
def sim(lo,hi,n):
    h=(hi-lo)/n
    for i in range(n+1):
        yield lo+i*h,h*(1 if i in (0,n) else 4 if i%2 else 2)/3
def sample(k):
    a=2*pi*k*k
    v=cos(pi*(k*k-1.05)/2)
    return [v,v*cis(1j*a),v*cis(-32j*k)]
def add(Q,v,z):
    for i in range(3):
        for j in range(3):
            Q[i][j]+=z*v[i].conjugate()*v[j]
def empty():
    return [[0j]*3 for j in range(3)]
def value(Q,x):
    return sum(x[i].conjugate()*x[j]*Q[i][j] for i in range(3) for j in range(3)).real
grid=[(k,w,sample(k)) for k,w in sim(sqrt(.05),sqrt(2.05),1536)]
G=empty()
for k,w,v in grid:add(G,v,w*2*k)
for tag,left,right in [('T',4,7),('X',-17,-12),('E',0,0)]:
    rule=next(z for z in events if z.startswith(tag+' 20-bit'))
    probs=[int(x)/2**20 for x in rule.split()[2:]]
    Q=empty()
    if tag=='E':
        for l,r in ((.05,.25),(.75,1.25),(1.75,2.05)):
            for k,w in sim(sqrt(l),sqrt(r),512):
                add(Q,sample(k),2*k*w)
    else:
        for t,y in sim(left,right,128):
            v=[0j]*3
            for k,w,f in grid:
                h=w*(sqrt(2*k)*cis(1j*t*k) if tag=='X' else 2*k*cis(-1j*t*k*k))
                for i in range(3):v[i]+=f[i]*h
            add(Q,v,y/(2*pi))
    mix=next(float(v.split()[-2]) for v in events if v.startswith(tag+' mass and gap'))
    err=0.
    states=0
    for x in product([0j,1+0j,-1+0j,1j,-1j],repeat=3):
        if not any(x):continue
        states+=1
        n=value(G,x)
        target=.959*mix+.041*value(Q,x)/n
        V=[n,abs(x[1])**2,(x[1]*x[0].conjugate()).real,(x[1]*x[0].conjugate()).imag,
           abs(x[2])**2,(x[2]*x[0].conjugate()).real,(x[2]*x[0].conjugate()).imag,
           (x[2]*x[1].conjugate()).real,(x[2]*x[1].conjugate()).imag]
        law=[sum(a*b for a,b in zip(V,row))/n for row in reader]
        assert min(law)>=-1e-9 and abs(sum(law)-1)<1e-9
        err=max(err,abs(sum(p*q for p,q in zip(probs,law))-target))
    print(tag,states,'error',err)
    assert err<5.25e-7
PY
```
