from fractions import Fraction as F
from math import comb
def upper(t,v,M):
    x=100000*t*t/(2*(v+M*t/3))
    term=s=F(1)
    for j in range(1,161):
        term*=x/j
        s+=term
    return 1/s
def ceilunits(a,k):
    return -((-a*10**k)//1)
h=F(78,100)
t=F(26,100)
assert (t+F(1,100))**2 < (h*F(2,5))**2*F(3,4)
bad=2*upper(t,858,51)+4*upper(t,429,51)
print("upper millionths false certificate",ceilunits(bad,6))
assert bad<F(1,20)
for i in range(101):
    d=F(i,1000)
    p=F(1,20)
    u=(p+d/2,p+d/2)
    v=(p-d/10,p-d/2)
    z=(1-sum(u))/(1-sum(v))
    assert 1-z==8*d/(F(9,2)+3*d)
    for a in [-1,0,1]:
        def out(pair,x):
            return pair[0]+(1-sum(pair))*(F(3,8)+a*x/4)
        assert out(u,F(1))==out(v,z)
print('101 exact aliases checked; at 1/10 diameter',1-z,'risk floor',(1-z)**2/4)
