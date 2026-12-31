from fractions import Fraction as Q
from itertools import product,combinations
c=Q(1,8)
pairs=list(combinations(range(3),2))
rays=[v for v in product((-1,1),repeat=3) if v[0]*v[1]*v[2]==1]
for n,m in [(4,64),(16,64),(256,64),(4096,64),(65536,64),(65536,4)]:
    p,d=Q(1,n*n),Q(1,m)
    t=min(d,Q(1,n))/16
    h=min(Q(1),t/(4*p))
    assert 16*t*t<=p*(1-p) and 8*t<=d
    payoff=Q(0)
    for v in rays:
        for w,scale in [(v+(h,0,0),Q(1,4)),((0,0,0)+v,(1-h*h)/4)]:
            def dot(x,y):
                return ((1-p)*sum(x[i]*y[i] for i in range(3))+p*sum(x[i]*y[i] for i in range(3,6))+t*sum(x[i]*y[j] for i,j in [(1,5),(2,4),(5,1),(4,2)]))/3
            for i,j in pairs:
                a=[0]*6
                for k in (0,3):
                    a[k+i],a[k+j]=w[k+j],w[k+i]
                x=2*c*v[i]*v[j]/3
                payoff+=scale*(2*x*c*dot(a,w)-x*x*dot(w,w))
    gain=payoff-4*c*c/3
    assert gain==8*c*c*(t*h-2*p*h*h)/9
    assert gain>=c*c*min(d*d/p,d,Q(1,n))/2304
    print(p,d,h,gain)
