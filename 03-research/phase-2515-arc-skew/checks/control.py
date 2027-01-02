from fractions import Fraction as F
def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):
    return a[0],-a[1]
def norm(a):
    return mul(a,conj(a))[0]
for i in range(1,101):
    t=F(i,100)
    v=2*t*(1-t*t)
    assert F(16,27)-v*v==4*(t*t-F(1,3))**2*(F(4,3)-t*t)
    r=t/25
    assert F(8,3)*(r**3/6)**3+r**5/6+r**5/120<=r**5
    # Rational circle, asymmetric endpoint mixture. Compensate first
    # moment using its conjugate and align second via a squared rotation.
    s=t/200
    u=((1-s*s)/(1+s*s),2*s/(1+s*s))
    def mix(a):
        return a[0],a[1]/2
    m=mix(u)
    b=mix(mul(u,u))
    # Rotate reflected law by b/|b|. Compare second moments and
    # the squared phase correction to the original signal.
    assert mul(mul(b,b),conj(b))==tuple(x*norm(b) for x in b)
    phase=mul(mul(m,m),conj(b))
    assert mul(phase,mul(b,conj(m)))==tuple(x*norm(b)*norm(m) for x in m)
    assert mul(mul(m,m),conj(b))[1]!=0
    if i>=2:
        A,B,h=F(1,i**7),F(1,i**5),F(1,i)
        assert min(h**6,B)==i*A and min(h**4,B)==B
print('100 polynomial, Taylor and skew cases; 99 scale checks')
