from fractions import Fraction as F
from math import isqrt
for N in (0,1,2):
    for j in (0,1):
        assert (1+(-1)**(N+j))//2==int(N%2==j)
scale=10**6
def d(x):
    assert 0<=x<=F(1,2)
    return isqrt(int(800*x*scale**2))
r=d(F(1,4))
def times(a,b):
    return 100*scale+(8 if a else 5)*r+2*d(a/4)+2*d(b/4)
ref=160*scale+8*r+2*sum(d(F(k,20)) for k in (4,3,2))
for i in (0,1,5,10,25,50):
    e=F(i,100)
    result=0
    clock=0
    sn=vn=0
    for idx,(u,v) in enumerate([(1-e,e),(e,1-e)]):
        b=(u+3*v)/(5*u+3*v)
        a=2*(1+b)/3 if u else F(0)
        def moments(a,b):
            return u*a/2+(v-u)*b/4,u*(3*a*a-4*a*b+3*b*b)/4+v*b*b/4
        assert u*(3*a-2*b)==2*u and -2*u*a+(3*u+v)*b==v-u
        s,z=moments(a,b)
        assert s==z
        result+=s
        clock=max(clock,times(a,b))
        s,z=moments(F(4,5) if idx==0 else F(0),F(1,5) if idx==0 else F(1))
        sn+=s
        vn+=z
    assert result==F(3,5)-F(4,5)*e*(1-e)*(1/(5-2*e)+1/(3+2*e))
    assert sn**2/vn<=result
    print("error",e,"optimal",result,"naive",sn**2/vn,"time",clock,clock+12,"latency margin",ref-clock-12,ref+14-clock)
