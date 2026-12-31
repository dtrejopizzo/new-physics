from fractions import Fraction as F
from itertools import product
def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
for t in map(F,['0','1/100','1/3','1','2']):
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    def path(bits,noise):
        u=(1,0,0,1)
        for b,e in zip(bits,noise):
            z=(-1)**(b^e)
            u=mul((c,-s,z*s,z*c),u)
        return u
    for d in map(F,['0','1/7','1']):
        v=0
        for e in product(range(2),repeat=4):
            a,b=path((0,0,1,1),e),path((1,1,0,0),e)
            r=mul((a[0],a[2],a[1],a[3]),b)
            assert r[0]==r[3] and r[1]==-r[2]
            assert r[0]==1-2*(2*c*s)**2*(e[1]^e[2])
            v+=r[0]*(d/2)**sum(e)*(1-d/2)**(4-sum(e))
        assert v==1-d*(2-d)*(2*c*s)**2
        print(t,d,v)
