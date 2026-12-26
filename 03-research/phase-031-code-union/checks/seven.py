"""Seven-report decoder. Audited input, clock and reflection code from 030/filter.py."""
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


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


# Fixed scores on each bright cell. First maximum wins.
SCORES = [
    [-121,168,1007,256,-82,38,-52],
    [-325,110,-744,771,-182,47,-79],
    [-216,270,-142,-903,-113,-35,-24],
    [-61,22,34,-10,18,114,1005],
    [4,-77,12,51,-34,-785,-428],
    [-2,-30,40,129,-34,712,-553],
]


def explore(f,gs,p,weights,s,m):
    # Map each bright site to one of six bins. Sum the two code
    # compressions. The flag complement includes every missing pair.
    data=[[[F(0)]*4 for _ in range(6)] for _ in gs]
    counts=[0]*6
    for start in (0,1):
        signals=[fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first=(start+k)%2
            totals=[[[0]*4 for _ in range(6)] for _ in gs]
            for i in range(-first,len(p),2):
                block=range(max(0,i),min(len(p),i+2))
                mass=sum(p[j] for j in block)
                avgs=[[sum(p[j]*signal[j][l] for j in block)//mass
                       for l in range(2)] for signal in signals]
                (x,y),(a,b)=avgs
                # Divide out cell mass, scale the common feature vector by UNIT^2.
                row = [UNIT**2, x*x+y*y-UNIT**2, 2*x*UNIT, -2*y*UNIT,
                       a*a+b*b-UNIT**2, 2*(a-m[0]*(UNIT//Q))*UNIT,
                       -2*(b-m[1]*(UNIT//Q))*UNIT]
                scores=[dot(d,row) for d in SCORES]
                label=scores.index(max(scores))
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
    print("six bin cell counts",*counts)
    check(sum(counts)==8625)
    return data


def slopes(rows,m,results):
    x,y=(F(z,Q) for z in m)
    q,zr,zi=results
    a,b,u,v=[sum(t) for t in zip(*rows)]
    check(a==s*s and abs(1-b-q)<F("1e-28"))
    check(abs(u+zr-x)+abs(v+zi-y)<F("1e-28"))
    rows=rows+[[1-a,1-b,x-u,y-v]]
    return [[a,b-a,2*(u-a*x),-2*(v-a*y)] for a,b,u,v in rows]


def inverse(B):
    n=len(B)
    A=[v+[F(i==j) for j in range(n)] for i,v in enumerate(B)]
    for i in range(n):
        h=next(k for k in range(i,n) if A[k][i])
        A[i],A[h]=A[h],A[i]
        A[i]=[x/A[i][i] for x in A[i]]
        for k in range(n):
            if k!=i:
                A[k]=[x-A[k][i]*y for x,y in zip(A[k],A[i])]
    return list(zip(*(r[n:] for r in A)))+[(F(0),)*n]


def bound(v,k):
    b,r,t,h,x,y=v
    a=-b-h-2*(m[0]*x-m[1]*y)/Q
    return max(abs(b),abs(h))<k and all(
        k+u*a > (r*r+t*t)/(k+u*b)+(x*x+y*y)/(k+u*h) for u in (-1,1))


def certify_inverse(B):
    cols=inverse(B[:-1])
    worst=0
    print("pair indices from 1, coefficient norm intervals width .00001")
    for i in range(7):
        for j in range(i):
            v=[a-b for a,b in zip(cols[i],cols[j])]
            check([dot(z,v) for z in B]==[int(k==i)-int(k==j) for k in range(7)])
            l,h=0,660000
            check(bound(v,F(h,100000)))
            while h>l+1:
                c=(l+h)//2
                if bound(v,F(c,100000)):
                    h=c
                else:
                    l=c
            check(not bound(v,F(l,100000)))
            print(i+1,j+1,l,"opposite" if v[0]*v[3]<0 else "other")
            if l>worst:
                worst=l
                pair=(i+1,j+1,v[0]*v[3]<0)
    print("largest",*pair,worst)
    check(worst<656000 and pair[-1])
    inv=1/(F("6.56")*F("1.005"))-F(".000048")-F(".001")
    check(inv>1/F("6.65"))
    check(F("6.65")/F(".8")<F("8.32"))
    print("lower gain %.10f retained %.10f"%(inv,inv*F(".8")))


def controls(A,B):
    def law(v):
        z=[a+dot(r,v) for a,r in zip(A,B)]
        check(sum(z)==1 and min(z)>0)
        return z
    def distance(x,y):
        return sum(abs(a-b) for a,b in zip(x,y))/2
    def display(tag,z):
        print(tag,*("%.10f"%x for x in z))
    def place(k,v):
        return [0]*(3*k)+v+[0]*(3*(1-k))
    old=[]
    for k,values in enumerate([(".0161610435",".0002930820","-.0000439897"),
                               (".0177429455","-.0008158364","-.0006141865")]):
        b,r,t=map(F,values)
        x,y=(F(m[k2]*k,Q) for k2 in (0,1))
        a=1-b-2*(x*r-y*t)
        check(a>0 and a*b>r*r+t*t)
        old.append(law(place(k,[b,r,t])))
        display("old "+str(k),old[-1])
        display("alt "+str(k),law(place(k,[1,0,0])))
        pair=[]
        for sign in (-1,1):
            h=F(3)+2*(x-sign*y)
            z=law(place(k,[1/h,1/h,sign/h]))
            pair.append(z)
            display("phase %d %d"%(k,sign),z)
        print("phase TV %.10f"%distance(*pair))
    print("old TV %.10f"%distance(*old))
    print("positive old bins",*[i+1 for i,(a,b) in enumerate(zip(*old)) if a>b])


def spin_control(A,B):
    # Entries are integer hundredths in f + z g, with the true code overlap.
    score=F(0)
    for j,(u,v) in enumerate([(69,20),(-65,64),(-20,-70),(7,81),(-67,-30),(57,-40)]):
        k=j//3
        x,y=F(u,100),F(v,100)
        m0,m1=[F(k*t,Q) for t in m]
        h=x*x+y*y
        n=1+h+2*(m0*x-m1*y)
        check(n>1 and h<1)
        result=A[j]+dot(B[j][3*k:3*k+3],[h,x,y])/n
        score+=result
        print("signal",j+1,u,v,"%.10f"%result)
    score+=A[6]+B[6][0]
    check(F("2.05073")<score<F("2.05075"))
    eta=F(4,5)
    cost=F(".00001")+F(".0005")
    low=score/7-cost
    check(low>F(2,7)+F(".0067"))
    check(eta*(low-F(2,7))>F(".00537"))
    check((2-F(1))/(7*low-1)<F(".955"))
    print("identity score %.10f retained %.10f"%(score/7,(eta*score+1-eta)/7))
    print("excess floor %.10f retained %.10f"%(low-F(2,7),eta*(low-F(2,7))))


ini,m,cross=start()
f,delay,shift=map(propagate,ini)
p=[column(f,f,j)[0] for j in range(41,385)]
s=F(sum(p),Q**2)
weights=certify(p)
check(sum(t*t for t in cross)<(Q//1000-10**23)**2)
check(sum(t*t for t in m)<(Q*39//10000-10**23)**2)
print("Gram fX TX",*("%.11f"%F(t,Q) for t in m+cross))
both=explore(f,[delay,shift],p,weights,s,m)
T,X=[slopes(data,h,predict(f,g,p,weights,s,h))
     for data,h,g in zip(both,((0,0),m),(delay,shift))]
check(all(a[0]==b[0] for a,b in zip(T,X)))
A=[v[0] for v in T]
B=[a[1:]+b[1:] for a,b in zip(T,X)]
check(sum(A)==1 and all(sum(c)==0 for c in zip(*B)))
print("matrix f bT rT iT bX rX iX")
for a,b in zip(A,B):
    print(*("%.11f"%x for x in [a]+b))
certify_inverse(B)
controls(A,B)
spin_control(A,B)
print("PASS")
