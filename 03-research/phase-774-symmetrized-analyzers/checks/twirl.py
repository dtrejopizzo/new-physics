from fractions import Fraction as F
from math import isqrt
def root(x):
    D=10**12
    return F(isqrt(x.numerator*D**2//x.denominator)+1,D)
from itertools import permutations,product
group=[]
for p in permutations(range(3)):
    sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for s in product((-1,1),repeat=3):
        if sign*s[0]*s[1]*s[2]==1:group.append((p,s))
assert len(group)==24
for i,j,k,l in product(range(3),repeat=4):
    assert sum(s[i]*s[j] for p,s in group if p[i]==k and p[j]==l)==8*(i==j and k==l)
lo=F('.70710678')
hi=F('.70710679')
assert 2*lo**2<1<2*hi**2
def tails(upper,axis,leak,zeta):
    norm=(1-leak)**4
    defect=4*leak**2/norm
    score=lo*(1-2*axis**2)*(1-4*defect/3)-4*zeta
    b=upper**2*(hi/2+4*zeta)
    def miss(a,local):
        p=(1+score)/2
        v=root(1/(1+a*(F('.5') if local else 1)))
        w=root(1/(1-a*(F('1.5') if local else 1)))
        f=p*v+(1-p)*w
        assert f<1
        h=root(1 if local else 1+a*b)*(1+F('.09')**2*norm*(f-1))
        assert h<1
        return root(F(20))/(1+100*(1-h))**1000
    G=miss(F('.135'),False)
    L=miss(F('.20'),True)
    print(upper,axis,leak,zeta,score*10**6//1,*[x*10**6//1+1 for x in (G,L,G+L)])
    return G+L
assert tails(F('.10'),F('.10'),F('.02'),F('.001')) < F(".021")
assert tails(F('.11'),F('.02'),F('.001'),F('.0001')) < F(".056")
