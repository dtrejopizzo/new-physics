"""Independent numerical control. Previous dual vectors and rounded word table.
Binary64. Integrate angular polynomials in the original azimuth, sum latitude
panels, and price via the dual upper envelope without the primal allocations.
"""
from math import acos, cos, sin, pi, sqrt, fsum, hypot

RAW = (
    (520358513572304682, -138757657652982538, 499766806178907582, 0, 1447942220008676),
    (1212591482277750659, 62734969102529970, 704840795287623288, 0, 472522878766781290),
    (849208300303019566, -74074666352571940, 114541971499876978, 275432245815469249, 617429333777777807),
    (1858971520278888518, 270792671898366489, -147614343466104956, 546785382176955225, 1913378736131987927),
    (932852618533559743, -240344725017311568, -247342406484799810, 0, 1201287051305208170),
)
L = (
    (0.9169441238914878, 0.0057072034857577, -1.4040658270938965),
    (0.8894943991599275, 0.4680888812895588, -0.9015312378931609),
    (0.9531953613006207, -0.1082581095932925, -1.1566031115589081),
    (0.9423153068450185, 0.0750128660895340, -0.9574170086089824),
    (0.9688667138619186, -0.1575251340775529, -1.0496253712639533),
)
V=.133
pairs=((0,1),(2,3),(4,3))


def demand(row,eps,N):
    # Integrate a positive part by azimuth, then in z with endpoint clustering.
    a,b,c=row[0],row[1]*V,row[2]*V
    norm=hypot(b,c)
    if not b>0 or not abs(a)<norm:
        raise ArithmeticError(row)
    if eps==0:
        return (a+norm)**2/(4*norm)
    # Partial arc condition (a+cz)^2 < b^2 (1-z^2).
    mid=-a*c/(norm*norm)
    hw=b*sqrt(norm*norm-a*a)/(norm*norm)
    cuts=(-1,mid-hw,mid+hw,1)
    def inner(z):
        R=sqrt(1-z*z)
        delta=eps*R**3*(1-15*z*z+24*z**4)
        x,y=a+c*z,b*R
        if x>=y:
            return x
        if x<=-y:
            return 0.
        g=acos(-x/y)
        acc=x*g+y*sin(g)
        acc+=delta*(x*sin(3*g)/3+y*(sin(2*g)/4+sin(4*g)/8))
        return acc/pi
    out=[]
    for lo,hi in zip(cuts,cuts[1:]):
        for j in range(N):
            theta=pi*(j+.5)/N
            z=lo+(hi-lo)*sin(theta/2)**2
            out.append(inner(z)*sin(theta)*(hi-lo)*pi/(4*N))
    return fsum(out)


def penalty(i,j):
    a,b=L[i],L[j]
    def gain(row):
        return (1 if not row[3] else 2)*max(0.,*(
            sum(row[k]*score[k] for k in range(3))-row[4] for score in (a,b)))/1e19
    return fsum(map(gain,RAW))


def branches(eps,N):
    return [(L[i][0]+demand([y-x for x,y in zip(L[i],L[j])],eps,N),
             penalty(i,j)) for i,j in pairs]


def comparison(N):
    base,tilted=[branches(e,N) for e in (0.,.8)]
    def diff(t):
        return (max(a*t-b for a,b in tilted)-max(a*t-b for a,b in base))
    lo,hi=.44,.55
    print("dual",N,"gaps","%.15f %.15f"%(diff(lo),diff(hi)))
    if not diff(lo)>0>diff(hi):
        raise ArithmeticError("order")
    for _ in range(50):
        m=(lo+hi)/2
        if diff(m)>0:
            lo=m
        else:
            hi=m
    print("root",N,"%.13f"%((lo+hi)/2))


def sectors():
    # Direct quadrature over the original 18 sectors, relative to their
    # common mass 1/18. Split at zeros of the positive part and of the mask.
    s0,s1=L[:2]
    a,b,c=[t-s for s,t in zip(s0,s1)]
    amp=V*hypot(b,c)*sqrt(2/3)
    angle=acos(-a/amp)
    shift=acos(-.8)/3
    for name,beta in (("plus",0),("minus",shift)):
        terms=[]
        for k in range(9):
            for sign in (-1,1):
                offset=2*pi*(k%3)/3
                az=offset+sign*beta
                cuts=[0.,2*pi]
                for x in (angle-az,-angle-az,-offset-sign*shift/2,
                          pi-offset-sign*shift/2):
                    cuts.append(x%(2*pi))
                cuts.sort()
                for left,right in zip(cuts,cuts[1:]):
                    N=128
                    for j in range(N+1):
                        angle0=left+(right-left)*j/N
                        weight=(1 if j in (0,N) else 2 if j%2==0 else 4)
                        w=(1+2*cos(3*angle0)/3)*weight*(right-left)/(6*pi*N*18)
                        x=amp*cos(angle0+az)
                        mask=sign*sin((left+right)/2+offset+sign*shift/2)>0
                        terms.append((w*max(0,a+x),w*mask*(1+x/hypot(b,c))))
        total,visible=[fsum(col) for col in zip(*terms)]
        price=.44*(s0[0]+total)-penalty(0,1)
        print("sectors",name,"%.12f %.12f"%(price,.44*visible))


for N in (64,256,1024,4096):
    comparison(N)
sectors()
