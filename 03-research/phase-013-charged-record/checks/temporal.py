"""Three-counter time control. Integer inputs copied from mixed.py.
Grid, principal-value integration and signal profiles from phase 012 direct.py.
No other file is used at run time.
"""
from math import cos, fsum, log, pi, sin, sqrt

PULSES = (
    (35804, 286220, -766023, -557635, 122842, -53112, 25218, -15599, 10916, -5905, 6563, -2628, 4576, -1341, 3439, -768, 2722, -470, 2295, -275, 2356),
    (-303946, 775810, -109458, 470400, -170140, 154000, -51562, 92950, -21305, 61827, -9979, 43545, -4968, 31976, -2418, 24263, -842, 18921, 564, 15137, 3785),
    (840578, 439248, 243182, -13667, 113356, -89008, 70838, -72723, 41074, -55579, 25085, -42376, 16155, -32727, 10780, -25705, 7212, -20564, 4369, -16794, 77),
)
THIRD = 504819
REFLECTED = (
    (44589, 274290, -769436, -553736, 147417, -32772, 30348, -7005, 13760, -1542, 8454, -147, 5924, 200, 4440, 262, 3487, 260, 2885, 271, 2786),
    (-309892, 791691, -100899, 449478, -169549, 138975, -48870, 85366, -19689, 57064, -9046, 40234, -4431, 29520, -2126, 22354, -725, 17381, 515, 13848, 3362),
    (828265, 445378, 264097, -39967, 100169, -112530, 66096, -82383, 37574, -60001, 22621, -44534, 14426, -33830, 9547, -26289, 6306, -20873, 3701, -16953, -364),
)
SECOND_T = 491346

MIXED = (
    (35173, 291960, -769579, -548551, 132912, -39969, 26969, -9618, 12092, -2610, 7479, -593, 5316, 26, 4053, 213, 3243, 269, 2743, 304, 2756),
    (-307636, 779994, -92483, 467743, -172337, 146972, -50232, 89233, -20333, 59408, -9373, 41835, -4612, 30709, -2229, 23291, -773, 18148, 534, 14496, 3570),
    (834762, 442373, 253480, -26991, 106397, -101157, 68639, -77558, 39399, -57698, 23890, -43347, 15311, -33187, 10174, -25934, 6764, -20685, 4040, -16869, -126),
)
MIXED_T = 497556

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


def group(row):
    return [row[6]+row[7],row[4],row[2],row[1]]


def inverse_columns(matrix):
    ident = [[float(i==j) for i in range(4)] for j in range(4)]
    a = [row+unit for row,unit in zip(matrix,ident)]
    for j in range(4):
        k = max(range(j,4),key=lambda i:abs(a[i][j]))
        a[j],a[k] = a[k],a[j]
        require(abs(a[j][j])>1e-12,'singular group')
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(4):
            if i!=j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    inverse = [row[4:] for row in a]
    columns = list(zip(*inverse))
    for col,unit in zip(columns,ident):
        verify([dot(row,col) for row in matrix],unit,'right inverse',1e-10)
    for row,unit in zip(inverse,ident):
        verify([dot(row,col) for col in zip(*matrix)],unit,'left inverse',1e-10)
    return columns


def fmt(values):
    return ' '.join(f'{x:.10f}' if abs(x)>=5e-11 else '0.0000000000'
                    for x in values)


def trial(pulses,third,V,xs,ws,H,rails,target):
    gates = samples(pulses,xs,ws)
    eta = (.8,.8,third/1e6)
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
    rows = list(map(list,zip(*(group(col) for col in zip(*raw)))))
    cols = inverse_columns(rows)
    require(all(col[0]>0 for col in cols),'origin outside hull')
    radii = [col[0]/norm(col[1:]) for col in cols]
    loads = [dot(col,[target[0]]+[V*d for d in target[1:]]) for col in cols]
    vmax = min(radii)
    require(vmax>V and min(loads)>0 and max(loads)<1,'full yield')
    endpoint = [dot(col,[target[0]]+[vmax*d for d in target[1:]]) for col in cols]
    source_off = dot(group(off),loads)
    print('third',third,'millionths. m C RMS',fmt(costs))
    print('off 000 through 111',fmt(off))
    for tag,row in zip(('11*','100','010','001'),rows):
        print(tag,'w dx dy dz',fmt(row))
    print('radii',fmt(radii))
    print('maximum cone visibility',fmt([vmax]))
    print(f'loads at v={V} q=1',fmt(loads))
    print('loads at cone limit',fmt(endpoint))
    print('off report',fmt([source_off]))
    return (costs+off+sum(raw,[])+sum(pure,[])+radii+loads+endpoint+[source_off])


def run(n):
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
    data = target[:]
    for pulses,t,v in ((PULSES,THIRD,.134),(REFLECTED,SECOND_T,.1328),(MIXED,MIXED_T,.133)):
        data.extend(trial(pulses,t,v,xs,ws,H,rails,target))
    return data


if __name__=='__main__':
    low,high = run(192),run(288)
    verify(low,high,'orders',1e-8)
    print('PASS two orders, time sea, word laws, group inverse and drive checks')
