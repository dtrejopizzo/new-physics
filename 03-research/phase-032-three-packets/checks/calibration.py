"""QC bounds. Integer launch and propagation reused from the reviewed nine.py."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("clocked comparison failed")


Q = 10**32
PI = 314159265358979323846264338327950


def atan_recip(n):
    r = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(26))
    return r, r+F(1, 53*n**53)


a, b = atan_recip(5)
c, d = atan_recip(239)
check(PI-1 < Q*(16*a-4*d) < Q*(16*b-4*c) < PI+1)


def sq(x):
    return isqrt(x*Q)


def cis(x):
    # Reduce to [-pi,pi] then alternate real and imaginary terms.
    x = (x+PI) % (2*PI)-PI
    t = r = Q
    s = 0
    for k in range(1, 57):
        t = t*x//(Q*k)
        if k % 4 == 0:
            r += t
        elif k % 4 == 1:
            s += t
        elif k % 4 == 2:
            r -= t
        else:
            s -= t
    return r, s


def rule(n, panels):
    # Integrated Lagrange polynomials on 0,...,n, scaled to a panel.
    weights = []
    for j in range(n+1):
        a = [F(1)]
        for i in range(n+1):
            if i != j:
                b = [F(0)]*(len(a)+1)
                for k, z in enumerate(a):
                    b[k] -= z*i/(j-i)
                    b[k+1] += z/(j-i)
                a = b
        weights.append(sum(z*n**k/(k+1) for k,z in enumerate(a)))
    check(sum(weights) == 1 and sum(map(abs, weights)) < 1000)
    # disk .018, width .005, Cauchy bound 1e7
    err = 2*10**7*F(factorial(n), n**(n+1))*F(5,18)**(n+1)
    check(err < F("5e-14"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield Q//20+2*Q*j//(n*panels), 2*Q*w//panels


def start():
    data = [[[0, 0] for _ in range(384)] for j in range(3)]
    mr = mi = cr = ci = 0
    for u, weight in rule(20, 400):
        v = sq(u*(8*Q-u)//Q)
        phi = cis(PI*(u-105*Q//100)//(2*Q))[0]
        amp = weight*phi//sq(2*PI*v//Q)
        phase = -32*sq(u)
        a,b = cis(phase)
        mr += weight*phi*phi*a//Q**3
        mi += weight*phi*phi*b//Q**3
        a,b = cis(phase-2*PI*u//Q)
        cr += weight*phi*phi*a//Q**3
        ci += weight*phi*phi*b//Q**3
        r, s = Q-u//4, -v//4
        init = [cis(32*u+t) for t in (0, 2*PI*u//Q, phase)]
        x, y = amp, 0
        for j in range(384):
            x,y = (x*r-y*s)//Q,(x*s+y*r)//Q
            for line,(a,b) in zip(data,init):
                line[j][0] += x*a-y*b
                line[j][1] += y*a+x*b
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi), (cr,ci)


def propagate(ini):
    # Open chain indexed by 1,...,769. Input site -1 has index 384.
    sc = sq(385*Q)
    sine = [cis(PI*j//770)[1]*Q//sc for j in range(1540)]
    eig = []
    for n in range(1,770):
        r = s = 0
        for j,(x,y) in enumerate(ini):
            h = sine[((384-j)*n)%1540]
            r += h*x
            s += h*y
        a,b = cis(-448*(Q-cis(PI*n//770)[0]))
        eig.append(((r*a-s*b)//(Q*Q),(s*a+r*b)//(Q*Q)))
    result = {}
    for j in range(-384,385):
        r = s = 0
        for n,(x,y) in enumerate(eig,1):
            h = sine[((385+j)*n)%1540]
            r += h*x
            s += h*y
        result[j] = (r//Q,s//Q)
    return result


def product(x,y):
    a,b = x
    r,s = y
    return a*r+b*s, a*s-b*r


SIGMA = F(999637, 1000000)
UNIT = 10**40


def coeffs(n, a):
    # coefficients of T_n(a*x) in T_j(x) basis
    v, w = [F(1)], [F(0), a]
    for k in range(1, n):
        r = [F(0)]*(k+2)
        for j, b in enumerate(w):
            r[abs(j-1)] += a*b
            r[j+1] += a*b
        for j, b in enumerate(v):
            r[j] -= b
        v, w = w, r
    return w


def pair_sum(x,y):
    return (x[0]+y[0],x[1]+y[1])


def column(x, y, j):
    return pair_sum(product(x[j],y[j]),product(x[-j],y[-j]))


def fold(x,y,p):
    return [tuple(a*UNIT//b for a in column(x,y,j))
            for j,b in enumerate(p,41)]


# Exact decimal rows copied from experiments/nine.txt.
TABLE = [list(map(F, row.split())) for row in """
0.123675562536 -0.074304742036 -0.080763659635 0.037331171154 -0.054025888181 0.023967129037 -0.097070682304 -0.032181391585 0.043268104085
0.127265808769 -0.068697509914 -0.073250118554 -0.079614724326 -0.080933818930 0.020395908993 0.056444959811 -0.048872507495 -0.029748388037
0.172424980454 -0.124935038415 0.055213771307 -0.080389456167 -0.128495912640 -0.053202287661 -0.087480210136 0.017549378077 -0.049765538418
0.174314140957 -0.109480176588 0.073234573604 -0.067111543258 -0.138858375717 0.078930491522 0.013514122894 0.037600855893 0.049401701063
0.145378559537 -0.097969725215 0.105065418095 0.028282586910 -0.108542689423 -0.076919052937 0.044647875728 -0.037900471800 0.026222195536
0.131281010192 -0.075809583558 0.005511710242 0.111959687390 -0.092239237826 0.077598677780 0.024526378559 0.004691085374 -0.044238666818
0.003373652500 -0.003069319410 0.000584236663 0.001720877762 0.114758570408 0.005994634954 0.013433483237 0.004008690532 -0.002208035597
0.122258155338 -0.064505334205 -0.085621763262 0.047831760090 -0.075260243786 -0.076753013519 0.032160553531 0.060550195365 0.008347148706
0.000028129717 0.618771429341 0.000025831540 -0.000010359556 0.563597596094 -0.000012488168 -0.000176481321 -0.005445834361 -0.001278520520
""".strip().splitlines()]
MX = (F("-.003502086563"), F(".001535671497"))
TX = (F("-.000762402883"), F(".000565366573"))


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


def disks():
    # Scale each disk and slopes by p. In these coordinates the
    # upper estimates need no division by a small aligned probability.
    e = F("2e-9")
    radius = F(".89")
    q = TABLE[-1]
    check(q[1] > F(".61") and max(map(abs,q[7:])) < F(".006"))
    for j, row in enumerate(TABLE[:-1]):
        p,bt,r,t,bx,u,v,h,k = row
        x = r/2, -t/2
        y = u/2+p*MX[0], -v/2+p*MX[1]
        check(0 < p < F(".18") and abs(bt)+abs(bx) < F(".3"))
        check(max(map(abs, x+y)) < F(".1") and max(abs(h),abs(k)) < F(".07"))
        d1 = p*(p+bt)-dot(x,x)
        d2 = p*(p+bx)-dot(y,y)
        z,w = product(x,y)
        center = 2*(z-p*p*TX[0]), -2*(w-p*p*TX[1])
        base = [p*bt*a/q[1] for a in q[7:]]
        measured = p*h, p*k
        L = [c-(b+m)/2 for c,b,m in zip(center,base,measured)]
        D = [(b-m)/2 for b,m in zip(base,measured)]
        # Ceil Euclidean norm at resolution 1e-12.
        def upper(a):
            return F(isqrt(dot(a,a)*10**24//1)+1,10**12)
        cap = upper(L)+upper(D)+5*e
        check(min(d1,d2)>e)
        R2 = 4*(d1-e)*(d2-e)
        check(cap**2 < radius**2 * R2)
        print("bright",j+1,"worst projected fraction <",
              (isqrt(cap**2*10**6/R2//1)+1),"/ 1000")


# Rounded fixed scores, units 1e-11. Every input row has eight coordinates.
SCORE = [
    [-8609397061,9255166091,-9921935160,6497211996,2018353489,86941207817,-88225132362,51118138096],
    [60648526451,35162712663,28022486147,-51537423494,21359523595,72061907765,9078459835,40051736571],
    [43627640883,29552135269,46725978082,-49693478792,-3611608898,37520887099,-53185058318,-33598477565],
    [53924474198,43612567370,69656620464,-40298365994,-2882493463,94669652024,-11812785864,-26702659517],
    [-360675392,16301421300,93774671993,-30429461613,-6726400581,2807855476,-1099419288,58458703363],
    [40951211937,38956083921,44355235557,3443090618,2908413092,100001680442,-4283252129,-19059838605],
    [-48395045367274,-43676775851803,6912691090847,12750754597365,90330390221,181465922289,17846786683,-14876556659],
    [0,0,0,0,0,0,0,-56582505346],
]
ALPHA = [F(k,10**11) for k in [-3608244378,-4425652631,-1600625763,2997199803,-5521587338,6180420780]]
GRID = 2**40
FLOOR = (GRID+49999)//50000


def probs(row):
    # Project scores onto probability simplex with lower bound FLOOR/GRID.
    den = (3*row[0]+row[1]+row[4])*10**11
    check(den>0)
    a = [3*dot(r,row)*GRID for r in SCORE]
    active = a
    for _ in range(8):
        n = len(active)
        check(n>0)
        num = sum(active)-(GRID-(8-n)*FLOOR)*den
        live = [v for v in active if n*v>num+n*den*FLOOR]
        if len(live)==n:
            break
        active = live
    check(len(live)==n)
    b = [max(FLOOR,(n*v-num)//(n*den)) for v in a]
    check(0<=GRID-sum(b)<8)
    b[-1] += GRID-sum(b)
    return b


def alternate(f, gs, p, weights, s, m, cross):
    # Bright cell construction as in nine.py. Keep through Re TX.
    data = [[F(0)]*8 for _ in range(8)]
    m0,m1 = [x*(UNIT//Q) for x in m]
    h0 = cross[0]*(UNIT//Q)
    count = 0
    for start in (0,1):
        signals = [fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first = (start+k)%2
            totals = [[0]*8 for _ in range(8)]
            for i in range(-first,len(p),2):
                block = range(max(0,i),min(len(p),i+2))
                mass = sum(p[j] for j in block)
                avgs = [[sum(p[j]*signal[j][l] for j in block)//mass
                         for l in range(2)] for signal in signals]
                (x,y),(a,b) = avgs
                row = [UNIT**2,x*x+y*y-UNIT**2,2*x*UNIT,-2*y*UNIT,
                       a*a+b*b-UNIT**2,2*(a-m0)*UNIT,-2*(b-m1)*UNIT,
                       2*(x*a+y*b-h0*UNIT)]
                for z,h in zip(totals,probs(row)):
                    for j,v in enumerate(row):
                        z[j] += mass*v*h
                count += 1
                for signal,(r,t) in zip(signals,avgs):
                    for j in block:
                        u,v=signal[j]
                        signal[j]=(2*r-u,2*t-v)
            for dest,row in zip(data,totals):
                for j,v in enumerate(row):
                    dest[j] += v*s*w/(2*Q**2*UNIT**2*GRID)
    check(count==8625)
    return data


def inverse_norm(rows):
    H = [r[:8]+[F(i==j) for j in range(8)] for i,r in enumerate(rows[:8])]
    for j in range(8):
        check(H[j][j]!=0)
        H[j] = [v/H[j][j] for v in H[j]]
        for i in range(8):
            if i!=j:
                H[i] = [v-H[i][j]*w for v,w in zip(H[i],H[j])]
    return max(sum(map(abs,c)) for c in list(zip(*H))[8:])


def certificate():
    bound = inverse_norm(TABLE)
    check(bound<246 and bound/(1-8*F("1e-9")*bound)<250)
    check(sum(map(abs,ALPHA)) < F(".25"))
    print("nominal bright inverse column norm < 246, physical < 250")
    ini,m,cross = start()
    f,delay,shift = map(propagate,ini)
    p = [column(f,f,j)[0] for j in range(41,385)]
    check(F(min(p),Q**2)>F("7e-9"))
    s = F(sum(p),Q**2)
    w = coeffs(49,1/SIGMA)
    weights = [x/sum(w) for x in w[1::2]]
    alt = alternate(f,[delay,shift],p,weights,s,m,cross)
    old = max(abs(r[j]-a[j]) for r,a in zip(TABLE,alt) for j in range(7))
    miss = max(abs(a[7]-dot(r[1:7],ALPHA))
               for r,a in zip(TABLE,alt+[TABLE[-1]]))
    print("old and Re TX residual ceilings in 1e-12 units", old*10**12//1+1,
          miss*10**12//1+1)
    check(old<F("2e-9") and miss<F("2e-9"))
    eps = F("1e-9")
    change = (F("2e-9")+eps*F("1.25"))/F(".61")
    check(change < F("6e-9"))
    check(F("2e-9")+eps*F("1.25")+F(".31")*change < F("1e-8"))
    check(250*F("1e-8") < F(FLOOR,GRID))
    print("probability floor >= .000020, exact correction < .0000025")


disks()
certificate()
