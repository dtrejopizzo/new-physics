from itertools import product
from fractions import Fraction as F
from math import comb
for W in range(1,81):
    L=W+2
    h=[(i*(L-i))**4 for i in range(L+1)]
    t=[F(x,x+y) for x,y in zip(h,h[1:])]
    assert all(y-x>=F(1,1000*L**2) for x,y in zip(t,t[1:]))
count=0
for W in range(1,5):
    for k in range(1,5):
        for cuts in product(range(1,W+2),repeat=k):
            def out(q,x):
                y=0
                for b,t in zip(x,cuts):
                    e=int(q+b>=t)
                    q+=b-e
                    y+=e
                return y
            for q in range(W):
                for x in product((0,1),repeat=k):
                    y=out(q,x)
                    gap=out(q+1,x)-y
                    assert gap in (0,1)
                    for i,b in enumerate(x):
                        if b:continue
                        z=x[:i]+(1,)+x[i+1:]
                        assert 0<=out(q,z)-y<=gap
                        assert -1<=out(q+1,x)-out(q,z)<=1
                    count+=1
print('Threshold paths',count,'stationary slope checks through width 80')
