"""Phase 022. BR2 and JT4 interval data, arithmetic and basic score checks
from phase 019 checks/precision.py. No external inputs or random sampling.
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
    ell=[dot(q,[sF,sC,sG]) for q in zip(f,c,g)]
    def q(a):
        return a*a
    def strict(*xs):
        for x in xs:
            check(x.l>0,'nonpositive '+str(x))
    def near(a,b):
        d=a-b
        check(d.l<=0<=d.h,'identity')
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
    costs=[sF,sA,sB/2,sB/2,sC/2,sC/2,sG]
    charged=[]
    for i,row in enumerate(rows):
        for sign in ((1,-1) if i in (2,3) else (1,)):
            k=2 if i in (2,3) else 1
            charged.append([row[0]/k,row[1]/k,row[2]/k,row[3]*sign/k])
    for temporal in (True,False):
        mode='time' if temporal else 'space'
        mu=m if temporal else [zero,zero]
        if temporal:
            pos=[(zero,one),(three/2,-one/2),(-three/2,-one/2)]
            rays=[scale(d,b*x)+[b*y] for x,y in pos]
        else:
            cs,sn=R(12)/13,R(5)/13
            rays=[scale([(i*cs-j*sn)*x+(i*sn+j*cs)*y for x,y in zip(axis,crossaxis)]+[R(i*j)],V/three)
                  for i in (1,-1) for j in (1,-1)]
        k=len(rays)
        points=[[r*s+x for r,x in zip(w,mu+[zero])] for s in (1,-1) for w in rays]
        weight=t/(2*k)
        def upper(x):
            if x.h<0:
                return zero
            strict(x)
            return x
        H=sum(upper(hinges(p)[0]) for p in points)/(2*k)
        S=dot(M,[one]+mu)-(r+u)*H
        W=dot(M,[one]+mu)-r*H
        print(mode,'H tS tW',H,t*S,t*W)
        if temporal:
            strict(t*S-1)
        else:
            strict(1-t*W)
        split=one/8 if temporal else R(3)/4
        baseline,delta=[],[]
        for p in points:
            xx=[one]+p[:2]
            Y=p[2]
            hh=upper(dot(h,xx))
            if temporal:
                aa=zero
                bb=(dot(M,xx)-(r+u)*hh)/(t*S)
            else:
                aa=hh
                bb=dot(M,xx)-r*hh
            base=law(xx,aa,bb,zero,zero)
            near(dot(p,p),q(V))
            if temporal:
                strict(-dot(z,xx))
            shift=law([zero,zero,zero],zero,zero,split*Y/by,(1-split)*Y/cy)
            baseline.append(scale(base,weight))
            delta.append(scale(shift,weight))
        for group in (delta[:k],delta[k:]):
            for col in zip(*group):
                near(sum(col),zero)
        for j in range(k):
            for x,y in zip(delta[j],delta[j+k]):
                near(x+y,zero)
        def effect(rule):
            return [dot(rule,v) for v in zip(*charged)]
        for i,p in enumerate(points):
            hh=upper(hinges(p)[0])
            near(dot(costs,delta[i]),zero)
            for qsign in (1,-1,0):
                rule=[v+qsign*w for v,w in zip(baseline[i],delta[i])]
                for col,w in enumerate(rule):
                    if not temporal and (col==0 or (col==6 and hh.l>0)):
                        near(w,zero)
                    elif not temporal and col==1 and hh.h==0:
                        near(w,zero)
                    elif temporal and col==1:
                        near(w,zero)
                    else:
                        strict(w)
                for val,trg in zip(effect(rule),[one]+p[:2]+[qsign*p[2]]):
                    near(val,weight*trg)
        for j in range(k):
            for val,trg in zip(effect([x+y for x,y in zip(baseline[j],baseline[j+k])]),[one]+mu+[zero]):
                near(val,t*trg/k)
        for group in (baseline[:k],baseline[k:]):
            for val,trg in zip(effect([sum(w) for w in zip(*group)]),[one]+mu+[zero]):
                near(val,t*trg/2)
        total=[sum(col) for col in zip(*baseline)]
        for i,x in enumerate(total):
            if not temporal and i==0:
                near(x,zero)
            elif temporal and i in (2,3):
                near(x,one)
            else:
                check(x.l>=0 and x.h<D,'capacity')
        price=dot(total,costs)
        if temporal:
            near(price,t*lt+db)
            strict(R(37)/100-price)
        else:
            near(price,t*(ell[0]+da*H+db*W))
            strict(R(42)/100-price)
        print(mode,'loads',*total)
        print(mode,'price',price)
        # Matrix rank, isotropy and posterior sensitivity
        ref=[d+[zero],[zero,zero,one]] if temporal else [axis+[zero],crossaxis+[zero],[zero,zero,one]]
        for i,u0 in enumerate(ref):
            near(sum(dot(p,u0) for p in rays),zero)
            for j,v0 in enumerate(ref):
                value=sum(dot(p,u0)*dot(p,v0) for p in rays)/k
                near(value,(b2/2 if temporal else q(V)/3) if i==j else zero)
        contrast=2*t*b/3 if temporal else t*V/three
        print(mode,'plus and minus', (t+contrast)/2,(t-contrast)/2,'contrast',contrast)
        for frac in (one,one/2,one/4):
            risk=((1+a)/t*(2*(1+inv(q(frac)))/b2+(1-t-t*a)/q(a))
                  if temporal else 3*(2+inv(q(frac)))*inv(t*q(V)))
            print(mode,'inverse attenuation',inv(frac),'risk',risk)
        # Digital realization. Floors of the common part and nearest signed increments.
        L=2**24
        def down(p):
            lo,hi=(L*p.l)//D,(L*p.h)//D
            if lo!=hi:
                check(p.l<=0<=p.h and hi==0,'ambiguous floor')
                return 0
            return lo
        def nearest(p):
            return down(p+one/(2*L))
        B0=[[down(p) for p in row] for row in baseline]
        unit=weight*(b/2 if temporal else V/three)
        raw_step=[nearest(p*unit) for p in law([zero,zero,zero],zero,zero,split/by,(1-split)/cy)]
        sy=([2,-1,-1] if temporal else [1,-1,-1,1])
        sy=sy+[-s for s in sy]
        ticks=[sum(col) for col in zip(*B0)]
        check(max(ticks)<=L,'digital load')
        def signs(seq):
            return [sum(v if s>0 else -v for v,s in zip(col,sy)) for col in zip(*seq)]
        print(mode,'digital total',*ticks)
        print(mode,'digital steps',*raw_step)
        for j,row in enumerate(B0):
            print(mode,'base',j,*row)
        Poff=dot([R(n)/L for n in ticks],costs)
        check(Poff.h<=price.h and price.h-Poff.l<2*k*D//L,'digital price')
        print(mode,'digital price',Poff)
        for active in (0,1):
            seq=[[a0+active*s*x for a0,x in zip(bas,raw_step)] for bas,s in zip(B0,sy)]
            check(min(map(min,seq))>=0,'negative digital count')
            test=effect([R(n)/L for n in signs(seq)])[3]
            if active:
                strict(test-R(25)/1000)
            else:
                near(test,zero)
            for i,row in enumerate(seq):
                for j,n in enumerate(row):
                    err=R(n)/L-(baseline[i][j]+active*delta[i][j])
                    strict(R(2)/L+err,R(2)/L-err)
            print(mode,'digital contrast',active,test)
        # With threshold .0125 and drift .001, Hoeffding exponent > 6.6
        exponent=100000*q(R(115)/10000)/2
        lower,term=one,one
        for j in range(1,24):
            term=term*exponent/j
            lower+=term
        strict(lower-700)
    print('PASS')


if __name__=='__main__':
    main()
