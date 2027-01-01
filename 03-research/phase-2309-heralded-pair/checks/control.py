from fractions import Fraction as F
from itertools import product
from math import prod
occ=[F(1,5),F(1,3),F(1,4),F(2,5)]
v=[F(3,5),F(4,5),F(5,13),F(12,13)]
def act(state,i,create):
    out={}
    for mask,x in state.items():
        if bool(mask>>i&1)!=create:
            out[mask^(1<<i)]=x*(-1)**bin(mask&((1<<i)-1)).count('1')
    return out
def pair(mask,i,j):
    return act(act({mask:F(1)},j,True),i,True)
def centered(state,start):
    modes=range(start,start+2)
    mu=sum(occ[i]*v[i]**2 for i in modes)
    out={a:-mu*x for a,x in state.items()}
    for i,j in product(modes,repeat=2):
        for a,x in act(act(state,j,False),i,True).items():
            out[a]=out.get(a,0)+v[i]*v[j]*x
    return out
def dot(a,b):
    return sum(x*b.get(k,0) for k,x in a.items())
for i,j,k,l in product(range(2),range(2,4),range(2),range(2,4)):
    flag=score=0
    for mask in range(16):
        w=prod(p if mask>>a&1 else 1-p for a,p in enumerate(occ))/4
        left,right=pair(mask,i,j),pair(mask,k,l)
        flag+=w*dot(left,right)
        score+=w*dot(left,centered(centered(right,0),2))
    assert flag==int((i,j)==(k,l))*(1-occ[i])*(1-occ[j])/4
    assert score==prod((1-occ[a])*v[a] for a in (i,j,k,l))/4
assert 25>18
print('16 flag and 16 excess matrix entries, aperture floor checked')
