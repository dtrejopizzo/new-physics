from fractions import Fraction as Q
for reliability in [Q(1,2),Q(3,4),Q(1)]:
    for keep in [Q(0),Q(1,2),Q(1)]:
        mass={f:Q(0) for f in (-1,0,1)}
        signed=mass.copy()
        for x in (-1,1):
            for f,p in [(x,keep*reliability),(-x,keep*(1-reliability)),(0,1-keep)]:
                mass[f]+=p/2
                signed[f]+=x*p/2
        d=sum(signed[f]**2/mass[f] for f in mass if mass[f])
        assert d==keep*(2*reliability-1)**2
        assert sum(signed.values())==0
        if reliability==Q(3,4): print(keep,d)
for u,v in [(Q(3,5),Q(4,5)),(Q(-1,2),Q(0))]:
    r=Q(1,7)
    assert (2*u*r*u+2*v*r*v)/2==r*(u*u+v*v)
