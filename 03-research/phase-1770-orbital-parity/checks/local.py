from fractions import Fraction as F
from math import isqrt
def root(x):
    y=F(isqrt(int(x*10**24)),10**12)
    assert y*y<=x<(y+F(1,10**12))**2
    return y,y+F(1,10**12)
N=16
tail=F(2*N+5,2**(N+1))
for R in range(1,7):
    lo=hi=F(0)
    for n in range(N+1):
        a,b=root(F(n*(n+1)))
        l=root(n+F(1,2)+a)[0]
        h=root(n+F(1,2)+b)[1]
        lo+=(n+F(1,2)-b+max(0,l-R)**2)/2**(n+1)
        hi+=(n+F(1,2)-a+max(0,h-R)**2)/2**(n+1)
    noisy=(99*(hi+tail)+3+R*R)/100
    print(R,int(lo*10**6),-int(-(hi+tail)*10**6//1),-int(-noisy*10**6//1))
# Piecewise constant rational amplitude approximation to the capped decoder.
# Report radius 3, correct parity amplitude rounded down; exact opposite losses.
def amp(n):
    if n>N:return F(0)
    a=root(F(n*(n+1)))[0]
    return min(F(1),root(n+F(1,2)+a)[0]/3)
for wrong in (False,True):
    lower=upper=F(0)
    for n in range(N+2):
        a=(F(1) if n<=N+1 else F(0)) if wrong else amp(n)
        base=2*n+1+9*a*a
        l=h=F(0)
        for j in [n-1,n+1]:
            if j<0:continue
            b=amp(j) if wrong else F(j<=N+1)
            x,y=root(F(2*max(n,j)))
            l+=3*x*a*b
            h+=3*y*a*b
        lower+=(base-h)/2**(n+1)
        upper+=(base-l)/2**(n+1)
    rem=F(2*N+7,2**(N+2))
    lower+=rem
    upper+=rem
    print('wrong',wrong,int(lower*10**6),-int(-upper*10**6//1))
    if not wrong:good=upper
    else:bad=upper
for e in [F(1,100),F(1,20),F(1,10)]:
    print(e,-int(-((1-e)*good+e*bad)*10**6//1))
