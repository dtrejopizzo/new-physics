from fractions import Fraction as F
from math import factorial,isqrt
def lower(q):
    return F(isqrt(q.numerator*10**24//q.denominator),10**12)
def upper(q):return lower(q)+F(1,10**12)
best=0
for n in range(4,30):
    p=min(F(1,2),(F(64,1)/(F(22,7)**2)-1)/((n+2)**2-1))
    root=p*(1-p)
    tv=4*10**5*upper(root*F(2,3*(2*n+1)))/(factorial(n)*2**(n-1))
    risk=lower(root)*max(0,1-tv)
    if risk>best:
        best=risk
        print(n,p,int(10**6*risk))
assert best>F(23,100)
