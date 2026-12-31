from fractions import Fraction as Q
c=Q(1,4)
for n in (2,4,16,128):
    z=Q(1,n)
    assert (1-c*z)**2>(z+c)**2+c*c
    assert 4*z/(1-z)<=8*z
    gain=Q(0)
    for h in (-1,1):
        for t in (-1,1):
            p={(u,v):(1+c*(u*h*z+v*t))/16 for u in (-1,1) for v in (-1,1)}
            mass=sum(p.values())
            assert mass==Q(1,4)
            means=[sum(k[i]*w for k,w in p.items())/mass for i in (0,1)]
            assert means==[c*h*z,c*t]
            gain+=mass*sum(x*x for x in means)
    assert gain==c*c*(1+z*z)
    print(n,gain,gain-c*c)
