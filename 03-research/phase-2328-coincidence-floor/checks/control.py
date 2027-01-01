from fractions import Fraction as F
from itertools import product
for k in range(2,12):
    for p in (F(0),F(1,2),F(1,k**4),F(1,k**5)):
        laws=[]
        for z in (F(-1,2), F(1,2)):
            law={}
            for x,y in product((0,1),repeat=2):
                total=0
                for a,b in product((-1,1),repeat=2):
                    r=p+(1-p)*F(a+1,2*k**3)
                    s=p+(1-p)*F(b+1,2*k**3)
                    total+=(1+z*a*b)/4*(r if x else 1-r)*(s if y else 1-s)
                law[x,y]=total
            assert sum(law.values())==1
            laws.append(law)
        for x,y in laws[0]:
            assert laws[1][x,y]-laws[0][x,y]==(-1)**(x+y)*(1-p)**2/(4*k**6)
        assert (p**2*k**16>=k**8)==(p>=F(1,k**4))
print("40 mixtures, 160 cell differences, 40 crossovers")
