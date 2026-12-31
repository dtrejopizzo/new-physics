from fractions import Fraction as F
from math import comb,factorial
s=F(1,1000)
h=2*s
for m in range(1,10):
    c=[(-1)**i*comb(m,i) for i in range(m+1)]
    assert sum(c)==0 and sum(map(abs,c))==2**m
    # Integrate x^r across translated squares exactly
    def moment(i,r):
        x=i*h
        return s*((x+s)**(r+1)-x**(r+1))/(r+1)
    for r in range(m+1):
        v=sum(c[i]*moment(i,r) for i in range(m+1))
        assert v==(0 if r<m else (-1)**m*factorial(m)*s*s*h**m)
    if m==3:
        length=2**(m-1)*(2*m*h+4*s)
        assert length<20*F(314,100)/255
        radius=s*s*h**m*10**10
        assert radius==F(1,12500)
        print('max excursion sum per segment',length)
        print('bias radians',radius,'expanded radius',F(7,640)+radius)
        print('max square traversals',130*2*255*2**(m-1))
