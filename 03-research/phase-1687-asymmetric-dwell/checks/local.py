from fractions import Fraction as F
from itertools import product
for p,l,h in [(F(1,8),0,F(1,2)),(F(1,3),F(1,9),F(1,5)),(F(1,2),0,F(1,2))]:
    # bit-odd sector D times band transition, rational PSD via minors
    a,b=1-2*l,1-2*h
    u=1-min(p,h)/8-(a*(1-p))**2-(b*p)**2
    v=1-min(p,h)/8-(a*p)**2-(b*(1-p))**2
    z=p*(1-p)*(a*a+b*b)
    assert min(u,v,u*v-z*z)>=0
    for qs in product((l,h),repeat=4):
        avg=0
        for e in product((0,1),repeat=4):
            s=0
            weight=1
            for j in range(4):
                weight*=qs[j] if e[j] else 1-qs[j]
                s^=e[j]
                if j==0: parity=s
                else: parity^=s
            avg+=weight*(-1)**parity
        assert avg==(1-2*qs[1])*(1-2*qs[3])
    print(p,l,h,"gap and parity passed")
