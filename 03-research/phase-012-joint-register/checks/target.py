"""Joint rotor laws on the two-rail electron code. No external inputs."""
from fractions import Fraction as Q
from math import factorial, pi, sin, cos, exp, sqrt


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


def bessel(k,a):
    # I_k(a), a=1,2. After j=39 all successive ratios are < 1/2.
    def term(j):
        return Q(a,2)**(k+2*j)/(factorial(j)*factorial(j+k))
    return R(sum(term(j) for j in range(40)))+R(0,R(2*term(40)).h)


def exact():
    p = [orbital(1),orbital(3)]
    m = [moments(row,130) for row in p]
    gram = [[dot(row,t[:32])+ERR for row in p] for t in m]
    check(gram[0][0].l>0 and det(*gram).l>0,'independent restrictions')
    mass = ETA*(gram[0][0]+gram[1][1])/2
    print('aperture Gram 11,13,33',gram[0][0],gram[0][1],gram[1][1])
    print('centre nonfailure mass',mass,'failure',1-mass)
    # On the demodulated even range, sea Gram = gram/2 - band.
    z = R(21)/20
    spec = [[x*y for x,y in zip(cosine(PI*z,64),row)] for row in m]
    band = [[z*dot(row,moments(other,32))+ERR for other in spec] for row in spec]
    gap = [[x-y*Q(14,100) for x,y in zip(row,g)] for row,g in zip(band,gram)]
    check(gap[0][0].l>0 and det(*gap).l>0,'sea ceiling')
    print('sea gap 11,13,33',gap[0][0],gap[0][1],gap[1][1],'det',det(*gap))
    c = (3,40)
    def quadratic(matrix):
        return dot(c,[dot(c,row) for row in matrix])
    sea = R(1)/2-quadratic(band)/quadratic(gram)
    check(sea.l>355*D//1000 and sea.h<36*D//100,'example quotient')
    print('sea fraction restricted (3,40)',sea)
    rows = []
    for j in range(19):
        poly = cosine(PI*j,260)
        rows.append([dot(poly,v)+ERR for v in m])
    a,b = rows[:2]
    check(det(a,b).h<0,'block orientation')
    print('row 0',*a,'row 1',*b)
    print('block determinant',det(a,b))
    centre = ETA*(dot(a,a)+dot(b,b))/4
    diff = -ETA*det(a,b)/2
    print('adjacent centre',centre,'plus minus difference',diff)
    print('adjacent plus',centre+diff/2,'minus',centre-diff/2)
    partial = R(0)
    for j in range(18):
        d = det(rows[j],rows[j+1])
        check(d.h<0,'determinant sign')
        partial = partial-d
    tail = Q(32,6*17**6)
    tv = ETA*(partial+R(0,R(tail).h))/2
    check((diff-tv*Q(993,1000)).l>0,'retained contrast')
    print('adjacent full TV',tv,'best sign success',(1+tv)/2)
    normal = bessel(0,2)
    print('first angular harmonics',PI/8,bessel(1,2)/normal)
    modes = range(-17,18)
    c = {j:bessel(abs(j),1) for j in modes}
    weights = {j:[c[j]*x for x in rows[abs(1+j)]] for j in modes}
    # I_k(1) <= 2*2^(-k)/k!, so both omitted tails together are below tau.
    tau = Q(8,2**18*factorial(18))
    error = R(8*(2*tau+tau*tau)).h
    remainder = R(-error,error)
    vm = ETA*sum(dot(v,v) for v in weights.values())/(2*normal)+remainder
    cross = sum(det(weights[j],weights[k])/(k-j)
                for j in modes for k in modes if j<k and (k-j)%2)
    vm_diff = -4*ETA*cross/(PI*normal)+remainder
    check(vm_diff.l>0 and (vm-vm_diff/2).l>0,'von Mises sign')
    print('von Mises centre',vm,'plus minus difference',vm_diff)
    print('von Mises plus',vm+vm_diff/2,'minus',vm-vm_diff/2)
    return (centre,diff,vm,vm_diff),sea

def diagnostic(n):
    # Direct time-domain amplitudes. y=2s and lambda=sin(alpha)^2.
    def sinc(x):
        return sin(pi*x)/(pi*x) if x else 1.0
    def amp(y,j):
        return sinc(y-j/2)+sinc(y+j/2)
    def weight(i):
        return (1 if i in (0,n) else 4 if i%2 else 2)/(3*n)
    points = range(n+1)
    times = [2*i/n-1 for i in points]
    ph = [complex(cos(pi*y),sin(pi*y)) for y in times]
    norm = sqrt(sum(weight(i)*exp(2*v.real) for i,v in enumerate(ph)))
    # Sharp Fermi edge via the time-domain sine kernel for a real envelope.
    g = [3*amp(y,1)+40*amp(y,3) for y in times]
    w = [weight(i)*v for i,v in enumerate(g)]
    gamma = 1.05
    kernel = [gamma*sinc(2*gamma*i/n) for i in points]
    sea = 0.5-sum(u*v*kernel[abs(i-j)] for i,u in enumerate(w)
                  for j,v in enumerate(w))/sum(u*v for u,v in zip(g,w))
    out = []
    for sign in (1,-1):
        f = [weight(i)*complex(amp(y,1),sign*amp(y,3))/sqrt(2)
             for i,y in enumerate(times)]
        adj = vm = 0.
        for block in (-1,1):
            # Negative block covers the upper semicircle in both experiments.
            z = [x*(p if block>0 else p.conjugate()) for x,p in zip(f,ph)]
            a,b = (sum(z),sum(f)) if block<0 else (sum(f),sum(z))
            for i in points:
                theta = pi*(i/n+int(block>0))
                w = weight(i)/2
                h = complex(cos(theta),-sin(theta))
                signal = sum(y*exp((p*h).real) for y,p in zip(z,ph))/norm
                vm += w*abs(signal)**2
                for j in points:
                    alpha = pi*j/(2*n)
                    signal = a*cos(alpha)+b*sin(alpha)*h
                    adj += w*weight(j)*pi/2*sin(2*alpha)*abs(signal)**2
        out.append((0.8*adj,0.8*vm))
    (a,b),(c,d) = out
    return ((a+c)/2,a-c,(b+d)/2,b-d),sea


enclosures,sea = exact()
for n in (64,128,256):
    events,control = diagnostic(n)
    errors = [abs(x.l/D-y) for x,y in zip(enclosures,events)]
    print('direct Simpson panels',n,'largest deviation times 10^9',format(max(errors)*1e9,'.2f'))
    check(max(errors)<2/(n**4),'direct control')
    print('sea sine kernel panels',n,'deviation times 10^9',format(abs(sea.l/D-control)*1e9,'.2f'))
    check(abs(sea.l/D-control)<100/n**4,'sea control')
