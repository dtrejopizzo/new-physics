from fractions import Fraction as F
def mul(a,b):
    x,y=a
    z,w=b
    return x*z-y*w,x*w+y*z
def conj(a): return a[0],-a[1]
def point(u):
    return ((1-u*u)/(1+u*u),2*u/(1+u*u))
for k in (10,20,40,80,160,320):
    u=F(1,k)
    a=point(u)
    b=conj(mul(a,a))
    def mix(p,x,y): return tuple(p*s+(1-p)*t for s,t in zip(x,y))
    def cross(p):
        return mul(mix(p,mul(a,a),mul(b,b)),conj(mix(p,a,b)))[1]
    l,h=F(0),F(1)
    for _ in range(60):
        mid=(l+h)/2
        if cross(mid)<0: l=mid
        else: h=mid
    assert cross(l)<=0<=cross(h)
    for p in (l,h):
        assert -20*u**3<mix(p,a,b)[1]<-10*u**3
    for x in (a,b):
        assert mul(mul(x,x),conj(x))==x
    print(k,'opposite signs, cubic imaginary part and pair identity exact')
