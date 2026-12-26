"""Independent real-time check of the phase 014 table and charged allocation.
Adapted from phase 013 temporal.py. No file reads or imported local code.
"""
from math import acos, cos, fsum, log, pi, sin, sqrt

TABLE = (
    (133220,178492,-855467,-461264,23798,-67768,-4632,-21409,-6067,-8562,-4531,-3906,-3051,-1990,-1944,-1108,-1129,-647,-441,-333,692),
    (-440644,698544,-143161,373842,-295399,120389,-152494,82961,-94275,61554,-62885,46722,-44040,36070,-31907,28332,-23600,22720,-17411,18801,-10963),
    (550880,679339,316793,-140539,251808,-73790,136973,-66320,87297,-54918,59286,-44462,42079,-35882,30829,-29147,23023,-23994,17103,-20247,10682),
)
TAU = 491479
V = .133
THREE = range(3)


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def legendre(n, z):
    a, b = 1.0, z
    for k in range(2, n + 1):
        a, b = b, ((2 * k - 1) * z * b - (k - 1) * a) / k
    return b, n * (a - z * b) / (1 - z*z)


def grid(n):
    """Legendre roots by Newton. Map each positive and negative root to (0,1)."""
    require(n % 2 == 0, 'even order')
    points = []
    for k in range(1, n//2 + 1):
        z = cos(pi * (k - 0.25) / (n + 0.5))
        for _ in range(15):
            p, dp = legendre(n, z)
            z -= p/dp
            if abs(p/dp) < 3e-16:
                break
        else:
            raise ArithmeticError('Legendre root convergence')
        _, dp = legendre(n, z)
        w = 1 / ((1 - z*z) * dp*dp)
        points.extend([((1-z)/2, w), ((1+z)/2, w)])
    xs, ws = zip(*sorted(points))
    require(abs(fsum(ws) - 1) < 1e-13 and min(ws) > 0, 'quadrature mass')
    return xs, ws


def csum(values):
    values = list(values)
    return complex(fsum(z.real for z in values), fsum(z.imag for z in values))


def inner(f, g, ws):
    return csum(a.conjugate() * b * w for a, b, w in zip(f, g, ws))


def sea(f, g, xs, ws):
    """Double quadrature. The diagonal gets weight w_i^2/2 by symmetry."""
    a, da = f
    b, db = g
    left = [z.conjugate() for z in a]
    def row(i):
        off = csum(ws[j] * (left[i]*b[j] - left[j]*b[i]) / (xs[i] - xs[j])
                   for j in range(i))
        diag = 0.5 * ws[i] * (da[i].conjugate() * b[i] - left[i] * db[i])
        return ws[i] * (off + diag)
    pv = csum(row(i) for i in range(len(xs)))
    return 0.5 * inner(a, b, ws) + 1j / (2*pi) * pv


def sinc(x):
    return sin(pi*x) / (pi*x) if x else 1.0


def profile(j, s):
    y = 2*s - 1
    angle = pi * 21/20 * y
    return complex(cos(angle), -sin(angle)) * (sinc(y-j/2) + sinc(y+j/2))


def dot(a,b):
    return fsum(x*y for x,y in zip(a,b))


def norm(v):
    return sqrt(dot(v,v))


def verify(a,b,reason,tol=1e-11):
    require(len(a)==len(b) and max(abs(x-y) for x,y in zip(a,b))<tol,reason)


def samples(rows,xs,ws):
    basis = []
    for row in rows:
        require(len(row)==21,'sine count')
        modes = [(pi*k,a*sqrt(2)/1e6*(1 if k%2 else 1j))
                 for k,a in enumerate(row,1)]
        pair = ([csum(c*sin(z*s) for z,c in modes) for s in xs],
                [csum(c*z*cos(z*s) for z,c in modes) for s in xs])
        for prev in basis:
            overlap = inner(prev[0],pair[0],ws)
            pair = [[a-overlap*b for a,b in zip(u,v)] for u,v in zip(pair,prev)]
        size = sqrt(inner(pair[0],pair[0],ws).real)
        require(size>1e-8,'dependent sines')
        basis.append([[a/size for a in u] for u in pair])
    x,y,z = basis
    def mix(c):
        return [[(a+c*b)/sqrt(2) for a,b in zip(u,v)] for u,v in zip(x,y)]
    gates = mix(1j),mix(-1j),z
    for j in THREE:
        for k in THREE:
            require(abs(inner(gates[j][0],gates[k][0],ws)-int(j==k))<1e-11,'Gram')
    return gates


def cumulative_matrix(xs,ws):
    """Integrate the degree n-1 Gauss interpolant from 0 to each node."""
    n = len(xs)
    basis = []
    for x in xs:
        z = 2*x-1
        p = [1.,z]
        for k in range(2,n+1):
            p.append(((2*k-1)*z*p[-1]-(k-1)*p[-2])/k)
        basis.append(p)
    result = []
    for x,p in zip(xs,basis):
        row = [x]+[(p[k+1]-p[k-1])/2 for k in range(1,n)]
        result.append([w*dot(row,t[:n]) for w,t in zip(ws,basis)])
    verify([fsum(row) for row in result],xs,'integrating one')
    verify([dot(row,xs) for row in result],[x*x/2 for x in xs],'integrating time')
    return result


def prices(gates,eta,ws,H):
    # R and R' include the carrier. D = I - diag(eta) + integral_0^s RR*.
    r,rp = [[[sqrt(t)*z.conjugate() for z in g[j]]
             for g,t in zip(gates,eta)] for j in (0,1)]
    products = [[u*v.conjugate() for u,v in zip(r[a],r[b])]
                for a in THREE for b in range(a+1)]
    wterms,cterms = [],[]
    for k,row in enumerate(H):
        d0,d10,d1,d20,d21,d2 = [csum(h*y for h,y in zip(row,f)) for f in products]
        d0,d1,d2 = [z.real+1-t for z,t in zip((d0,d1,d2),eta)]
        # Cholesky factor of the Hermitian D.
        l0 = sqrt(d0)
        l10,l20 = d10/l0,d20/l0
        l1 = sqrt(d1-abs(l10)**2)
        l21 = (d21-l20*l10.conjugate())/l1
        l2 = sqrt(d2-abs(l20)**2-abs(l21)**2)
        def quadratic(values):
            u = values[0][k]/l0
            v = (values[1][k]-l10*u)/l1
            w = (values[2][k]-l20*u-l21*v)/l2
            return abs(u)**2+abs(v)**2+abs(w)**2
        wterms.append(quadratic(r))
        cterms.append(quadratic(rp)-wterms[-1]**3/4)
    m = dot(ws,wterms)
    require(abs(m+fsum(log(1-t) for t in eta))<1e-8,'coupling energy')
    c = dot(ws,cterms)
    return [m,c,sqrt(m+(5/(112*pi))**2*c)]


def probabilities(A,T,state):
    # All zero signal amplitudes for the source-off control.
    h = [x*state[0]+y*state[1] for x,y in T]
    M = [[A[i][j]+h[i]*h[j].conjugate() for j in THREE] for i in THREE]
    a,b,c = [M[i][i].real for i in THREE]
    u,v,w = M[0][1],M[0][2],M[1][2]
    ab,ac,bc = a*b-abs(u)**2,a*c-abs(v)**2,b*c-abs(w)**2
    abc = a*bc-b*abs(v)**2-c*abs(u)**2+2*(u*w*v.conjugate()).real
    out = [1-a-b-c+ab+ac+bc-abc,c-ac-bc+abc,b-ab-bc+abc,bc-abc,
           a-ab-ac+abc,ac-abc,ab-abc,abc]
    require(min(out)>-1e-11 and abs(fsum(out)-1)<1e-11,'word probabilities')
    return out


def inverse_columns(matrix):
    ident = [[float(i==j) for i in THREE] for j in THREE]
    a = [row+unit for row,unit in zip(matrix,ident)]
    for j in THREE:
        k = max(range(j,3),key=lambda i:abs(a[i][j]))
        a[j],a[k] = a[k],a[j]
        require(abs(a[j][j])>1e-12,'singular basis')
        a[j] = [x/a[j][j] for x in a[j]]
        for i in THREE:
            if i!=j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    inverse = [row[3:] for row in a]
    columns = list(zip(*inverse))
    for col,unit in zip(columns,ident):
        verify([dot(row,col) for row in matrix],unit,'right inverse',1e-10)
    for row,unit in zip(inverse,ident):
        verify([dot(row,col) for col in zip(*matrix)],unit,'left inverse',1e-10)
    return columns


def fmt(values):
    return ' '.join(f'{x:.10f}' if abs(x)>=5e-11 else '0.0000000000'
                    for x in values)


def projection(rails,xs,ws,j):
    mode = [complex(cos(phi),-sin(phi))
            for phi in (2*pi*(j+1.05)*(x-.5) for x in xs)]
    u = [inner(mode,rail,ws) for rail in rails]
    require(max(abs(v.imag) for v in u)<1e-11,'real rotor columns')
    return [v.real for v in u]


def angular(rows,order):
    """Mean of positive part (one row) or min(M,positive N) (two rows).
    Each row gives a*(1-t)+b*t+c*sqrt(t*(1-t))*cos(angle).
    Split in t when a boundary begins or stops cutting an angle circle.
    """
    pair = len(rows)==2
    edges = [rows[-1]]
    if pair:
        edges.append([x-y for x,y in zip(*rows)])
    points = [0.,1.]
    for a,b,c in edges:
        q = (b-a)**2+c*c
        w = c*c-2*a*(b-a)
        disc = w*w-4*q*a*a
        if disc>0:
            for sign in (1,-1):
                t = (w+sign*sqrt(disc))/(2*q)
                if 0<t<1:
                    points.append(t)
    points = sorted(set(points))

    def mean(t):
        def line(row):
            a,b,c = row
            return a*(1-t)+b*t, c*sqrt(t*(1-t))
        cuts = [0.,pi]
        for edge in edges:
            a,b = line(edge)
            if abs(a)<abs(b):
                cuts.append(acos(-a/b))
        cuts.sort()
        u,v = line(rows[-1])
        if pair:
            m,n = line(rows[0])
        total = 0.
        for start,stop in zip(cuts,cuts[1:]):
            center = cos((start+stop)/2)
            value = u+v*center
            if value<=0:
                continue
            a,b = (m,n) if pair and m+n*center<value else (u,v)
            total += a*(stop-start)+b*(sin(stop)-sin(start))
        return total/pi

    xs,ws = order
    return fsum(w*(end-start)*pi/2*sin(pi*x)*
                mean(start+(end-start)*sin(pi*x/2)**2)
                for start,end in zip(points,points[1:]) for x,w in zip(xs,ws))


def allocation(raw,off,target,rails,xs,ws,pairs,order):
    groups = ((7,),(6,),(5,3),(4,2),(1,))
    F,A,B,C,G = [[fsum(raw[i][k] for i in part) for k in (0,1,3)]
                 for part in groups]
    by,cy = raw[5][2]-raw[3][2],raw[4][2]-raw[2][2]
    f,c,g = dual = inverse_columns([F,C,G])
    af,ac,ag = [dot(h,A) for h in dual]
    bf,bc,bg = [dot(h,B) for h in dual]
    require(min(af,ac,-ag,bf,bc,bg,by,cy)>0,'basis orientation')
    cap = [z/ag for z in g]
    M,N = [z/bf for z in f],[z/bg for z in g]

    def less(u,k,v):
        return [x-k*y for x,y in zip(u,v)]

    def floor(u):
        return u[0]-V*norm(u[1:])
    fc,cc = less(f,af,cap),less(c,ac,cap)
    margins = [floor(h) for h in (f,fc,c,cc,less(c,bc,M))]
    margins += [by-bc*cy]+[floor([cy*x for x in h]+[1.]) for h in (c,cc)]
    require(min(margins)>0,'directional feasibility')

    def form(h,x,y):
        def bilinear(u,v):
            a,b = u
            d,e = v
            return dot(h,[a*d+b*e,V*(a*e+b*d),V*(a*d-b*e)])
        return [bilinear(x,x),bilinear(y,y),2*bilinear(x,y)]

    columns = [projection(rails,xs,ws,j) for j in range(pairs+1)]
    for j in range(1,pairs+1):
        verify(columns[j],projection(rails,xs,ws,-j),'rotor reflection')
    rule = grid(order)
    terms = [.8*angular([form(cap,x,y)],rule) for x,y in zip(columns,columns[1:])]
    a = fsum(terms)
    supply = .8*angular([form(h,*columns[:2]) for h in (M,N)],rule)
    require(supply>1,'central B supply')

    # B saturated. Recover the other three loads from the total target.
    w,x,y,z = target
    total = [w,V*x,V*z]
    loads = [dot(h,less(less(total,1,B),a,A)) for h in dual]
    require(min(loads+[a])>0 and max(loads+[a])<1,'capacities')
    k = [0.,loads[2],loads[1],1.,loads[1],1.,a,loads[0]]
    verify([dot(k,col) for col in zip(*raw)],[w,V*x,V*y,V*z],'decoded totals')
    price = dot(k,off)
    print('angular order',order,'rotor pairs',pairs)
    print('margins',fmt(margins))
    print('B supply, A central and A beyond central',fmt([supply,terms[0],fsum(terms[1:])]))
    print('loads 000 through 111',fmt(k))
    print('off report',fmt([price]))
    return margins+[supply,terms[0],fsum(terms[1:])]+k+[price]


def trial(xs,ws,H,rails,target,pairs,order):
    gates = samples(TABLE,xs,ws)
    eta = (.8,.8,TAU/1e6)
    costs = prices(gates,eta,ws,H)
    A = [[sqrt(eta[i]*eta[j])*sea(gates[i],gates[j],xs,ws)
          for j in THREE] for i in THREE]
    require(max(abs(A[i][j]-A[j][i].conjugate()) for i in THREE for j in THREE)
            <1e-11,'Hermitian sea')
    T = [[sqrt(t)*inner(g[0],rail,ws) for rail in rails] for g,t in zip(gates,eta)]
    h = 1/sqrt(2)
    states = [(h,h),(h,-h),(h,1j*h),(h,-1j*h),(1,0),(0,1)]
    pure = [probabilities(A,T,c) for c in states]
    off = probabilities(A,T,(0,0))
    extra = probabilities(A,T,(2/3,(1+2j)/3))
    raw = []
    for p in zip(*pure):
        means = [(p[i]+p[i+1])/2 for i in (0,2,4)]
        verify(means,[means[0]]*3,'mixed centre')
        d = [(p[i]-p[i+1])/2 for i in (0,2,4)]
        require(means[0]>=norm(d)-1e-11,'positive word')
        raw.append([fsum(means)/3]+d)
    verify(extra,[dot(row,(1,4/9,8/9,-1/9)) for row in raw],'oblique input')
    for i,j in ((0,0),(1,1),(2,4),(3,5),(6,6),(7,7)):
        w,x,y,z = raw[j]
        verify(raw[i]+[off[i]],[w,x,-y,z,off[j]],'word reflection')
    floors = [row[0]-norm(row[1:]) for row in raw]
    require(min(floors+off)>0,'strict positivity')
    require(costs[2]<2,'RMS feasibility')
    print('third',TAU,'millionths. m C RMS',fmt(costs))
    print('word floors 000 through 111',fmt(floors))
    for tag,line in zip(('x+','x-','y+','y-','z+','z-','off'),pure+[off]):
        print(tag,'000 through 111',fmt(line))
    for i,row in enumerate(raw):
        print(f'{i:03b} w dx dy dz',fmt(row))
    data = allocation(raw,off,target,rails,xs,ws,pairs,order)
    return costs+off+sum(raw,[])+sum(pure,[])+floors+data


def run(n,pairs,order):
    xs,ws = grid(n)
    one = (1.,)*n
    require(abs(sea((one,(0.,)*n),(xs,one),xs,ws)-(.25-1j/(4*pi)))<1e-11,
            'sea orientation')
    H = cumulative_matrix(xs,ws)
    rails = [[profile(j,x) for x in xs] for j in (1,3)]
    a,b = [inner(f,f,ws).real for f in rails]
    c = inner(*rails,ws)
    target = [.4*(a+b),.8*c.real,-.8*c.imag,.4*(a-b)]
    print('order',n,'nonfailure target w dx dy dz',fmt(target))
    return target+trial(xs,ws,H,rails,target,pairs,order)


if __name__=='__main__':
    low,high = run(192,18,32),run(288,24,64)
    verify(low,high,'orders',1e-8)
    print('PASS two orders, time sea, drive, raw laws, symmetries and allocation')
