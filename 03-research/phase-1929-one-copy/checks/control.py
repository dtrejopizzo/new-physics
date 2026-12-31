from fractions import Fraction as Q
for a,b,h in [(3,4,5),(5,12,13),(7,24,25),(8,15,17)]:
    x,r=Q(a,h),Q(b,h)
    # sigma=diag(1,0), psi=(x,r), P=(I+(rho-sigma)/r)/2
    p=(1-r)/2
    off=x/2
    d=1/(r+p)
    assert p*(1-p)==off**2
    assert d*(1+r)**2*p==x*x and d*r*(1+r)*off==r*x
    assert d*r*r*(1-p)==r*r
    # On the negative line B=r, compressed sigma=1-p
    assert r>=r*d*(1-p)
    assert 2*off**2==x*x/2
    print('distance',r,'d',d,'squared signal',2*off**2)
