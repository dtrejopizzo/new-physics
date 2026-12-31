from fractions import Fraction as Q
from math import factorial
for L in (8,16,32,64):
    for B in (Q(1,2),Q(1),Q(L,2),Q(L)):
        v=B/2
        z=Q(1,8)/(v*(1+v))
        assert 0<z<=1
        for j in range(1,L+1):
            k=2*j+1
            m=int(k/v+Q(1,2))
            r=k-m*v
            assert abs(r)<=B/4
            term=(z/2)**m/factorial(m)
            assert term>0 and term*(1-z*z/(4*(m+1)))>=3*term/4
        print(L,B,m,r)
