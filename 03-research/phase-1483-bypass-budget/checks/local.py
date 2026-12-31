from fractions import Fraction as F
from itertools import product,combinations
# e1,e2 gate endpoints. Code basis projects e1,e2 with cosines u,v.
# e3,e4 are unaffected, e5,e6 complete the diluted basis.
pairs=list(combinations(range(6),2))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def wedge(x,y):return [x[i]*y[j]-x[j]*y[i] for i,j in pairs]
def form(x,y):return dot(x,[y[5],-y[4],y[3],y[2],-y[1],y[0]])
E=[[F(i==j) for j in range(6)] for i in range(6)]
def mix(i,j,a,b):return [a*x+b*y for x,y in zip(E[i],E[j])]
# unnormalized Hadamard orbitals
basis=[mix(i,i+2,1,h) for i in range(2) for h in (1,-1)]+E[4:]
laws=[(F(11,20),F(3,20),F(3,20),F(3,20)),(F(1,2),F(1,2),0,0)]
for u,r,v,s in [(1,0,1,0),(F(3,5),F(4,5),F(5,13),F(12,13)),(0,1,1,0)]:
    code=[mix(0,4,u,r),mix(1,5,v,s),E[2],E[3]]
    proj=[wedge(x,y) for x,y in combinations(code,2)]
    total=F(0)
    for x,y in combinations(basis,2):
        w=wedge(x,y)
        vec=[]
        for i,j in product(range(2),repeat=2):
            z=[a*(-1)**((k==0 and l==1)+i*(0 in (k,l))+j*(1 in (k,l))) for a,(k,l) in zip(w,pairs)]
            vec.append([dot(row,z) for row in proj])
        d=4*abs(w[0]*w[pairs.index((2,3))])*u*v
        assert all(abs(form(a,b))==(d if i==j else 0) for i,a in enumerate(vec) for j,b in enumerate(vec))
        total+=d/dot(w,w)
    assert total==4*u*v
    print('area',u*v,'budgets',[str(total*max(0,2*max(p)-1)) for p in laws])

