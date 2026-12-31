from fractions import Fraction as F
def q(s):return F(str(s))
# Taylor perturbation per coordinate, n>=2 coefficient bounded by 2*3^n
r=q(.006)
tail=2*(3*r)**2/(2*(1-r))
e=q(.026)
assert (q(3.4)*r+tail)**2+(q(2.4)*r+tail)**2<e*e
# Normalize by sqrt(E^2+H^2)
assert q(.0092)<q(.54)*q(.0171)
assert q(.0008)<q(.047)*q(.0171)
assert 1+q(.047)**2<q(1.003)
def bound(e):
    t=(1+e)**2
    delta=t-1
    assert q(.387)*t<q(.446)
    assert q(.054)>q(.208)*delta
    best=0
    for i in range(1000):
        x=F(i,1000)
        a=q(.193429)-q(.041)*(x+F(1,1000))
        for T in (0,t):
            s=T*a-q(.208)*delta
            d=T*(q(.54)*(x+F(1,1000))+q(.047))+delta
            val=d*d/((q(.054)+s)*(q(.946)-s))+q(1.003)*T*T*(1-x*x)/(q(.102168)+q(.892)*s)
            best=max(best,val)
    return 1+int(best*10**6)
for x,cap in ((0,3735000),(e,4300000)):
    upper=bound(x)
    print('upper normalized millionths',upper)
    assert upper<cap
