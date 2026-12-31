"""Integer coefficients in sixteenths. No simulation."""
from itertools import product, combinations
signs=(-1,1)
settings=list(product(range(2),signs))
tables=list(product(signs,repeat=4))

def check(z):
    w={(i,j):(-1)**(x*y)*s*t+z[2*x+y]
       for i,(x,s) in enumerate(settings) for j,(y,t) in enumerate(settings)}
    def basis(i):
        x,s=settings[i]
        return (1,s*(x==0),s*(x==1))
    for a,b in product(range(3),repeat=2):
        c=sum(v*basis(i)[a]*basis(j)[b] for (i,j),v in w.items())
        assert c==(4*(-1)**((a-1)*(b-1)) if a*b else 0)
    assert sum(map(abs,w.values()))==16
    local=max(sum(v*u[i]*r[j] for (i,j),v in w.items())
              for u,r in product(tables,repeat=2))
    return sum(v!=0 for v in w.values()),local

for z in product(signs,repeat=4):
    if sum(z)==0:
        assert check(z)==(8,16)
print('six balanced endpoint patterns: local 16/16')
for a,b in combinations(range(4),2):
    for s in signs:
        z=[0]*4
        z[a],z[b]=s,-s
        assert check(z)==(12,8)
print('twelve opposite endpoint pairs: local 8/16')
