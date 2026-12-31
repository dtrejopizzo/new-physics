from fractions import Fraction as F
for n in (3,10,100,1000):
    t=F(1,n)
    c=(1-t*t)/(1+t*t)
    s=2*t/(1+t*t)
    S=2*(c+s)
    k=S*S/4-1
    assert c*c+s*s==1 and k==2*c*s and S>2
    assert 8*(1-c)>=k*k
    print(n,'S',S,'ratio', (1-c)/(k*k))
assert F(1,8)<(1-c)/(k*k)<F(126,1000)
