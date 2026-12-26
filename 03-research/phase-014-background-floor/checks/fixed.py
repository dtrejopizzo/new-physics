"""Certified full-record minimum for MIXED. Standalone.
Interval arithmetic and orbital quadrature adapted from phase 012 target.py.
Calibration endpoints are from phase 013 experiments/mixed.txt, final table.
"""
from fractions import Fraction as Q
from math import factorial, isqrt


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


def atan_inv(n):
    def term(j):
        return Q((-1)**j,(2*j+1)*n**(2*j+1))
    return R(sum(term(j) for j in range(100)))+R(0,R(term(100)).h)


PI = 16*atan_inv(5)-4*atan_inv(239)
ETA = R(4)/5
check(3*D<PI.l<PI.h<22*D//7,'Machin')
check(5**64*10**44<factorial(64) and 57**260*10**60<factorial(260),'remainders')
ERR = R(-D//10**41,D//10**41)


def cosine(z,n):
    # Coefficients of the even powers.
    row = [R(1)]
    for k in range(2,n,2):
        row.append(-row[-1]*z*z/(k*(k-1)))
    return row


def moments(poly,n):
    # Integral on [-1,1] against y^(2k) dy/2.
    return [sum(x/(2*k+2*j+1) for j,x in enumerate(poly)) for k in range(n)]


def orbital(j):
    return [2*x*t for x,t in zip(cosine(PI,64),moments(cosine(PI*j/2,64),32))]


def dot(u,v):
    check(len(u)==len(v),'dot')
    return sum(x*y for x,y in zip(u,v))


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


# w dx dz dy off in units 10^-19. Each nonzero entry runs through
# the next grid point. Zero y components and reflections hold exactly.
RAW = (
    (281995202655169934, -85722922755551184, 267940877442438620, 0, 615703569513009),  # 111
    (996921326858425982, -189963575638941361, 804823913507154565, 0, 157227723837455162),  # 110
    (709143642394625031, -86081598049650347, 270619809191361400, 120566074501587745, 387521850923883987),  # 101
    (2132410109160848900, 349106148556226649, -88685538568656148, 568490499054759029, 2143592159066902321),  # 100
    (906914986220494616, -235904272163095192, -340046192608087283, 0, 1150424315107508935),  # 001
)
V = R(133)/1000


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


def dual(u,v,w):
    a,b,c = cross(v,w),cross(w,u),cross(u,v)
    factor = R(1)/dot(u,a)
    return [scale(row,factor) for row in (a,b,c)]


def floor_value(row):
    return row[0]-V*length(row[1:])


def target():
    poly = [orbital(j) for j in (1,3)]
    mom = [moments(row,130) for row in poly]
    gram = [[dot(row,t[:32])+ERR for row in poly] for t in mom]
    r = []
    for j in range(19):
        p = cosine(PI*j,260)
        r.append([dot(p,t)+ERR for t in mom])
    a,b = gram[0]
    d = gram[1][1]
    return [ETA*(a+d)/2,V*ETA*b,V*ETA*(a-d)/2],r


def ind(form):
    return V*V*dot(form[1:],form[1:])-form[0]*form[0]


def quadratic(form,x):
    a,b = x
    return form[0]*(a*a+b*b)+V*(2*form[1]*a*b+form[2]*(a*a-b*b))


def block(form,x,y,positive=True):
    # Pair of blocks j,-1-j. For an indefinite form compute the positive part.
    trace = quadratic(form,x)+quadratic(form,y)
    if not positive:
        return ETA*trace/2
    h = det(x,y)
    delta = ind(form)*h*h
    check(delta.l>0,'indefinite block')
    gap = root(trace*trace+4*delta)
    eigen = (trace+gap)/2
    check(eigen.l>0,'top eigenvalue')
    return ETA*eigen*eigen/(2*gap)


def main():
    def coord(n):
        return R(n*(D//10**19),(n+1)*(D//10**19)) if n else R(0)
    rows = [[coord(x) for x in row] for row in RAW]
    for j in (2,3):
        rows[j] = scale(rows[j],2)
    F,A,B,C,G = [row[:3] for row in rows]
    sF,sA,sB,sC,sG = (row[4] for row in rows)
    by,cy = rows[2][3],rows[3][3]
    f,c,g = dual(F,C,G)
    af,ac,ag = [dot(p,A) for p in (f,c,g)]
    bf,bc,bg = [dot(p,B) for p in (f,c,g)]
    residual_a = sA-dot([af,ac,ag],[sF,sC,sG])
    residual_b = sB-dot([bf,bc,bg],[sF,sC,sG])
    print('A in basis',af,ac,ag)
    print('B in basis',bf,bc,bg)
    print('A and B penalties',residual_a,residual_b)
    check(all(z.l>0 for z in (af,ac,bf,bc,bg,by,cy,residual_a,-residual_b)),
          'orientations')
    check((-ag).l>8*D//100,'cap scale')
    M,N = scale(f,R(1)/bf),scale(g,R(1)/bg)
    U = scale(g,R(1)/ag)
    fc,cc = sub(f,scale(U,af)),sub(c,scale(U,ac))
    floors = [floor_value(p) for p in (f,fc,c,cc,sub(c,scale(M,bc)))]
    margins = [by-bc*cy]+[floor_value(scale(p,cy)+[R(1)]) for p in (c,cc)]
    print('pointwise floors f fcap c ccap c-bcM',*floors)
    print('transverse gain and two margins',*margins)
    check(all(z.l>0 for z in floors+margins),'positive allocation')
    L,r = target()
    print('target w vdx vdz',*L)
    # The two central blocks alone provide the required B allocation.
    supply = (block(M,*r[:2],positive=False)-block(sub(M,N),*r[:2])
              +block(scale(N,-1),*r[:2]))
    print('central B supply',supply,'fraction',R(1)/supply)
    check(supply.l>D,'exhaustion')
    # Tail certificate for the positive part of -g, before division by -ag.
    check(g[0].l>2*D and g[1].h<0 and g[2].h<0 and
          0<ind(g).l<=ind(g).h<D,'tail sign and scale')
    core = [block(scale(g,-1),x,y)/(-ag) for x,y in zip(r,r[1:])]
    tail = R(Q(5*2*12**4,8*8*15*17**15))
    abar = sum(core)+R(0,tail.h)
    print('central A',core[0],'next pair',core[1])
    print('A tail below 1e-15',tail.h<D//10**15)
    check(tail.h<D//10**15,'tail')
    print('mandatory A integral',abar)
    h0 = [dot(p,L)-b for p,b in zip((f,c,g),(bf,bc,bg))]
    h = sub(h0,scale([af,ac,ag],abar))
    print('integrated relaxation F C G',*h0)
    print('achieved F C G',*h)
    check(all(0<z.l<=z.h<D for z in h+h0+[abar]),'row capacities')
    relaxed = dot(h0,[sF,sC,sG])+sB
    correction = residual_a*abar
    optimum = relaxed+correction
    print('integrated LP',relaxed)
    print('directional surcharge',correction)
    print('exact-law minimum',optimum)
    check(correction.l>2*D//10**7 and optimum.h-optimum.l<D//10**13,'strict gap')
    print('PASS')


if __name__=='__main__':
    main()
