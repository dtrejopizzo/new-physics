"""Folded ladder. Input integrals and sine propagation copied from NP5 (029)."""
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
    # radius .008, width .005, Cauchy bound 4000
    err = 8000*F(factorial(n), n**(n+1))*F(250,panels)**(n+1)
    check(err < F("5e-10"))
    for j in range(n*panels+1):
        w = weights[j % n]
        if j == n*panels:
            w = weights[n]
        elif j and j % n == 0:
            w += weights[n]
        yield Q//20+2*Q*j//(n*panels), 2*Q*w//panels


def start():
    data = [[[0, 0] for _ in range(384)] for j in range(3)]
    mr = mi = 0
    for u, weight in rule(20, 400):
        v = sq(u*(8*Q-u)//Q)
        phi = cis(PI*(u-105*Q//100)//(2*Q))[0]
        amp = weight*phi//sq(2*PI*v//Q)
        phase = -32*sq(u)
        a,b = cis(phase)
        mr += weight*phi*phi*a//Q**3
        mi += weight*phi*phi*b//Q**3
        r, s = Q-u//4, -v//4
        init = [cis(32*u+t) for t in (0, 2*PI*u//Q, phase)]
        x, y = amp, 0
        for j in range(384):
            x,y = (x*r-y*s)//Q,(x*s+y*r)//Q
            for line,(a,b) in zip(data,init):
                line[j][0] += x*a-y*b
                line[j][1] += y*a+x*b
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi)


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


def mass(data):
    return F(sum(product(z,z)[0] for z in data),Q*Q)


# Fixed exploratory dual, rounded after a finite spectral LP.
# Centers in 1e-11 units. Weights normalized below.
DUAL = [
    (99963649888, 658998467),
    (99712123514, -181540411),
    (99058943432, 59137545),
    (97891757400, -27859028),
    (96456638237, 16483743),
    (94323267090, -10254381),
    (92024548862, 7649181),
    (89112244597, -5772977),
    (85987392225, 4804898),
    (82639391430, -3594125),
    (78256634883, 2845679),
    (74113119656, -2640858),
    (69670596868, 2139431),
    (64303658494, -1827261),
    (59126174533, 1755193),
    (53592458969, -1632923),
    (47657543555, 1660121),
    (42192471580, -1624872),
    (36378168926, 1302956),
    (29184378113, -1186296),
    (23014398208, 1237422),
    (16153718396, -1283215),
    (9893995434, 1329195),
    (2915841095, -1439822),
]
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


def chebyshev(x, n):
    t = [1, x]
    for _ in range(1, n):
        t.append(2*x*t[-1]-t[-2])
    return t


def sturm(mass_int, x):
    # Inertia of diag(sqrt(p)) (xI-S) diag(sqrt(p)).
    # Conductance w = p*q/(p+q). Exact rational diagonal and offdiagonal.
    # Outward rounding of pivots in units 1e-45 on the integer weights.
    scale = 10**45
    count = 0
    omega = F(0)
    for j,p in enumerate(mass_int):
        v = mass_int[j+1] if j+1 < len(mass_int) else 0
        edge = F(p*v,p+v)
        center = scale*((x-1)*p+omega+edge)
        if j:
            correction = (scale*omega)**2
            low = (center-correction/low)//1
            high = -((correction/high-center)//1)
        else:
            low, high = center//1, -((-center)//1)
        check(low<=high and low*high>0)
        count += low < 0
        omega = edge
    return count


def certify(p):
    check(min(p)>0 and len(p)==344)
    check(sturm(p, SIGMA)==1 and sturm(p,-SIGMA)==len(p))
    check(sturm(p, F(999636,1000000))==2)
    print("folded columns",len(p),"sigma2 in (0.999636,0.999637)")
    w = coeffs(49,1/SIGMA)
    check(all(x==0 for x in w[::2]) and min(w[1::2])>0)
    check(sum(w)==chebyshev(1/SIGMA,49)[-1])
    check(1/sum(w)<F(".49848") and 1/sum(coeffs(47,1/SIGMA))>F(".522"))
    weights = [x/sum(w) for x in w[1::2]]
    print("degrees",*range(1,50,2))
    print("probabilities",*("%.9f"%x for x in weights))
    print("uniform residual %.10f, mean layers %.8f"%(1/sum(w),
          sum((i+2)*x for i,x in enumerate(weights))))
    # Every possible length through degree 47 tested against one common
    # signed probability mixture at actual nontrivial eigenvalues.
    total = sum(abs(a) for c,a in DUAL)
    radius = F(2,10**11)
    test = [F(0)]*24
    for c, a in DUAL:
        point = F(c,10**11)
        check(0<point-radius<point+radius<SIGMA)
        check(sturm(p,point-radius)-sturm(p,point+radius)==1)
        vals = chebyshev(point,47)[1::2]
        for j, y in enumerate(vals):
            test[j] += F(a,total)*y
    floor = min(test)-47**2*radius
    check(floor>F(".51948"))
    print("24 signed eigenspaces, unavoidable residual > %.8f"%(floor-F("1e-8")))
    return weights


def pair_sum(x,y):
    return (x[0]+y[0],x[1]+y[1])


def column(x, y, j):
    return pair_sum(product(x[j],y[j]),product(x[-j],y[-j]))


def fold(x,y,p):
    return [tuple(a*UNIT//b for a in column(x,y,j))
            for j,b in enumerate(p,41)]


def walk(x,p):
    # Similarity in ratio coordinates. S'=I-diag(p)^(-1) Laplacian.
    y=[list(v) for v in x]
    for i in range(1,len(x)):
        for j in (0,1):
            diff=x[i][j]-x[i-1][j]
            y[i-1][j]+=p[i]*diff//(p[i]+p[i-1])
            y[i][j]-=p[i-1]*diff//(p[i]+p[i-1])
    return y


def sub_twice(b,a):
    return [(2*x-xx,2*y-yy) for (x,y),(xx,yy) in zip(b,a)]


def form(x,y,p):
    return F(sum(t*product(a,b)[0] for a,b,t in zip(x,y,p)),UNIT**2*Q**2)


def predict(f,g,p,w,s,m):
    x = fold(f,g,p)
    v,u = x,walk(x,p)
    z = []
    for j in range(1,50):
        if j%2:
            z.append(form(x,u,p))
        v,u=u,sub_twice(walk(u,p),v)
    proj = form(x,x,p)
    accept = (proj+sum(a*b for a,b in zip(w,z)))/2
    q = 1-s*accept
    # Off-diagonal acceptance uses S f = f.
    r,t = [F(sum(column(f,g,j)[i] for j in range(41,385)),Q**2)
           for i in range(2)]
    zr = F(m[0],Q)-s*r
    zi = F(m[1],Q)-s*t
    qf=1-s*s
    norm = F(3,2)+F(sum(m),Q)
    held = (qf+q/2+zr+zi)/norm
    print("q %.10f cross %.10f %.10f held %.10f success %.10f"%
          (q,zr,zi,held,(1+q-qf)/2))
    return q,zr,zi


def cross(a,b):
    return [a[j-2]*b[j-1]-a[j-1]*b[j-2] for j in range(3)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def explore(f,gs,p,weights,s):
    # Map each bright site to one of three bins. Sum the two code
    # compressions. The flag complement includes every missing pair.
    data=[[[F(0)]*4 for _ in range(3)] for _ in gs]
    counts=[0,0,0]
    for start in (0,1):
        signals=[fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first=(start+k)%2
            totals=[[[0]*4 for _ in range(3)] for _ in gs]
            for i in range(-first,len(p),2):
                block=range(max(0,i),min(len(p),i+2))
                mass=sum(p[j] for j in block)
                avgs=[[sum(p[j]*signal[j][l] for j in block)//mass
                       for l in range(2)] for signal in signals]
                (x,y),(a,b)=avgs
                # twice the real and imaginary parts of z_t+(-1+3i)bar(z_x)/2
                re,im=2*x-a+3*b,2*y+b+3*a
                label=0 if re>=0 and 3*re*re>=im*im else 1 if im>=0 else 2
                counts[label]+=1
                for h,(r,t) in enumerate(avgs):
                    z=totals[h][label]
                    z[0]+=mass
                    z[1]+=mass*(r*r+t*t)
                    z[2]+=mass*r
                    z[3]+=mass*t
                    for j in block:
                        u,v=signals[h][j]
                        signals[h][j]=(2*r-u,2*t-v)
            for code,tables in zip(data,totals):
                for dest,row in zip(code,tables):
                    for i,den in enumerate((1,UNIT**2,UNIT,UNIT)):
                        dest[i]+=s*w*row[i]/(2*Q**2*den)
    print("three bin cell counts",*counts)
    check(sum(counts)==8625)
    return data


def table(rows,m,results):
    x,y=(F(z,Q) for z in m)
    q,zr,zi=results
    a,b,u,v=[sum(t) for t in zip(*rows)]
    check(a==s*s and abs(1-b-q)<F("1e-28"))
    check(abs(u+zr-x)+abs(v+zi-y)<F("1e-28"))
    rows=rows+[[1-a,1-b,x-u,y-v]]
    mat=[[b-a,2*(u-a*x),-2*(v-a*y)] for a,b,u,v in rows]
    print("matrix p_f delta_B delta_R delta_I")
    for (a,*_),row in zip(rows,mat):
        print(*("%.10f"%z for z in [a]+row))
    A,B,C=mat[:3]
    det=dot(A,cross(B,C))
    cols=[[v/det for v in t] for t in [cross(B,C),cross(C,A),cross(A,B)]]+[[0,0,0]]
    worst=F(0)
    for i in range(4):
        for j in range(i):
            e=[a-b for a,b in zip(cols[i],cols[j])]
            check([dot(z,e) for z in mat]==[int(k==i)-int(k==j) for k in range(4)])
            b,r,t=e
            N=b*b+2*b*(x*r-y*t)+r*r+t*t
            worst=max(worst,(1-x*x-y*y)*N)
    h=isqrt(worst.numerator*10**12//worst.denominator)
    print("ideal calculated inverse x1e6 floor",h)
    check(worst<36 and x*x+y*y<F(".004")**2)
    for sign in (-1,1):
        law=[a+dot([F(1,2),F(1,2),F(sign,2)],d)/(F(3,2)+x-sign*y)
             for (a,*_),d in zip(rows,mat)]
        check(sum(law)==1 and min(law)>0)
        print("held",sign,*("%.10f"%a for a in law))
    # Shift .01 from the accepted bins in equal shares to the reject bin.
    ambiguous=[-sum(c[j] for c in cols)/300 for j in range(3)]
    b,d,t=ambiguous
    a=1-b-2*(x*d-y*t)
    check(a>0 and b>0 and a*b>d*d+t*t)
    check([dot(z,ambiguous) for z in mat]==[F(-1,300)]*3+[F(1,100)])
    print("common-shift state a b ReC ImC",*("%.10f"%v for v in (a,b,d,t)))
    binary=(1+rows[3][1]-rows[3][0])/2
    tv=sum(abs(t[0]) for t in mat)/2
    check((1+tv)/2==binary)
    print("best classification %.10f"%binary)


def partitions(p):
    # Two staggered partitions. Atomic overlap masses are edge weights.
    for k,u,v,j in [(88,41,86,519),(92,33,80,491)]:
        cuts=sorted([0,len(p)]+list(range(u,len(p),k))+list(range(v,len(p),k)))
        m=[sum(p[i:l]) for i,l in zip(cuts,cuts[1:])]
        def count(x):
            prev, n, pivot = 0,0,1
            for gap in m+[0]:
                pivot=x*(gap+prev)-F(prev*prev,pivot)
                check(pivot!=0)
                n+=pivot<0
                prev=gap
            return n
        check(count(F(j,1000))==2 and count(F(j+1,1000))==1)
        print("partition width",k,"second overlap in",j,j+1,"per thousand")

def price():
    # Coarse arithmetic and implementation reserves. The layer clock is
    # a positive generator of norm at most 200 for 2*pi/200 time units.
    e=F("0.00000003")
    S=F(".9999861")
    check(S*(4-S+2*e)/3<1)
    check(F(25,2**40)<F("1e-9"))
    check(26*F("0.000002")+F(".000228")+F(".000072")+F(".0001")+F(".00004")+F("1e-9")<F(".0005"))
    check(F(1,6)-2*F(".00051") > F(1,7))
    check(F(7,1)/F(4,5)<9)
    check(1-2*F(".024")*7>49*F(".01"))
    print("depth 26, positive-control time 13 ps, inverse < 7 or < 9 with retention")


ini,m=start()
f,delay,shift=map(propagate,ini)
p=[column(f,f,j)[0] for j in range(41,385)]
s=F(sum(p),Q**2)
weights=certify(p)
partitions(p)
e=F("0.00000003")
check(F(".9999858")<s-3*e<s+3*e<F(".9999861"))
check(1-(s-3*e)**2+e**2<F(".000029"))
print("nominal no-pair probability %.10f"%(1-s*s))
both=explore(f,[delay,shift],p,weights,s)
for name,g,overlap,rows in zip(("delay","shift"),(delay,shift),((0,0),m),both):
    print(name)
    table(rows,overlap,predict(f,g,p,weights,s,overlap))
price()
