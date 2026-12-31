from fractions import Fraction as Q
from itertools import product
p=Q(1,4)
for d,k in ((4,2),(8,4),(10,7),(8,8)):
    def prob(n,j):
        v=Q(1)
        for i,b in enumerate(n):
            g=Q(1,8)+p*(i==j)
            v*=g if b else 1-g
        return v
    total=mass=small=Q(0)
    for n in product(range(2),repeat=d-k):
        u=prob(n,-1)
        w=sum((prob(n,j) for j in range(d-k)),Q(0))/d
        pi=w+k*u/d
        t=k*u/(d*pi)
        total+=pi
        mass+=pi*t
        if t<Q(1,3):
            small+=u
        a,b=Q(2,3),Q(5,7)
        cross=Q(1,100)
        assert (1-t)*a+t*(a*b-cross)==a*(1-t+t*b)-t*cross
    assert total==1 and mass==Q(k,d) and small<=Q(d,3*k)
    print(d,k,total,mass,small)
