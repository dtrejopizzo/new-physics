"""Phase 018 independent numerical check. Binary64, no external inputs.

Use direct time quadrature at two orders as in phase 014 direct.py.
The table here uses ordinary normalized real sines. Charge words are
111,110,101,011,100,010,001 followed by the vetoed 000. The coordinates
are x,z,y and already contain the visibility for target effects.
"""
from itertools import combinations
from math import cos, fsum, log, pi, sin, sqrt
from random import Random

GATES = (
    (-3j, -4-1j, 2-1j, -2),
    (-3, 4j, -1j, -2),
    (-2-3j, -4j, -4+3j, 3-4j),
)
ETA = (.8, .8, .3)
V = .133
THREE = range(3)
WORDS = (7, 6, 5, 3, 4, 2, 1, 0)
CENTER = (0., 0., 0.)
NEIGHBORS = (0, 1, 3, 4)


def check_seed():
    """Replay the selected candidate's draw. No RNG in the quadrature."""
    rng = Random(1801)
    for _ in range(17880):
        h = [[complex(rng.randint(-4,4), rng.randint(-4,4)) for k in range(4)]
             for j in THREE]
    gates = tuple(tuple(z.conjugate()*(1 if k%2==0 else 1j)
                        for k,z in enumerate(row)) for row in h)
    require(gates == GATES,'seed and gate convention')
    print('seed 1801 trial 17879 ordinary sine gates checked')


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
        require(len(row)==4,'sine count')
        modes = [(pi*k,a*sqrt(2))
                 for k,a in enumerate(row,1)]
        pair = ([csum(c*sin(z*s) for z,c in modes) for s in xs],
                [csum(c*z*cos(z*s) for z,c in modes) for s in xs])
        for prev in basis:
            overlap = inner(prev[0],pair[0],ws)
            pair = [[a-overlap*b for a,b in zip(u,v)] for u,v in zip(pair,prev)]
        size = sqrt(inner(pair[0],pair[0],ws).real)
        require(size>1e-8,'dependent sines')
        basis.append([[a/size for a in u] for u in pair])
    gates = basis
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


def fmt(values):
    return ' '.join(f'{v:.10f}' if abs(v)>=5e-11 else '0.0000000000' for v in values)


def run(n):
    xs,ws = grid(n)
    one = (1.,)*n
    require(abs(sea((one,(0.,)*n),(xs,one),xs,ws)-(.25-1j/(4*pi)))<1e-11,
            'sea orientation')
    rails = [[profile(j,x) for x in xs] for j in (1,3)]
    a,b = [inner(f,f,ws).real for f in rails]
    c = inner(*rails,ws)
    require(abs(c.imag)<1e-11,'temporal phase')
    rotor = (V*2*c.real/(a+b),V*(a-b)/(a+b),0.)
    gates = samples(GATES,xs,ws)
    m,energy,rms = prices(gates,ETA,ws,cumulative_matrix(xs,ws))
    bound = m+(5/(112*pi))**2*(sum(t/(1-t)*inner(d,d,ws).real
                                 for (_,d),t in zip(gates,ETA))-m**3/4)
    require(rms**2<bound<3.718,'CD2')
    A = [[sqrt(ETA[i]*ETA[j])*sea(gates[i],gates[j],xs,ws)
          for j in THREE] for i in THREE]
    require(max(abs(A[i][j]-A[j][i].conjugate()) for i in THREE for j in THREE)
            <1e-11,'Hermitian sea')
    T = [[sqrt(t)*inner(g[0],rail,ws) for rail in rails] for g,t in zip(gates,ETA)]
    h = 1/sqrt(2)
    states = [(h,h),(h,-h),(1,0),(0,1),(h,1j*h),(h,-1j*h),(0,0),(2/3,(1+2j)/3)]
    laws = [[p[k] for k in WORDS] for p in (probabilities(A,T,s) for s in states)]
    raw = []
    for p in zip(*laws):
        means = [(p[i]+p[i+1])/2 for i in (0,2,4)]
        verify(means,[means[0]]*3,'mixed centre')
        d = [(p[i]-p[i+1])/2 for i in (0,2,4)]
        require(means[0]>norm(d) and p[6]>0,'strict positivity')
        raw.append((fsum(means)/3,*d,p[6]))
    verify(laws[-1],[dot(row[:4],(1,4/9,-1/9,8/9)) for row in raw],'oblique input')
    print('order',n,'m C RMS CD2-squared',fmt([m,energy,rms,bound]))
    return [m,energy,rms,bound,*rotor]+sum(laws,[]), rotor, raw, laws


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def margin(points,query):
    """Signed distance to the nearest supporting plane for an interior point."""
    distances = []
    for a,b,c in combinations(points,3):
        unit = cross(sub(a,b),sub(a,c))
        size = norm(unit)
        require(size>1e-9,'independent triple')
        unit = [x/size for x in unit]
        values = [dot(unit,sub(d,a)) for d in points]
        if max(values)<1e-10:
            distances.append(dot(unit,sub(a,query)))
        elif min(values)>-1e-10:
            distances.append(dot(unit,sub(query,a)))
    return min(distances)


def solve(rows,rhs):
    """Square system with partial pivoting."""
    a = [list(row)+[b] for row,b in zip(rows,rhs)]
    for j in range(4):
        k = max(range(j,4),key=lambda i:abs(a[i][j]))
        a[j],a[k] = a[k],a[j]
        require(abs(a[j][j])>1e-10,'singular four-word basis')
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(4):
            if i!=j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    result = [r[-1] for r in a]
    verify([dot(r,result) for r in rows],rhs,'linear residual',1e-9)
    return result


def hull(raw,rotor):
    points = [tuple(x/w for x in (a,b,c)) for w,a,b,c,off in raw]
    prices = [row[4]/row[0] for row in raw]
    joint = points[2]
    require(norm(joint)<V,'visibility')
    print('101 normalized x z y cost norm',fmt([*joint,prices[2],norm(joint)]))
    print('rotor mean times v',fmt(rotor))
    for ids,probes in ((range(7),(CENTER,rotor,joint)),
                       (NEIGHBORS,(rotor,joint)),((1,2,4,6),(CENTER,))):
        distances = [margin([points[i] for i in ids],p) for p in probes]
        require(min(distances)>.0067,'interior')
        print('margins',''.join(map(str,ids)),fmt(distances))
    lower = []
    incident = []
    star = []
    for group in combinations(range(7),4):
        plane = solve([(1,*points[i]) for i in group],[prices[i] for i in group])
        gap = min(prices[i]-dot((1,*p),plane) for i,p in enumerate(points) if i not in group)
        require(abs(gap)>1e-9,'nondegenerate support test')
        if gap>0:
            lower.append(plane)
            if 2 in group:
                require(gap>.0438 and set(group)<={2,*NEIGHBORS},'incident facet')
                incident.append(plane[1:])
                star.append(plane)
                print('incident',''.join(map(str,group)),'offset gradient gap',fmt(plane+[gap]))
    require(len(incident)==4,'incident count')
    a,b,c,d = incident
    volume = abs(dot(sub(a,d),cross(sub(b,d),sub(c,d))))
    require(volume>.19,'affine rank')
    print('lower facets',len(lower),'incident gradient determinant',fmt([volume]))
    return joint,lower,star


def primal(raw,point,lower):
    """Solve an uncapacitated LP on one target directly on the raw rows.
    Enumerate all basic solutions. Check the optimum against the lower hull.
    """
    require(norm(point)<V+1e-11,'target length')
    rhs = (1,*point)
    candidates = []
    for group in combinations(range(7),4):
        matrix = [[raw[i][j] for i in group] for j in range(4)]
        k = solve(matrix,rhs)
        if min(k)<-1e-10:
            continue
        loads = [0.]*7
        for i,x in zip(group,k):
            loads[i] = max(x,0.)
        candidates.append((dot(loads,[r[4] for r in raw]),loads))
    cost,loads = min(candidates)
    verify([dot(loads,col) for col in list(zip(*raw))[:4]],rhs,'primal residual')
    require(abs(cost-max(dot(rhs,g) for g in lower))<1e-10,'primal and hull')
    return cost,loads


def law(raw,lower,tag,atoms,mean,t):
    """Rescale and combine primal solutions, then enforce every word budget."""
    verify([dot([p for p,x in atoms],col) for col in zip(*[(1,*x) for p,x in atoms])],
           (1,*mean),'target mean')
    loads = [0.]*7
    cost = 0.
    for p,x in atoms:
        require(p>0,'positive mass')
        unit,k = primal(raw,x,lower)
        cost += t*p*unit
        loads = [a+t*p*b for a,b in zip(loads,k)]
    require(0<=min(loads) and max(loads)<1,'seven budgets')
    verify([dot(loads,col) for col in zip(*raw)],[t]+[t*x for x in mean]+[cost],
           'combined load and price')
    print(tag,'t cost peak-load',fmt([t,cost,max(loads)]))
    print(tag,'loads',fmt(loads))
    return cost


def parity(raw,lower,star,joint,rotor):
    eps = .0048
    matrix = [[1.,0.,0.,0.]]+[[0.,*sub(g[1:],star[-1][1:])] for g in star[:3]]
    labels = [[],[]]
    for i in range(16):
        bits = [(i>>k)&1 for k in (3,2,1,0)]
        shift = solve(matrix,[0.]+[eps*(j-bits[3]) for j in bits[:3]])[1:]
        point = tuple(x+y for x,y in zip(joint,shift))
        labels[sum(bits)%2].append(point)
        unit,k = primal(raw,point,lower)
        require(abs(unit-max(dot((1,*point),g) for g in star))<1e-10,'local price')
        print(f'{i:04b} x z y price',fmt([*point,unit]))
    print('maximum parity norm',fmt([max(norm(p) for group in labels for p in group)]))
    for tag,t,alpha,mean in (('center',.11,.1,CENTER),('rotor',.065,.8,rotor)):
        anchor = tuple((x-alpha*y)/(1-alpha) for x,y in zip(mean,joint))
        for name,point in (('mean',mean),('anchor',anchor)):
            unit,k = primal(raw,point,lower)
            print(tag,name,'x z y price',fmt([*point,unit]))
        prices = []
        for name,group in zip(('even','odd'),labels):
            atoms = [(alpha/8,x) for x in group]+[(1-alpha,anchor)]
            prices.append(law(raw,lower,tag+' '+name,atoms,mean,t))
        gap = prices[1]-prices[0]
        require(abs(gap-t*alpha*eps/8)<1e-11,'parity price')
        print(tag,'odd minus even',fmt([gap]))


def main():
    check_seed()
    low = run(96)[0]
    high,rotor,raw,laws = run(160)
    verify(low,high,'quadrature order comparison',1e-8)
    for tag,line in zip(('x+','x-','z+','z-','y+','y-','off','oblique'),laws):
        print(tag,fmt(line))
    for i,row in zip(WORDS,raw):
        print(f'{i:03b} w x z y off',fmt(row))
    joint,lower,star = hull(raw[:7],rotor)
    parity(raw[:7],lower,star,joint,rotor)
    print('PASS')


if __name__=='__main__':
    main()
