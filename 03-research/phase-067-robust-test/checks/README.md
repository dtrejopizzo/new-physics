# Checks

Read after the [design](../DESIGN.md). Analytic controls in the phase memo. No executable inputs.

## RDT4 · NUMERICAL

Python 3 standard library, binary64 complex arithmetic, no input files, randomness or units. Run the following block with python3 -I -S -B - in a clean directory. Enumerate independent occupancies and transition probabilities by Slater minors before Bernoulli loss. Check against the compressed determinant for each sign and setting. The 1e−13 tolerance is a regression threshold, not an interval proof. The radical bounds are analytic in the memo.

```python
from math import sqrt,prod
from itertools import combinations,permutations
def dot(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))
def cross(x,y):
    return [x[i]*y[j]-x[j]*y[i] for i,j in [(1,2),(2,0),(0,1)]]
def unit(x):
    return [a/sqrt(dot(x,x).real) for a in x]
def det2(M):
    return M[0][0]*M[1][1]-M[1][0]*M[0][1]
def detector(t):
    a=unit([1,(1-1.04*t)/(-.06*t),.2-.3*(1-1.04*t)/(-.06*t)])
    c=unit([-.2,.3,1])
    return [a,cross(c,a),c]
def compute(z,s,basis):
    K=[[.5+.3*s,0,z.conjugate()],[0,.5-.3*s,z],[z,z.conjugate(),.5]]
    values=[.5+x for x in [-sqrt(.215),0,sqrt(.215)]]
    modes=[]
    for v in values:
        rows=[[K[i][j]-v*(i==j) for j in range(3)] for i in range(3)]
        u=unit(cross(*rows[:2]))
        assert max(abs(sum(a*b for a,b in zip(row,u))) for row in rows)<1e-13
        modes.append(u)
    S=[[dot(b,u) for u in modes] for b in basis]
    p=0
    for k in (1,2,3):
        for I in combinations(range(3),k):
            prior=prod(v if i in I else 1-v for i,v in enumerate(values))
            for J in combinations(range(3),k):
                amp=0
                for L in permutations(I):
                    parity=sum(x>y for x,y in combinations(L,2))
                    amp+=(-1)**parity*prod(S[i][j] for i,j in zip(J,L))
                p+=prior*abs(amp)**2*.8*(0 in J)*(1-.8*(1 in J))
    M=[[sum(x[i].conjugate()*K[i][j]*y[j] for i in range(3) for j in range(3)) for y in basis[:2]] for x in basis[:2]]
    assert abs(p-(.8*M[0][0]-.64*det2(M)))<1e-13
    return p
t=(.05+sqrt(.05**2+4*1.13))/(2*1.13)
keep=.5+.24*(1+(sqrt(.4**2+4*.16**2)-.4)/2)
trial=.5+.24*(t+.8*.175/1.13)
print('keep, trial, gap',keep,trial,trial-keep)
for z in [.2+.15j,.2-.15j,-.2-.15j]:
    p,q=[compute(z,s,detector(t)) for s in (1,-1)]
    print(z,p,q,(1+p-q)/2)
    if z.real>0: assert abs((1+p-q)/2-trial)<1e-13
```

Observed on Python 3.9.6

```text
keep, trial, gap 0.7534699926793553 0.7608796847943724 0.007409692115017075
(0.2+0.15j) 0.6297163873634273 0.10795701777468222 0.7608796847943725
(0.2-0.15j) 0.6297163873634273 0.10795701777468222 0.7608796847943725
(-0.2-0.15j) 0.41760758399522935 0.03177741794630746 0.6929150830244609
```
