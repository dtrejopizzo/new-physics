"""Spatial allocation and score certificate. Arithmetic from phase 014 fixed.py.
Charged entries in units of 10^-19 from 014 certificate.txt, with exact y parity.
No input files or numerical dependencies.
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


def floor_value(row):
    return row[0]-V*length(row[1:])


def main():
    def coord(n):
        return R(n*(D//10**19),(n+1)*(D//10**19)) if n else R(0)
    rows = [[coord(x) for x in row] for row in RAW]
    for j in (2,3):
        rows[j] = scale(rows[j],2)
    F,A,B,C,G = [row[:3] for row in rows]
    sF,sA,sB,sC,sG = (row[4] for row in rows)
    by,cy = rows[2][3],rows[3][3]
    f,c,g = basis(F,C,G)
    af,ac,ag = [dot(p,A) for p in (f,c,g)]
    bf,bc,bg = [dot(p,B) for p in (f,c,g)]
    residual_a = sA-dot([af,ac,ag],[sF,sC,sG])
    residual_b = sB-dot([bf,bc,bg],[sF,sC,sG])
    def add(x,y):
        return [a+b for a,b in zip(x,y)]
    def near(x,y=0):
        check(max((x-y).h,(y-x).h)<D//10**13,'agreement')
    def pos(x):
        return R(max(0,x.l),max(0,x.h))
    def inv(x):
        return R(1)/x
    def hp(x):
        # Mass, mean and first direction moment of a positive part on S^2.
        norm = length(x[1:])
        k = -x[0]/(V*norm)
        check(-D<k.l<=k.h<D,'proper cut')
        cap = [(1-k)/2]+scale(x[1:],(1-k*k)/(4*norm))
        a = dot(x, [cap[0]]+scale(cap[1:],V))
        near(a,V*norm*(1-k)*(1-k)/4)
        return cap,a,V*x[1]*(2-3*k+k*k*k)/12
    da,db = residual_a,residual_b
    r,u = af/bf,-ag/bg
    M,N = scale(f,inv(bf)),scale(g,inv(bg))
    h = scale(sub(M,N),inv(r+u))
    j = sub(M,scale(h,r))
    k = sub(sub(c,scale(h,ac)),scale(j,bc))
    z = scale(g,inv(ag))
    cc = sub(c,scale(z,ac))
    floors = [floor_value(row) for row in
              (f,sub(f,scale(z,af)),c,cc,sub(c,scale(M,bc)),j)]
    ky = add(scale(k,cy),scale(j,by))
    floors += [floor_value(scale(p,cy)+[R(1)]) for p in (c,cc)]
    floors += [floor_value(ky+[R(1)]),by-bc*cy,bc*r-ac]
    check(min(x.l for x in floors)>0,'all directions')
    check(min(x.l for x in [af,ac,-ag,bf,bc,bg,by,cy,da,-db-da/u])>0,'signs')
    print('M',*M,'N',*N)
    print('h',*h,'z',*z)
    print('r u da db',r,u,da,db)
    print('margins',*floors)
    hcap,h1,xh = hp(h)
    zcap,a0,xz = hp(z)
    w = M[0]-r*h1
    b0 = M[0]-(r+u)*h1+u*a0
    near(h1-a0,(w-b0)/u)
    gamma = g[0]-ag*h1-bg*w
    phi = g[0]-ag*a0
    near(gamma,phi-bg*b0)
    t1,t2 = inv(w),inv(b0)
    t3 = (1+bg)/phi
    check(0<t1.l<t1.h<t2.l<t2.h<t3.l<t3.h<ETA.l and (gamma*t3).h<D,'order')
    check(0<a0.l<a0.h<h1.l,'nonempty cuts')
    print('a0 h1 b0 w',a0,h1,b0,w)
    print('gamma phi',gamma,phi)
    print('probabilities',t1,t2,t3)
    print('yield thresholds',t1/ETA,t2/ETA,t3/ETA)
    # Any even-in-y zero-mean law on the sphere. Bound E[h]+ by the chord.
    habs = -floor_value(scale(h,-1))/2
    tlim = (1+bg)/g[0]
    safe = [tlim*habs,tlim*f[0]-bf,tlim*c[0]-bc,
            tlim*(c[0]-bc*M[0]+(bc*r-ac)*habs)]
    check(max(x.h for x in safe)<D and (M[0]-r*habs).l>0,'uniform budgets')
    print('general A F Ccap Cfree ceilings',*safe)
    prices = [sF,sA,sB,sC,sG]
    ell = [dot([sF,sC,sG],col) for col in zip(f,c,g)]
    l0 = add(ell,scale(M,db))
    l1 = add(l0,scale(h,da-r*db))
    l2 = sub(ell,scale(M,da/u))
    l3 = add(ell,scale(z,da))
    scores = [l0,l1,l2,l3,ell]
    for i,x in enumerate(scores):
        print('score',i,*x)
        for y in scores[:i]:
            check(length(sub(x,y)).l>D//1000,'distinct scores')
    def price(p,q):
        return R(max(p.l,q.l),max(p.h,q.h))
    dual = []
    for i,o in [(0,1),(2,3),(4,3)]:
        a,b = scores[i],scores[o]
        penalty = sum(pos(price(dot(a,x),dot(b,x))-s)
                      for x,s in zip((F,A,B,C,G),prices))
        value = a[0]+hp(sub(b,a))[1]
        dual.append((value,penalty))
        print('dual slope q and intercept',ETA*value,-penalty)
    near(dual[0][1],0)
    near(dual[1][1],-db-da/u)
    near(dual[2][1],-db)
    for i,t in enumerate((t1,t2)):
        near(t*(dual[i][0]-dual[i+1][0]),dual[i][1]-dual[i+1][1])
    check(dual[0][0].h<dual[1][0].l<dual[1][0].h<dual[2][0].l,'slope order')
    def aggregate(t,a,b):
        return [t*f[0]-af*a-bf*b,a,b,t*c[0]-ac*a-bc*b,t*g[0]-ag*a-bg*b]
    def result(t,ix):
        b = t*w if ix==0 else R(1)
        a = [t*h1,t*a0+(b-t*b0)/u,t*a0][ix]
        loads = aggregate(t,a,b)
        check(all(x.l>-D//10**13 and x.h<D+D//10**13 for x in loads),'loads')
        rate = dot(prices,loads)
        single = t*ell[0]+db*minimum(t*M[0],R(1))
        near(rate,t*dual[ix][0]-dual[ix][1])
        check((rate-single).l>D//10000,'strict one-score gap at probe')
        print('at q',t/ETA,'cost',rate,'single',single,'gap',rate-single)
        print('loads F A B C G',*loads)
        print('risk success',1-t*V*V/9,R(1)/2+t*V/4)
    def minimum(x,y):
        return -price(-x,-y)
    for t,ix in [(ETA*2/5,0),(ETA*9/20,0),(t1,0),(ETA*3/5,1),
                 (t2,1),(ETA*7/10,2),(t3,2)]:
        result(t,ix)
    ts = (1+bg)/g[0]
    check(ts.l>t3.h and ts.h<ETA.l and inv(M[0]).h<t1.l,'single-score domain')
    print('one-score transition and endpoint',inv(M[0])/ETA,ts/ETA)
    for t in (inv(M[0]),ts):
        check(max(x.h for x in aggregate(t,R(0),R(1)))<D+D//10**13,'one-score loads')
        check(min(x.l for x in aggregate(t,R(0),R(1)))>-D//10**13,'one-score signs')
    # Electronic test, q=0.45. One common word order F A B C G.
    t = ETA*9/20
    def rnd(z):
        x,y = ((2**20*k+D//2)//D for k in (z.l,z.h))
        check(x==y and 0<=x<=2**20,'cutoff')
        return x
    def card(tag,total,ev):
        counts = [(rnd(x),rnd(y)) for x,y in zip(ev,total)]
        check(all(x<=y for x,y in counts),'ordered cutoffs')
        print(tag,'counts',counts)
        print(tag,'off',dot(ev,prices),dot(total,prices))
    good = aggregate(t,t*h1,t*w)
    other = aggregate(t,t*a0,R(0))
    check(all(0<x.l and x.h<D for x in other if x.h),'rival charges')
    for name,zload,first in [('optimal',good,[R(0),xh,V*M[1]/3-r*xh,
              V*c[1]/3-ac*xh-bc*(V*M[1]/3-r*xh),
              V*g[1]/3-ag*xh-bg*(V*M[1]/3-r*xh)]),
              ('rival',other,[V*f[1]/3-af*xz,xz,R(0),V*c[1]/3-ac*xz,V*g[1]/3-ag*xz])]:
        card(name,zload,[(x+t*y)/2 for x,y in zip(zload,first)])
    phase = [hcap[0]]+scale(hcap[1:],V)
    vcap = scale(phase,t)
    items = [R(0),dot(h,vcap),dot(j,vcap),dot(k,vcap),R(0)]
    card('active cap',good,items)
    print('cap effect w x z',*vcap)
    for r0,p0 in zip(zip(*[x[:3] for x in rows]),vcap):
        near(dot(items,r0),p0)
    near(dot(prices,good),dot(l0,[t,R(0),R(0)])+dot(sub(l1,l0),vcap))
    # Equal centre mass to the full temporal law, using JT4.
    mt = R(4478144847856633*(D//10**16),4478144847856634*(D//10**16))
    check(mt.h<t1.l,'matched mass')
    print('equal centre yield and off',mt/ETA,mt*dual[0][0])
    # Conditioning bounds for the small finite comparisons at q=0.45.
    def norm1(x):
        return sum(R(0,max(abs(y.l),abs(y.h))) for y in x)
    for x in (l0,l1):
        check(norm1(x).h<233*D//100,'two-score norm')
    check(norm1(ell).h<218*D//100,'price norm')
    def inverse_bounds(a,b,c):
        return [norm1(a),norm1(b),norm1(c)+inv(cy)]
    allinv = inverse_bounds(f,g,c)
    capinv = inverse_bounds(h,j,k)
    restinv = inverse_bounds(M,sub(g,scale(M,bg)),sub(c,scale(M,bc)))
    check(max(x.h for x in allinv)<35*D,'total inverse')
    check(max(x.h for x in capinv+restinv)<40*D,'cap inverses')
    for i in [1,2,3]:
        check(D//10<items[i].l<=items[i].h<3*D//10,'cap loads')
    for i in [2,3,4]:
        check((good[i]-items[i]).l>D//5 and good[i].h<79*D//100,'outside')
    alt = aggregate(t,R(0),R(94)/100)
    check(alt[0].l>21*D//1000 and alt[0].h<22*D//1000,'F reserve')
    check(all(39*D//100<alt[i].l<=alt[i].h<44*D//100 for i in [3,4]),'reserves')
    check(dot(alt,prices).h<330597*D//10**6,'single trial')
    print('total comparison F C G cost',alt[0],alt[3],alt[4],dot(alt,prices))
    print('inverse ceilings 35 40 score ceilings 2.18 2.33')
    print('PASS')


if __name__=='__main__':
    main()
