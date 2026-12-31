from fractions import Fraction as Q
m,b,a=Q(3,5),Q(1,16),Q(1,20)
assert a*a==b*b*(1-m*m)
assert b*b*m*(1-m*m)==Q(3,2000)
assert 4*a*a<(1-2*b*(1+m))**2*(1-Q(7,10)**2)
for k in (10,20,100,1000):
    d=Q(1,k)
    assert 4*(1-m*m)**2*(1-d*d/(1-m)**2)>=1
    gain=0
    for z in (m-d,m+d):
        gain+=(b*b*(z-m)**2+max(a*a,b*b*(1-z*z)))/2
        for x,y in ((Q(1),Q(0)),(m,Q(4,5)),(Q(0),Q(-1))):
            assert x*x+(1-z*z)*y*y==(1+z*y)*(1-z*y)
    assert gain-a*a==b*b*(m*d+d*d/2)
    for s in (Q(1,4),Q(1),Q(4),Q(16)):
        g=lambda z:1+z+s*(1-z)
        p=lambda z:2*s*(1-z)/g(z)-1
        e2=(p(m+d)-p(m-d))**2*g(m+d)*g(m-d)/(4*g(m)**2)
        assert e2==(4*s*d)**2/(g(m)**2*(g(m)**2-d*d*(1-s)**2))
        assert e2<=4*d*d
    print(k,gain-a*a,(gain-a*a)*(1-m*m)/d)
