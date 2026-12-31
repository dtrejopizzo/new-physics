from fractions import Fraction as F
from math import isqrt
N=100000
a=F(95,100)
e=F(1,2500)
b=F(54,1000)
s=F(9,10)*F(19050,10**6)
p=b+F(9,10)*F(214922,10**6)
w=F(4,5)
assert p-w*s>F(23,100) and p+w*s<F(27,100)
# Use p_actual <= .27 along the path and excess <= .216
assert b+F(9,10)*F(214927,10**6)+w*s<F(27,100)
assert b+F(216,1000)==F(27,100)
r=F(216,1000)**2*(1/(b*F(73,100))+1/(F(23,100)*(1-b)))
c=r*e**2/(1-e)
assert N*c<1
def up(t):return -(-t.numerator*10**9//t.denominator)
def down(t):return t.numerator*10**9//t.denominator
print('reverse second moment increment upper billionths',up(c))
# Forward second moment from (1+x)^N <= 1/(1-Nx).
x=N*r*e**2
tv=F(isqrt((x/(1-x)*10**18)//1)+1,2*10**9)
print('passive TV upper billionths',up(tv))
assert tv<F(9,100)
def info(y):return s*s/(y*(1-y))
avg=F(7,10)*info(p)+F(3,10)*info(p-w*s)
for denominator in (20,100):
    alpha=F(1,denominator)
    def fails(k):return a*a*(1-e)**k*(1-N*c)>alpha
    def pilot(k):return a*(1-e)**k>alpha
    def last(f):
        l,h=0,20000
        assert f(l) and not f(h)
        while h-l>1:
            m=(l+h)//2
            if f(m):l=m
            else:h=m
        return l
    k=last(fails)
    h=last(pilot)+1
    lower=1/((N-2*a*k)*avg+F(987,100)/w**2)
    print('alpha 1/',denominator,'k',k,'expected pilots above',2*a*k,
          'fixed pure pilots',2*h,'risk lower billionths',down(lower))
    if denominator==100:assert lower>F(7,1000)
    eta=F(996,1000)
    loss=last(lambda i:a*(1-eta*e)**i>alpha)+1
    print('lossy pilots',2*loss,'randomized clean expected',2*a*loss,
          'remaining signal trials fixed',N-2*loss)
    assert a*(1-eta*e)**loss<=alpha<a*(1-eta*e)**(loss-1)
    assert 2*a*loss<F(1031,1000)*2*a*k
