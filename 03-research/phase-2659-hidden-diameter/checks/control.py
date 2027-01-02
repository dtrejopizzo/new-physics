from fractions import Fraction as Q
from itertools import product
# M=3*pi/2. Budgets in units (pi/2)^2.
for m in (0,1,2,8,32):
    gap=(2*m+3)**2-1
    p=min(Q(1,2),Q(8,gap))
    d2=4*p*(1-p)
    assert 0<d2<=1 and p*gap<=8
    for t in range(101):
        q=Q(t,100)
        if q*gap<=8:
            assert 4*q*(1-q)<=d2
    print(m,p,d2)
# Generic complex overlap sign and pure trace-distance square.
for a,b,c,e in product(range(-2,3),repeat=4):
    assert (a-e)**2+(b+c)**2-(a+e)**2-(b-c)**2==4*(b*c-a*e)
