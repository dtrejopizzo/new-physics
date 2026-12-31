from fractions import Fraction as F
from math import isqrt
def root(x):
    D=10**12
    return F(isqrt(x.numerator*D**2//x.denominator)+1,D)
def bound(a,local,visibility,upper):
    t=F('.70710678')
    assert 2*t*t<1
    g=F('.353553391')
    assert 8*g*g>1
    b=0 if local else upper**2*g
    win=1+a*(F('.5') if local else 1)
    lose=1-a*(F('1.5') if local else 1)
    u=root(1/win)
    v=root(1/lose)
    p=(1+visibility*t)/2
    f=p*u+(1-p)*v
    assert f<1
    h=root(1+a*b)*(1+F('.09')**2*(f-1))
    assert h<1
    return root(F(20))/(1+100*(1-h))**1000
for vis,upper in [(F(1),F('.11')),(F('.95'),F('.10'))]:
    G=bound(F('.135'),False,vis,upper)
    L=bound(F('.20'),True,vis,upper)
    print(vis,upper,*[x*10**6//1+1 for x in (G,L,G+L)])
    assert G+L < (F('.045') if vis==1 else F('.020'))
