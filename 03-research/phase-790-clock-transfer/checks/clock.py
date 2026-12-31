from fractions import Fraction as F
from itertools import combinations
from math import comb
grid=[F(1,2**j) for j in (1,2,4,8,12)]
laws=[[1]*16,[1]+[0]*15,[5,2,0,7]+[0]*12,[1]+[0]*14+[9]]
count=0
for weights in laws:
    for j in range(16):
        w=[F(0)]*5
        for i in range(16):
            for f,a in enumerate(weights):
                if i|f==j:
                    w[bin(i).count('1')]+=F(a,sum(weights))
        a,b=w[:2]
        assert all(x<=comb(4,k) for k,x in enumerate(w))
        def p(t):
            return sum(x*t**k*(1-t)**(4-k) for k,x in enumerate(w))
        for u,v in combinations(grid,2):
            assert u>v
            assert p(u)/(1-u)**4-p(v)/(1-v)**4>=b*(u-v)
            assert max(p(u),p(v))<=a+b*u+11*u*u
            if u*u>a+b*u:
                assert b<=u
            if a+b*u and a>=b*u:
                assert (a+b)**2*(a+b*u)<=4*(a*b*b+a*a)
            if a<b*u:
                assert b*(a+b*u)<=2*b*b*u
            count+=1
print(count,'mask and endpoint comparisons OK')
