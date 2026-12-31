from fractions import Fraction as F
from math import comb
for d in (2,4,8,16,32):
    n=5*(d.bit_length()-1)
    for x in (F(0),F(1,3),F(1)):
        for y in (F(0),F(2,3),F(1)):
            r=(x+y)/4
            s=sum(sum(comb(k,j)*x**j*y**(k-j) for j in range(k+1))/4**k for k in range(n+1))/8
            assert s==(1-r**(n+1))/(8*(1-r))
            assert 0<=1/(8*(1-r))-s<=F(1,2**(n+2))
    for a in (F(1,d**4),F(1,d**5)):
        for b in (F(-1),F(1,2),F(1)):
            c=a*b
            t=8-c*c/a
            top=1+c*c/(a*t)
            bottom=-c/t
            assert a*top+c*bottom==a and c*top+8*bottom==0
    print(d,"nine series and six block inverse checks passed")
for x in range(-6,7):
    for y in range(-6,7):
        assert (x+y)**2<=4*max(x*x,y*y)
print("169 two-sector interference bounds passed")
