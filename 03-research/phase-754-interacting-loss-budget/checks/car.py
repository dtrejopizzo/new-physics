from fractions import Fraction as F
from itertools import combinations
# Gaussian integer amplitudes, background denominator 10, endpoints 20.
def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u
def norm(w):
    return w[0]**2+w[1]**2
c=[(1,0),(0,1),(-1,0),(0,-1)]
psi={(i,4):(3*x,3*y) for i,(x,y) in enumerate(c)}
psi.update({(i,5):(4*x,-4*y) for i,(x,y) in enumerate(c)})
def add(d,k,w):
    x,y=d.get(k,(0,0))
    d[k]=(x+w[0],y+w[1])
def mass(state,S):
    return sum(norm(w) for k,w in state.items() if set(S)<=set(k))
assert mass(psi,())==100
for q in (F(1,100),F(1,3),F(4,5)):
    laws=[]
    for sign in (1,-1):
        u=[(1,0),(0,sign),(1,0),(0,sign),(0,0),(0,0)]
        state={}
        for k,w in psi.items():
            for i,z in enumerate(u):
                if i in k:continue
                add(state,tuple(sorted((*k,i))),mul(mul(z,w),((-1)**sum(t<i for t in k),0)))
        assert mass(state,())==400
        law=[]
        weighted=F(0)
        for m in range(4):
            total=0
            for S in combinations(range(6),m):
                f=q**m*(1-q)**(3-m)
                p=mass(state,S)
                b=4*mass(psi,S)
                D=sum(norm(u[i])*mass(psi,tuple(j for j in S if j!=i)) for i in S)
                total+=p-b
                assert p>=b
                if D:weighted+=f*F((p-b-D)**2,400*D)
                else:assert p==b
                law.append(f*p/400)
            assert total==400*(0,1,2,1)[m]
        assert weighted<=q*q/(1-q)
        assert sum(law)==1
        laws.append(law)
    fi=sum((a-b)**2/(2*(a+b)) for a,b in zip(*laws) if a+b)
    assert 0<fi<=4*q*q/(1-q)
    print(q,weighted,fi)
