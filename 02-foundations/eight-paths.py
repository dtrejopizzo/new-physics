"""Independent integer amplitudes for one fixed encoder and two readout isometries."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from itertools import product
import json

lib=run_path(str(Path(__file__).with_name('shift-games.py')))
q,t,E,C,check,report=[lib[k] for k in ('q','t','early','c','check','report')]
S=10**12
z=json.loads(Path(__file__).with_suffix('.json').read_text())
check(len(z)==72 and all(len(row)==8 for row in z))
A=z[:8]
B=[z[8:40],z[40:]]
I=range(8)
def dot(a,b,sign=1):
    return (sum(x*r-sign*y*s for (x,y),(r,s) in zip(a,b)),
            sum(x*s+sign*y*r for (x,y),(r,s) in zip(a,b)))
def norm2(x):
    return x[0]**2+x[1]**2
for M in [A]+B:
    cols=list(zip(*M))
    for i in I:
        total=0
        for j in I:
            re,im=dot(cols[i],cols[j],-1)
            total+=abs(re-S*S*(i==j))+abs(im)
        check(total*10**10<S*S)
inputs=list(zip(*lib['data'][1][0]))
blank=F(sum(q*q-min(t[2*j:2*j+2]) for j in range(4)),8*q*q)
coh=diag=0
for i,f in enumerate(inputs):
    y=[dot(row,f) for row in A]
    j=i//2
    pair=j%2
    for r,bits in enumerate(product((0,1),repeat=2)):
        if bits[j//2]!=i%2:
            continue
        for row in B[pair][8*r:8*r+8]:
            coh+=norm2(dot(row,y))
            diag+=sum(norm2(a)*norm2(b) for a,b in zip(row,y))
def score(v):
    return blank+(v*coh+(1-v)*diag)/(8*q*q*S**4)
err=F('.000004001')
for v in map(F,['0','.643','.75','1']):
    report('fixed '+str(v),score(v)-err,score(v)+err)
target=(E[1]+C[1])/2
check(score(F('.643'))-err>target)
cut=F('.6324')
margin=min(score(F('.75'))-err-F('.000612')-cut,cut-target)
check(margin>F('.00077') and 2*6000000*margin**2>7)
# Common measurement from symmetric path tags.
n=8
x=F('.0185')
t0=(2*x+(n-2)*x*x)/(1+(n-1)*x*x)
alpha=n*x*x/(1+(n-1)*x*x)
gap=E[0]-C[1]
zeta=(t0-alpha*(C[1]-F('.5'))/gap)/(2-t0-alpha)
check(zeta>0)
low=(F('.5')+zeta)/(1+zeta)
check(low>F('.50461') and low>t0/(2-alpha))
report('necessary lower certificate',low)
print('PASS all-basis converse and feasible triple')
