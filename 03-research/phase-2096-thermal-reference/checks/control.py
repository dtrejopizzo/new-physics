from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod

def record(t,b,g,on):
    p=t*t/(1+t*t) if on else F(0)
    x=t/(4*(1+t*t)) if on else F(0)
    K=[[F(1,4)+(on-p)/4,x,0],[x,F(1,4)+p/4,b],[0,b,F(1,4)]]
    out=[]
    for n in range(1,4):
        for I in combinations(range(3),n):
            for J in combinations(range(3),n):
                d=0
                for P in permutations(J):
                    parity=sum(a>c for a,c in combinations(P,2))
                    d+=(-1)**parity*prod(K[i][j] for i,j in zip(I,P))
                out.append(d*(g if (1 in I)!=(1 in J) else 1))
    assert len(out)==19
    return out
for s in (1,2):
    for k in (4,6,8,10,12):
        eps=F(1,2**k)
        for B in (F(0),F(1,128),F(1,32),F(1,16)):
            L=min(F(1,2),eps/B**s) if B else F(1,2)
            t=F(1,4)
            while t*t*L>eps/16:t/=2
            assert eps/64<t*t*L<=eps/16
            u=t*(1+L/8)
            g=t*(1+u*u)/(u*(1+t*t))
            b=B if s==1 else B/g
            assert 1-L<=g<=1 and B<=b<=2*B
            assert t/(1+t*t)==g*u/(1+u*u)
            if s==2:assert b*g==B
            for on in (False,True):
                A=record(t,B,F(1),on)
                C=record(u,b,g,on)
                assert max(abs(x-y) for x,y in zip(A,C))<=eps
        print(s,k,"four matched pairs passed")
