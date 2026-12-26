"""Phase 019. BR2 interval core from phase 017 calibrated.py.
JT4 entries on a 10^-16 grid and previous interval results below. No external input.
"""
from math import isqrt


def check(valid, name):
    if not valid:
        raise ArithmeticError(name)


D = 10**120


class R:
    """Real interval with endpoints in multiples of 1/D."""
    __slots__ = ('l', 'h')

    def __init__(self, a, b=None):
        if b is None:
            self.l, self.h = D*a//1, -((-D*a)//1)
        else:
            self.l, self.h = a, b
        check(type(self.l) == type(self.h) == int and self.l <= self.h, 'bounds')

    def __neg__(x):
        return R(-x.h,-x.l)

    def __add__(x,y):
        if not isinstance(y,R):
            y = R(y)
        return R(x.l+y.l,x.h+y.h)

    __radd__ = __add__

    def __sub__(x,y):
        return x+(-y)

    def __rsub__(x,y):
        return -x+y

    def __mul__(x,y):
        if not isinstance(y,R):
            y = R(y)
        vals = x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return R(min(vals)//D,-((-max(vals))//D))

    __rmul__ = __mul__

    def __truediv__(x,y):
        if isinstance(y,int):
            check(y>0,'integer divisor')
            return R(x.l//y,-((-x.h)//y))
        if y.h<0:
            return (-x)/(-y)
        check(y.l>0,'interval divisor')
        return x*R(D*D//y.h,-((-D*D)//y.l))

    def __repr__(x):
        def dec(n):
            return ('-' if n<0 else '')+str(abs(n)//10**16)+'.'+str(abs(n)%10**16).zfill(16)
        step = D//10**16
        return '['+dec(x.l//step)+', '+dec(-((-x.h)//step))+']'


ETA = R(4)/5
RAW = (
    (520358513572304682, -138757657652982538, 499766806178907582, 0, 1447942220008676),
    (1212591482277750659, 62734969102529970, 704840795287623288, 0, 472522878766781290),
    (849208300303019566, -74074666352571940, 114541971499876978, 275432245815469249, 617429333777777807),
    (1858971520278888518, 270792671898366489, -147614343466104956, 546785382176955225, 1913378736131987927),
    (932852618533559743, -240344725017311568, -247342406484799810, 0, 1201287051305208170),
)

V = R(133)/1000


def dot(u,v):
    check(len(u)==len(v),'dot')
    return sum(x*y for x,y in zip(u,v))


def root(x):
    check(x.l >= 0,'radicand')
    return R(isqrt(x.l*D),isqrt(x.h*D)+1)


def length(u):
    return root(dot(u,u))


def scale(v,k):
    return [x*k for x in v]


def sub(u,v):
    return [a-b for a,b in zip(u,v)]


def cross(u,v):
    return [u[i]*v[j]-u[j]*v[i] for i,j in ((1,2),(2,0),(0,1))]


def basis(u,v,w):
    a,b,c = cross(v,w),cross(w,u),cross(u,v)
    factor = R(1)/dot(u,a)
    return [scale(row,factor) for row in (a,b,c)]


def main():
    def coord(n):
        return R(n*(D//10**19),(n+1)*(D//10**19)) if n else R(0)
    rows = [[coord(x) for x in row] for row in RAW]
    for j in (2,3):
        rows[j] = scale(rows[j],2)
    F,A,B,C,G = [row[:3] for row in rows]
    sF,sA,sB,sC,sG = (row[4] for row in rows)
    by,cy=rows[2][3],rows[3][3]
    f,c,g = basis(F,C,G)
    af,ac,ag = [dot(p,A) for p in (f,c,g)]
    bf,bc,bg = [dot(p,B) for p in (f,c,g)]
    residual_a = sA-dot([af,ac,ag],[sF,sC,sG])
    residual_b = sB-dot([bf,bc,bg],[sF,sC,sG])
    def inv(x):
        return R(1)/x
    da,db = residual_a,residual_b
    r,u = af/bf,-ag/bg
    M,N = scale(f,inv(bf)),scale(g,inv(bg))
    h = scale(sub(M,N),inv(r+u))
    z=scale(g,inv(ag))
    den=by+cy*bc
    kappa=by/den
    ell=[dot(q,[sF,sC,sG]) for q in zip(f,c,g)]
    def q(a):
        return a*a
    def strict(*xs):
        for x in xs:
            check(x.l>0,'nonpositive '+str(x))
    def near(a,b):
        d=a-b
        check(d.l<=0<=d.h,'identity')
    def cutoffs(row):
        result=[]
        for w in row:
            p=w*2**24
            k=(p.l+D//2)//D
            check(2*p.h<(2*k+1)*D and 2*p.l>(2*k-1)*D and 0<=k<=2**24,'round')
            result.append(k)
        return result
    def law(x,a,b,d,e):
        return [dot(f,x)-af*a-bf*b,a,b+d,b-d,dot(c,x)-ac*a-bc*b+e,
                dot(c,x)-ac*a-bc*b-e,dot(g,x)-ag*a-bg*b]
    def narrow(n):
        return R(n*(D//10**16),(n+1)*(D//10**16))
    gram=(9700940527700345,-457423444130659,1494421591941238)
    ga,gb,gc=map(narrow,gram)
    t=(ga+gc)*2/5
    m=scale([2*gb,ga-gc],V/(ga+gc))
    a=length(m)
    e=scale(m,inv(a))
    d=[e[1],-e[0]]
    b2=q(V)-q(a)
    b=root(b2)
    one=R(1)
    zero=R(0)
    two=root(R(2))
    three=root(R(3))
    X=[one]+m
    Mt,lt=dot(M,X),dot(ell,X)
    radius=V*length(h[1:])
    cut=-h[0]/radius
    axis=scale(h[1:],inv(length(h[1:])))
    crossaxis=[axis[1],-axis[0]]
    print("exposure",t,"m",*m,"a b",a,b)
    print("h radius cut",radius,cut,"axis",*axis)
    print("ell",*ell)
    print("Mt lt",Mt,lt)
    Cs=9*inv(t*q(V))
    Ct=(1+a)/t*(4*inv(b2)+(1-t-t*a)/q(a))
    P=t*b2/(1+a)
    J=t*q(a)/((1+a)*(1-t-t*a))
    T0=inv(t)*(4*inv(b2)+(1-t)/q(a))
    near(Ct,4*inv(P)+inv(J))
    strict(2*root(1-q(V))*J-P,4*q(a)+(1-2*t-2*t*a)*b2)
    print("risks",Cs,Ct,T0,"P J",P,J)
    print("local E spatial temporal",t*q(V)/3,t*b2/2)
    strict(t*q(a)/(1-t)-t*b2/2)
    print("upper at million",Cs/(1001**2),Ct/(1001**2))
    print("cost floors",t*ell[0]+db,t*lt+db)
    strict(R(416)/1000-t*ell[0]-db,R(370)/1000-t*lt-db)
    def hinges(p):
        return dot(h,[one]+p[:2]),dot(z,[one]+p[:2])
    # S then mix with the no-B rule, both with A=0. Stage each sign
    # separately. k is a conditional density before multiplying t/4.
    costs=[sF,sA,sB/2,sB/2,sC/2,sC/2,sG]
    charged=[]
    for i,row in enumerate(rows):
        for sign in ((1,-1) if i in (2,3) else (1,)):
            k=2 if i in (2,3) else 1
            charged.append([row[0]/k,row[1]/k,row[2]/k,row[3]*sign/k])
    def arm(key,points,event):
        check(len(points)==4,'four labels')
        ave=[sum(v)/4 for v in zip(*points)]
        ref=m if key=="temporal" else [zero,zero]
        for i,w in enumerate(ave):
            near(w,ref[i] if i<2 else zero)
        for p in points:
            near(dot(p,p),q(V))
            strict(-hinges(p)[1])
        # Check all frame coordinates on the prescribed support.
        if key=="spatial":
            for i,p in enumerate(points):
                for y in points[:i]:
                    near(dot(p,y),-q(V)/3)
        else:
            for p in points:
                near(dot(e,p[:2]),a)
                near(q(dot(d,p[:2])),b2/2)
                near(q(p[2]),b2/2)
            near(sum(dot(d,p[:2])*p[2] for p in points),0)
        density=[]
        switch=[]
        for p in points:
            target=[one]+p[:2]
            mm,nn=dot(M,target),dot(N,target)
            check(mm.h<nn.l or nn.h<mm.l,'switch sign')
            switch.append(mm if mm.h<nn.l else nn)
        supply=t*sum(switch)/4
        strict(supply-1)
        mix=inv(supply)
        for p,cap in zip(points,switch):
            xx=[one]+p[:2]
            Y=p[2]
            # Split in each separate rule before combining.
            parts=[]
            for amount in (cap,zero):
                C0=dot(c,xx)-bc*amount
                den=by*amount+cy*C0
                strict(C0,den+Y,den-Y)
                parts.append(law(xx,zero,amount,amount*Y/den,C0*Y/den))
            conditional=[(mix*top+(1-mix)*base)*t/4 for top,base in zip(*parts)]
            for amount in conditional:
                check(amount.l>=-D//10**13,'report negativity')
            for col,val in zip(zip(*charged),[one]+p):
                near(dot(col,conditional),t*val/4)
            density.append(conditional)
        loads=[sum(row) for row in zip(*density)]
        for i,k in enumerate(loads):
            if i in (2,3):
                near(k,1)
                loads[i]=one
            elif i==1:
                near(k,0)
                loads[i]=zero
            else:
                strict(k,1-k)
        price=dot(loads,costs)
        near(price,t*dot(ell,[one]+ref)+db)
        print(key,"supply mix price",supply,mix,price)
        print(key,"loads",*loads)
        print(key,"total",*cutoffs(loads))
        top=[sum(density[j][i] for j in event) for i in range(7)]
        print(key,"event",*cutoffs(top))
        combined=[dot(col,top) for col in zip(*charged)]
        axis_event=scale(sub(combined[1:],scale(ref+[zero],t/2)),2)
        near(combined[0],t/2)
        contrast=length(axis_event)
        near(contrast,t*V/three if key=="spatial" else t*b/two)
        if key=="temporal":
            near(axis_event[2],contrast)
        print(key,"event effect",*combined,"contrast",contrast)
        return price

    spatial=[scale(axis+ [zero],-V)]
    rr=root(R(8))/3
    for cs,sn in ((one,zero),(-one/2,three/2),(-one/2,-three/2)):
        spatial.append([V*(x/3+rr*cs*y) for x,y in zip(axis,crossaxis)]+[V*rr*sn])
    arm("spatial",spatial,(0,3))
    temporal=[[x+s*b*y/two for x,y in zip(m,d)]+[b*j/two] for s in (-1,1) for j in (-1,1)]
    arm("temporal",temporal,(1,3))
    # Resource conditions along the whole y-discrimination tradeoff.
    vmax=root(R(2)/3)*V
    Htri=2*(h[0]+length(h[1:])*vmax/2)/3
    strict(Htri,t*(M[0]-(r+u)*Htri)-1)
    tri=[scale(axis,-vmax)]
    tri.extend([[vmax*(x+j*three*y)/2 for x,y in zip(axis,crossaxis)] for j in (1,-1)])
    for p in tri:
        strict(-dot(z,[one]+p))
    print("spatial trine H supply",Htri,t*(M[0]-(r+u)*Htri))
    rotor_tv=R(1064525828232124*10**104,1064526712054905*10**104)
    print("sign rotor diluted",(1+V*rotor_tv)/2)
    print("sign temporal free maximum",(1+t*b/two)/2,(1+t*b)/2)
    print("sign spatial free maximum",(1+t*V/three)/2,(1+t*V)/2)
    # Require 90 percent of the maximal contrast, not 90 percent success.
    k=b*9/10
    print("sign temporal 90",(1+t*k)/2,(1+a)/t*(inv(q(k))+inv(b2-q(k))+(1-t-t*a)/q(a)))
    k=V*9/10
    print("sign spatial 90",(1+t*k)/2,(inv(q(k))+4*inv(q(V)-q(k)))/t)
    # The original rotor grouped only by its central energy pair.
    CENTRAL=(9482880979825124,589092347300554,1848839308339187,-2672441661696326)
    l0,l1,l2,l3=map(narrow,CENTRAL)
    mass=ETA*(q(l0)+q(l1)+q(l2)+q(l3))/2
    zsum=V*ETA*(e[0]*(l0*l1+l2*l3)+e[1]*(q(l0)-q(l1)+q(l2)-q(l3))/2)
    other=t-mass
    ztail=t*a-zsum
    strict(mass,other,zsum,-ztail)
    jmin=q(zsum)/(mass+zsum)+q(ztail)/(other+ztail)+q(t*a)/(1-t-t*a)
    pmax=P-(1-q(V))*(jmin-J)
    lower=inv(jmin)+4*inv(pmax)
    strict(jmin-J,pmax,lower-1654)
    print("rotor central",mass,zsum,zsum/mass,ztail/other)
    print("rotor grouped",jmin,pmax,lower,"gain",1-Ct/lower)
    # 3*pi^2 < 30. Use a fixed delta=1/10 in RR3.
    for n in (10**8,10**9):
        coarse=lower*9/10
        finite=coarse/(1+30*coarse*100/n)
        print("rotor NR lower",n,finite)
        strict(finite-Ct)
    # Temporal full-precision price and its switch points.
    h0,h1=dot(h,X),b*dot(h[1:],d)
    z0,z1=dot(z,X),b*dot(z[1:],d)
    c0,j0=h0/h1,-z0/z1
    low=(one/2-c0)/2
    high=(one/2-c0*j0)/(1+j0)
    strict(h0,h1,z1,c0,one/2-c0,j0-one/2,1-j0,high-low)
    print("latitude h z c d",h0,h1,z0,z1,c0,j0)
    def band(L):
        H=h0+h1*L
        Z=z1*(one/2-c0*j0-(1+j0)*L)/(1+c0)
        W=Mt-r*H
        S=Mt-(r+u)*H+u*Z
        strict(W-S,S)
        print("latitude knot",L,H,Z,W,S,inv(W),inv(S))
        return inv(W),inv(S)
    w0,s0=band(low)
    w1,s1=band(high)
    strict(s0-w0,s1-s0,t-s1)
    # Centered spatial active band RA1-RA4.
    tau=R(36)/100
    slope=tau*(da-r*db)*radius/2
    base=tau*(ell[0]+db*M[0])
    top=base+slope*(one/3-cut)
    Hiso=radius*(one/3-cut)/2
    print("active base slope top",base,slope,top)
    print("active Hiso and yields",Hiso,inv(M[0]),inv(M[0]-r*Hiso))
    strict(inv(M[0])-tau,one/3-cut,cut-V)
    def active(key,amount,lo,hi):
        dim=cut+(amount-base)/slope
        def risk_at(x):
            return ((1-q(x))*(1+cut*x)/(dim+cut*x)+4*(1+cut*x)/(1-dim))/(tau*q(V))
        def derivative(x):
            return -2*x*(1+cut*x)/(dim+cut*x)+cut*(dim-1)*(1-q(x))/q(dim+cut*x)+4*cut/(1-dim)
        if lo<hi:
            strict(derivative(R(lo)/100000),-derivative(R(hi)/100000))
            a0=lo*D//100000
            a1=hi*D//100000
            for n in range(45):
                mid=(a0+a1)//2
                sign=derivative(R(mid,mid))
                if sign.l>0:
                    a0=mid
                elif sign.h<0:
                    a1=mid
                else:
                    break
            worst=R(a0,a1)
        else:
            worst=R(lo)/100000
            if lo<0:
                strict(-derivative(worst))
            else:
                near(dim,one/3)
        H=radius*(dim-cut)/2
        C=c[0]-bc*M[0]+(bc*r-ac)*H
        G=g[0]-bg*M[0]+(bg*r-ag)*H
        loads=scale([H,M[0]-r*H,C,G],tau)
        strict(*[1-i for i in loads])
        print("active",key,"D b risk",dim,worst,risk_at(worst),"loads",*loads)
    active("floor",base,-13300,-13300)
    active("low",R(3302)/10000,-13300,-13300)
    active("middle",R(3304)/10000,-8620,-8618)
    active("isotropic",top,0,0)
    print("PASS")


if __name__=="__main__":
    main()
