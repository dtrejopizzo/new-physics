"""Phase 017. BR2 rows and interval arithmetic as used in phase 016.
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
            p=w*2**20
            k=(p.l+D//2)//D
            check(2*p.h<(2*k+1)*D and 2*p.l>(2*k-1)*D and 0<=k<=2**20,'round')
            result.append(k)
        return result
    def law(x,a,b,d,e):
        return [dot(f,x)-af*a-bf*b,a,b+d,b-d,dot(c,x)-ac*a-bc*b+e,
                dot(c,x)-ac*a-bc*b-e,dot(g,x)-ag*a-bg*b]
    def table(name,l1,l2,a,b,off,show):
        total=[x+y for x,y in zip(l1,l2)]
        # Exact equalities from the allocations (B full, second G vanishes).
        near(l2[6],0)
        l2[6]=R(0)
        total[6]=l1[6]
        for i in (2,3):
            near(total[i],1)
            total[i]=R(1)
        if name.endswith("skew"):
            for row,i,value in [(l1,2,1),(l2,2,0),(l1,5,0)]:
                near(row[i],value)
                row[i]=R(value)
            total[5]=l2[5]
        # Any tiny intervals at 0 or 1 are structural equalities proved in the memos.
        for x in l1+l2+total:
            check(x.l>=-D//10**11 and x.h<=D+D//10**11,'loads '+name+' '+str(x))
        price=dot(total,[sF,sA,sB/2,sB/2,sC/2,sC/2,sG])
        near(price,off+da*a+db*b)
        print(name,'cost',off+da*a+db*b)
        if show:
            print(name,'first',*cutoffs(l1))
            print(name,'total',*cutoffs(total))
        return price
    def narrow(n):
        return R(n*(D//10**16),(n+1)*(D//10**16))
    gram=(9700940527700345,-457423444130659,1494421591941238)
    g11,g13,g33=map(narrow,gram)
    m=(g11+g33)*2/5
    mx,mz=4*g13/5,(g11-g33)*2/5
    x0=[m,mx*V,mz*V]
    y0=[R(1),mx/m,mz/m]
    print("JT4 mass mean",m,*y0[1:])
    def timecase(name,x1,x2,Y,control):
        p,s=x1[0],x2[0]
        a0=dot(z,x2)
        if not control:
            near(a0,target)
            a0=target
        k=(by+cy*dot(c,x1)-Y)/den
        off=dot(ell,x0)
        strict(p,s,Y,-dot(h,x1),dot(M,x1)-1,-dot(g,x2),dot(h,x2),k,1-k)
        print(name,"summary",dot(h,x2)/m,a0/m,"loads",a0,k,"mass",p,s,"Y",Y)
        print(name,"rows",*x1,*x2)
        print(name,"checks",-dot(h,x1),dot(M,x1),-dot(g,x2))
        M1=dot(M,x1)
        J2=dot(M,x2)-r*dot(h,x2)
        print(name,"M J",M1,J2,"switch",inv(M1+J2),inv(M1),kappa/(M1-k+kappa))
        a=a0+(1-k)/u
        e=dot(c,x1)-bc*k
        one=law(x1,R(0),k,1-k,e)
        two=law(x2,a,1-k,k-1,-e)
        near(one[5],0)
        near(two[-1],0)
        near(by*(1-k)+cy*e,Y)
        strict(one[0],one[3],one[4],one[6],two[0],two[1],two[3],two[4],two[5],
               1-one[0]-two[0],1-a,1-one[4]-two[4],1-one[6])
        cost=table(name+" skew",one,two,a,R(1),off,control)
        print(name,"F C G",one[0]+two[0],one[4]+two[4],one[6])
        one=law(x1,R(0),R(1),R(0),R(0))
        two=law(x2,a0,R(0),R(0),R(0))
        strict(one[0],one[4],one[6],two[0],two[4]-Y/cy,1-Y/by,
               1-one[0]-two[0],1-a0,1-one[4]-two[4],1-one[6])
        comp=table(name+" mirror",one,two,a0,R(1),off,control)
        print(name,"F C G",one[0]+two[0],one[4]+two[4],one[6])
        print(name,"gap",da*(1-k)/u)
        near(cost-comp,da*(1-k)/u)
    n1=[-R(3)/4,root(R(159)/400)]
    lam=(1-dot(y0[1:],y0[1:]))/(dot(sub(n1,y0[1:]),sub(n1,y0[1:]))+R(1)/25)
    p=m*lam/(1+lam)
    x1=[p]+scale(n1,p*V)
    x2=sub(x0,x1)
    for row in (x1,x2):
        near(q(row[0]*V),q(row[1])+q(row[2])+q(p*V/5))
    timecase("AT",x1,x2,p*V/5,True)
    central=(9482880979825124,589092347300554,1848839308339187,-2672441661696326)
    x,y,w,j=map(narrow,central)
    def quad(x,y):
        return h[0]*(q(x)+q(y))+V*(2*h[1]*x*y+h[2]*(q(x)-q(y)))
    sdet=q(h[0])-q(V)*(q(h[1])+q(h[2]))
    unit=q(w)+q(j)
    tr=quad(x,y)+quad(w,j)
    det=sdet*q(x*j-y*w)
    diff=root(q(tr)-4*det)
    hlow=ETA*q(tr+diff)/(8*diff)
    cf=sdet*unit/quad(w,j)
    ptr=(g11*q(j)+g33*q(w)-2*g13*w*j-q(x*j-y*w))/unit
    hhigh=hlow+ETA*cf*ptr/2
    print("rotor H",hlow,hhigh,"Q",quad(w,j)/unit,cf,ptr)
    strict(-quad(w,j),cf,2-cf,ptr,hlow-R(3798)/10000,R(3799)/10000-hhigh)
    # Split the total success effect into two pure directions of opposite y.
    # Work in coordinates mass, mass*n_x, mass*n_z.
    target=R(114633409995250023*10**101,114633409995370761*10**101)
    hlin=[h[0],V*h[1],V*h[2]]
    zlin=[z[0],V*z[1],V*z[2]]
    lin=[m,-mx,-mz]
    rhs=[R(hlow.l,hhigh.h),target,(q(m)-q(mx)-q(mz))/2]
    mat=list(zip(hlin,zlin,lin))
    invmat=basis(*mat)
    b=[dot(row,rhs) for row in invmat]
    for line,entry in zip((hlin,zlin,lin),rhs):
        near(dot(line,b),entry)
    mass,x,zp=b
    Y=V*root(q(mass)-q(x)-q(zp))
    x2=[mass,V*x,V*zp]
    x1=sub(x0,x2)
    near(q(x1[0])*q(V)-q(x1[1])-q(x1[2]),q(Y))
    timecase("rotor",x1,x2,Y,False)
    # Balanced T projections for the temporal mean.
    cap=sub(c,scale(M,bc))
    j=sub(M,scale(h,r))
    def affine(row,mu):
        return row[0]+(mu[1]*row[1]+mu[2]*row[2])*V
    margins=[]
    for row,yy in ((M,R(3)/2),(j,R(3)/2),(scale(cap,cy/by),R(3)/2-V/by)):
        margins.append(row[0]+2*y0[2]-length([row[1]*V,row[2]*V-2,yy]))
    hm=affine(h,y0)
    Hmax=(hm+root(q(hm)+q(V)*dot(h[1:],h[1:])*(1-q(y0[1])-q(y0[2]))))/2
    Wmin=affine(M,y0)-r*Hmax
    strict(*margins,m*Wmin-1)
    print("mean T margins",*margins,"Hmax",Hmax,"mWmin",m*Wmin)
    print("mean loads",*[dot(k,x0) for k in [f,c,g,M,h,z]])
    # AP1-3.  All coordinates are in order w,x,z,y.
    X1=[R(1),-V*4/5,R(0)]
    X2=[R(1),V*4/5,R(0)]
    Y=V*3/5
    beta=(cy*dot(c,X1)-Y)/den
    m1=dot(M,X1)
    n2=dot(N,X2)
    j2=dot(j,X2)
    g1=dot(g,X1)
    lp=(g1-bg*beta)/(1+bg*kappa)
    lr=2*g[0]/(1+bg)
    l1=(m1-beta)/kappa
    l2=(j2+beta)/(1-kappa)
    sign=da*(m1+j2)/u+db*(beta+j2)
    order=[l1,m1+j2,l2,R(4),m1+n2,lp,lr,R(5)/2]
    strict(*[x-y for x,y in zip(order,order[1:])])
    strict(kappa,1-kappa,beta,m1-beta,dot(N,X1)-m1,n2,dot(M,X2)-n2,
           j2-n2,lp*(1-kappa)-beta-n2,sign-R(19)/10000)
    print("AP M N J",m1,n2,j2,"kappa beta",kappa,beta)
    print("AP order",*order)
    print("AP masses",*[2*inv(v) for v in order[:7]])
    print("AP sign",sign)
    ranges=[(2830,3580),(527,814),(268,622),(317,465),(2110,2270),
            (527,819),(-465,-319),(-1,640),(-1,720)]
    def pair(L,b1,b2,show):
        a2=(b2-n2)/u
        c1=dot(c,X1)-bc*b1
        c2=dot(c,X2)-ac*a2-bc*b2
        d1=(Y-cy*c1)/by
        e2=(by*b2-Y)/cy
        v1=law(X1,R(0),b1,d1,c1)
        v2=law(X2,a2,b2,-b2,e2)
        out=[b1,b2,a2,c1,c2,d1,e2,v1[0],v2[0]]
        for w,(lo,hi) in zip(out,ranges):
            check(1000*w.l>lo*D and 1000*w.h<hi*D,'AP bound '+str(w))
        check(max(-v1[0].l,-v2[0].l)<D//10**13,'structural F')
        strict(b1-d1,c2+e2,c2-e2)
        near(v2[-1],0)
        for word,x,y in zip(("111","110","101","011","100","010","001"),v1,v2):
            check(min(x.l,y.l,(L-x-y).l)>-D//10**12,word)
        price=(2*ell[0]+da*a2+db*(b1+b2))/L
        if show:
            print("AP trial law 1",*v1)
            print("AP trial law 2",*v2)
            print("AP first",*cutoffs(scale(v1,inv(L))))
            print("AP total",*cutoffs(scale([x+y for x,y in zip(v1,v2)],inv(L))))
        else:
            print("AP bounds",*out)
        return price
    pair(lp,kappa*lp+beta,lp*(1-kappa)-beta,False)
    pair(l1,m1,j2,False)
    for name,L in (("trial",R(4)),("peak",m1+n2)):
        k=kappa*L+beta
        paired=pair(L,k,L-k,name=="trial")
        reflected=(2*ell[0]+da*(L-m1-n2)/u+db*L)/L
        gap=da*(m1-k)/(u*L)
        near(gap,paired-reflected)
        print("AP",name,"prices",paired,reflected,"gap",gap)
    # Three-state utility and a discontinuity in slope jumps on the h=0 circle.
    Q=scale([cy*x for x in c]+[R(-1)],inv(den))
    norm2=dot(h[1:],h[1:])
    n=scale(h[1:],-h[0]/(V*norm2))
    w=root(1-dot(n,n))
    xy=[R(1)]+scale(n,V)
    near(dot(h,xy),0)
    for line in (M+[R(0)],N+[R(0)],Q):
        strict(R(50)-line[0]-length(line[1:]))
    jumps=[dot(Q,xy+[V*w*s])-dot(M,xy) for s in (1,-1)]
    strict(-jumps[0],jumps[1])
    print("ATN Q",*Q,"crossing",*n,w,"differences",*jumps)
    print("PASS")


if __name__=="__main__":
    main()
