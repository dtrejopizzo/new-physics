"""Matched Zak laws, calibrated hinges and off-rate gaps. No external input.
Interval arithmetic and reduced table from phase 015 spatial.py.
"""
from math import isqrt, comb
from fractions import Fraction as Q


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


def power(x,n):
    check(n>=0,"integer exponent")
    result=R(1)
    for _ in range(n):
        result=result*x
    return result


def atan(x):
    # Alternating bound with first omitted term, used only on [0,.5].
    check(0<=x.l<=x.h<=D//2,"arctangent")
    a=R(0)
    for j in range(60):
        a=a+(-1)**j*power(x,2*j+1)/(2*j+1)
    return a+R(0,(power(x,121)/121).h)


PI=16*atan(R(1)/5)-4*atan(R(1)/239)
T=R(11)/25
EPS=R(4)/5


def orbital():
    # a=(1-z^2)^(3/2)P.  (a')^2=(1-z^2)Q^2.
    def product(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i+j]+=x*y
        return c
    def integral(a):
        check(all(n==0 for n in a[1::2]),"even")
        return sum(Q(n,i+1) for i,n in enumerate(a))
    A=[1,0,-1]
    P=[1,0,-15,0,24]
    B=[0,-33,0,171,0,-168]
    a2=product(product(A,A),product(A,product(P,P)))
    weights=product(A,product(B,B))
    moments=[]
    for j in range(5):
        m=4*integral(weights)
        moments.append(R(m.numerator)/m.denominator)
        weights=product(weights,a2)
    print("energy moments",*moments)
    k=power(EPS,2)
    factor=sum(q*power(k,i) for i,q in enumerate(moments[:4]))
    factor=factor+moments[4]*power(k,4)/(1-k)
    extra=power(R(512)/351,2)*k*factor/4
    split=R(3)*17/64+power(R(512)/351,2)*5/4
    check(split.h<346*D//100,"envelope remainder")
    bound=17*PI*PI/13+split+extra
    print("energy extra upper expression",extra,"bound",bound,"ceiling",4*PI*PI)
    check(bound.h<(4*PI*PI).l,"kinetic ceiling")


def compact(row,name):
    # On a cap write x=A*s-B*r and z=B*s+A*r, r=sqrt(1-s*s)cos(theta).
    length1=length(row[1:])
    R0=V*length1
    d=-row[0]/R0
    check(0<d.l<d.h<D,"offset")
    A,B=[c/length1 for c in row[1:]]
    def avg(m,n):
        acc=R(0)
        for i in range(m+1):
            for j in range(n+1):
                if (i+j)%2:
                    continue
                h=(i+j)//2
                c=power(A,m-i+j)*power(B,n-j+i)*((-1)**i)
                c=c*comb(m,i)*comb(n,j)*comb(2*h,h)/4**h
                for k in range(h+1):
                    w=m+n-2*h+2*k
                    # Integral (s-d) s^w ds on [d,1]
                    term=(1-power(d,w+2))/(w+2)-d*(1-power(d,w+1))/(w+1)
                    acc=acc+c*((-1)**k*comb(h,k))*term
        return R0*acc/2
    a=avg(0,0)
    delta=sum(c*(4*avg(3,i)+3*avg(1,i+2)-3*avg(1,i))
              for i,c in ((0,1),(2,-15),(4,24)))
    prior=(1+row[0]/length1)/2
    print(name,"direction",A,B,"threshold",d,"prior",prior)
    print(name,"base",a,"variation",delta,"tilted",a+EPS*delta)
    print(name,"success",1-prior+T*a/length1,1-prior+T*(a+EPS*delta)/length1)
    check((a-R0*(1-d)*(1-d)/4).l<=0<=(a-R0*(1-d)*(1-d)/4).h,"polar")
    return a,delta


def sector(h,c):
    radius=V*root(R(2)/3)*length(h[1:])
    d=-h[0]/radius
    sine=root(1-d*d)
    alpha=PI/2-atan(d/sine)
    sin3=3*sine-4*power(sine,3)
    cap=(alpha+c*sin3/3)/PI
    H=radius*(sine-d*alpha+c*d*power(sine,3)/3)/PI
    return H,T*cap


def main():
    def coord(n):
        return R(n*(D//10**19),(n+1)*(D//10**19)) if n else R(0)
    rows = [[coord(x) for x in row] for row in RAW]
    for j in (2,3):
        rows[j] = scale(rows[j],2)
    F,A,B,C,G = [row[:3] for row in rows]
    sF,sA,sB,sC,sG = (row[4] for row in rows)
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
    orbital()
    H,dH=compact(h,"H")
    Z,dZ=compact(z,"Z")
    check(dH.l>0 and dZ.h<0,"opposite variations")
    for w in [R(0),R(86)/100,R(99)/100]:
        decisions=[]
        for row in (h,z):
            x=V*row[1]*root(1-w*w)
            for s in (1,-1):
                a=row[0]+s*V*row[2]*w
                d=x*x-a*a
                check(d.l>0 or d.h<0,"strict")
                if d.l>0:
                    check(a.l>0 or a.h<0,"nonzero partial kernel")
                decisions.append(int(d.l>0))
        print("partial cuts",w,*decisions)
        check(decisions==([1]*4 if w.l==0 else [1,0,0,0] if w.l<9*D//10 else [0]*4),"cut")
    ell=dot([sF,sC,sG],[f[0],c[0],g[0]])
    def low(H,name):
        a=T*H
        b=T*(M[0]-r*H)
        values=[a,b,T*c[0]-ac*a-bc*b,T*g[0]-ag*a-bg*b]
        price=T*ell+da*a+db*b
        direct=dot(values,[sA,sB,sC,sG])
        check((price-direct).l<=0<=(price-direct).h,"off price")
        check(min(q.l for q in values)>0 and max(q.h for q in values)<D,"interior")
        print(name,"loads",*values)
        print(name,"price",price)
        return price,values
    def curve(H,Z,name):
        W=M[0]-r*H
        S=W-u*(H-Z)
        phi=g[0]-ag*Z
        gamma=phi-bg*S
        t1,t2,t3=inv(W),inv(S),(1+bg)/phi
        check(T.h<t1.l<t1.h<t2.l<t2.h<t3.l<t3.h<ETA.l and (gamma*t3).h<D,"active endpoint")
        print(name,"t breaks",t1,t2,t3,"q max",t3/ETA,"endpoint off",t3*(ell+da*Z)+db)
        price=low(H,name)[0]
        return price,t3
    p0,m0=curve(H,Z,"base")
    p1,m1=curve(H+EPS*dH,Z+EPS*dZ,"compact")
    print("compact gaps",p1-p0,m1-m0)
    check((p1-p0).l>0 and (m1-m0).l>0,"compact gaps")
    # In the intermediate overlap base is on branch 3 and compact on 2.
    S1=M[0]-(r+u)*(H+EPS*dH)+u*(Z+EPS*dZ)
    S0=M[0]-(r+u)*H+u*Z
    t_cross=inv(S1-u*EPS*dZ)
    early=(p1-p0)/T
    late=da*EPS*dZ
    check(inv(M[0]-r*(H+EPS*dH)).h<inv(S0).l and
          inv(S0).h<t_cross.l<t_cross.h<inv(S1).l and inv(S1).h<m0.l,"crossing")
    print("crossing",t_cross,"early slope shift",early,"late",late,"gap t=.55",late*11/20)
    tests=[]
    for name,amp in (("plus",R(2)/3),("minus",-R(8)/15)):
        moment,mass=sector(h,amp)
        print(name,"H",moment,"cap",mass,"bias gain",T*moment/length(h[1:]))
        price,loads=low(moment,name)
        counts=[]
        for q in loads:
            n=q*(2**20)
            k=(n.l+D//2)//D
            check(2*n.h<(2*k+1)*D and 2*n.l>(2*k-1)*D,"rounding")
            counts.append(k)
        print(name,"counts",*counts)
        # Cap load vector for U on this sector law, projected order w,x,z.
        axis=scale(h[1:],inv(length(h[1:])))
        directional=(T*moment-h[0]*mass)/length(h[1:])
        target=[mass]+scale(axis,directional)
        ca=T*moment
        cb=dot(target,M)-r*ca
        cc=dot(target,c)-ac*ca-bc*cb
        caploads=[ca,cb,cc,R(0)]
        def rounded(x):
            n=x*2**20
            k=(n.l+D//2)//D
            check(2*n.h<(2*k+1)*D and 2*n.l>(2*k-1)*D,"nearest")
            return k
        check(all(x.l>0 for x in caploads[:3]) and
              all((y-x).l>0 for x,y in zip(caploads[1:],loads[1:])),"cap feasibility")
        for q,row in zip(target,zip(A,B,C,G)):
            e=dot(caploads,row)-q
            check(e.l<=0<=e.h,"cap effect")
        print(name,"cap counts",*[rounded(x) for x in caploads])
        print(name,"cap +/-",mass+directional,mass-directional,"off",dot(caploads,[sA,sB,sC,sG]))
        tests.append([price,mass])
    dp,dm=sub(*tests)
    print("sector gaps",dp,dm)
    check(dp.l>123*D//100000 and dm.h< -235*D//10000,"sector lower bounds")
    print("PASS")


if __name__=="__main__":
    main()
