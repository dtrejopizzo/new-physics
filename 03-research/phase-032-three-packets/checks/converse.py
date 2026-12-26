"""QL1-QL4. Standalone integer/rational certificate for nine reports.
Reviewed packet, ratio and walk calculations adapted from 031 checks/six.py.
Run python3 -I -S -B -W error checks/converse.py from the phase directory.
"""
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
    # radius .018, width .005, Cauchy bound 10**7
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
    check(cr**2+ci**2 < (Q*99//100000)**2)
    return [[(x//Q,y//Q) for x,y in line] for line in data], (mr,mi),(cr,ci)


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


def cells(f,gs,p,weights,s):
    # Fixed template ratios, all bright detector cells.
    result=[]
    for start in (0,1):
        signals=[fold(f,g,p) for g in gs]
        for k,w in enumerate(weights):
            first=(start+k)%2
            for i in range(-first,len(p),2):
                block=range(max(0,i),min(len(p),i+2))
                mass=sum(p[j] for j in block)
                avgs=[[sum(p[j]*signal[j][l] for j in block)//mass
                       for l in range(2)] for signal in signals]
                result.append((k,mass,avgs))
                for h,(r,t) in enumerate(avgs):
                    for j in block:
                        u,v=signals[h][j]
                        signals[h][j]=(2*r-u,2*t-v)
    check(len(result)==8625)
    return result


ini,m,mTX=start()
f,delay,shift=map(propagate,ini)
p=[column(f,f,j)[0] for j in range(41,385)]
s=F(sum(p),Q**2)
w=coeffs(49,1/SIGMA)[1::2]
weights=[x/sum(w) for x in w]
raw=cells(f,[delay,shift],p,weights,s)

def quantize(raw):
    result=[]
    for k,mass,avgs in raw:
        row=[]
        den=UNIT**2*Q**2*2
        scale=s*weights[k]*mass*10**16
        for (r,t),(x,y) in zip(avgs,((0,0),m)):
            for num in (r*r+t*t-UNIT**2,2*UNIT*(r-x*UNIT//Q),
                        -2*UNIT*(t-y*UNIT//Q)):
                row.append(scale*num//den)
        (a,b),(c,d)=avgs
        r,t=a*c+b*d,a*d-b*c
        for num in (2*(r-mTX[0]*UNIT**2//Q),-2*(t-mTX[1]*UNIT**2//Q)):
            row.append(scale*num//den)
        result.append(row)
    return result



def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def show(x):
    n=abs(x)*10**10//1
    return ("-" if x<0 else "")+f"{n//10**10}.{n%10**10:010d}"


def root(x):
    return F(isqrt(x*10**24//1)+1,10**12)


def tv(rows,h):
    z=[dot(r,h) for r in rows]
    return F(sum(map(abs,z))+abs(sum(z)),2*10**16)


# Matrix columns, each divided by 100. The third coordinate is half of
# the population difference. The last two emphasize TX.
T=[
    (130,-5,-5,17,7,1,-18),
    (-5,131,2,6,-19,-12,-3),
    (-5,2,122,-4,5,4,5),
    (17,6,-4,198,3,20,20),
    (7,-19,5,3,195,-23,18),
    (1,-12,4,20,-23,700,2),
    (-18,-3,5,20,18,2,700),
]
# First-order Gram correction on the seven selected coefficients.
def project(h):
    b,r,t,d,e,k,u,v=h
    a=-b-d-2*(m[0]*e-m[1]*k+mTX[0]*u-mTX[1]*v)/Q
    # G_02=x+iy, G_12=z+iw, D_10=r+it, D_20=e+ik, D_21=u+iv.
    x,y,z,w=[F(j,Q) for j in m+mTX]
    return [r+(z*e-w*k+x*u-y*v)/2,
            t+(z*k+w*e-x*v-y*u)/2,
            (d-b+x*e-y*k)/2,
            e+(x*(a+d)+z*r+w*t)/2,
            k+(-y*(a+d)+z*t-w*r)/2,
            u+(z*(b+d)+x*r-y*t)/2,
            v+(-w*(b+d)-x*t-y*r)/2]



def gram_check(h):
    # Independent direct calculation of the projected linearization.
    b,r,t,d,e,k,u,v=h
    x,y,z,w=[F(j,Q) for j in m+mTX]
    a=-b-d-2*(x*e-y*k+z*u-w*v)
    D=[[(a,0),(r,-t),(e,-k)],
       [(r,t),(b,0),(u,-v)],
       [(e,k),(u,v),(d,0)]]
    O=(F(0),F(0))
    L=[[O,O,(x,y)],[O,O,(z,w)],[(x,-y),(z,-w),O]]
    def entry(i,j):
        d=list(D[i][j])
        for h in range(3):
            for A,B in ((D,L),(L,D)):
                a,b=A[i][h]
                c,e=B[h][j]
                d[0]+=(a*c-b*e)/2
                d[1]+=(a*e+b*c)/2
        return d
    return entry(1,0)+[(entry(2,2)[0]-entry(1,1)[0])/2]+entry(2,0)+entry(2,1)


def transform(q):
    cols=[]
    for col in T:
        h=[F(i,100) for i in col]
        h[2]*=2
        x=-dot(q[1:],h)/(q[0]+q[3])
        h[2]+=x
        cols.append([x]+h)
        check(dot(q,cols[-1])==0)
    return cols


def energy(rows,cols):
    # Compress the finite certificate itself to integer scores.
    # cols are rational. The common denominator is 100*(q[0]+q[3]).
    den=100*(q[0]+q[3])
    A=[[int(x*den) for x in col] for col in cols]
    check(all(x*den==y for col,a in zip(cols,A) for x,y in zip(col,a)))
    scale=10**5
    points=[]
    total=weighted=0
    for row in rows:
        g=[dot(row,col) for col in A]
        n=dot(g,g)
        if n==0:
            continue
        ratio=F(g[-1]**2+g[-2]**2,n)
        # l_i and price c_i used only to bound the conditional moment.
        l=1+F(".18")*(ratio-F(".58"))
        c=F(".225")+F(".105")*(ratio-F(".58"))
        w=(isqrt(n)+1)*l//1+1
        price=c*scale**2//1
        a=[(x*scale)//w for x in g]
        points.append((w,price,*a))
        total+=w
        weighted+=w*price
    # Upper bound the mean squared positive part for two independent cells.
    # Floors cost < 7/scale per dot argument per unit vector.
    check(all(sum(x*x for x in p[2:])*4<5*scale**2 for p in points))
    cost=0
    for i,(p,x,a,b,c,d,e,f,g) in enumerate(points):
        cost+=p*p*max(0,a*a+b*b+c*c+d*d+e*e+f*f+g*g-2*x+7*scale)**2
        acc=0
        for r,y,h,j,k,l,m,n,o in points[:i]:
            v=a*h+b*j+c*k+d*l+e*m+f*n+g*o-x-y+7*scale
            if v>0:
                acc+=r*v*v
        cost+=2*p*acc
    U=F(total,den*10**16)
    rho=F(2*weighted,total*scale**2)+root(F(8*cost,total**2*scale**4))
    print("mass",show(U),"conditional energy <",show(rho+F("1e-10")))
    return U,rho


rows=quantize(raw)
q=[-sum(z) for z in zip(*rows)]
print("Q increments",*(show(F(t,10**16)) for t in q))
for j in (6,7):
    h=[int(i==j) for i in range(8)]
    print("TX variation",j,show(tv(rows,h)))
cols=transform(q)
check(sum(abs(x) for col in cols for x in col)<40)
check(all(project(h)==gram_check(h) for h in cols))
diag=[project(h)[i] for i,h in enumerate(cols)]
s1,s2=F(".08"),F(".30")
c0=5*s1*s1+2*s2*s2
u,v=F(".9736"),F("1.1781")
check(u*u<1-c0+2*s1 and v*v<1-c0+2*s2)
tr=u*sum(diag[:5])+v*sum(diag[5:])
print("trace",show(tr))
U,rho=energy(rows,cols)
R=F("1.00003")
bound=tr/(R*(U*root(rho/2)+F("1e-7")))
print("K >",show(bound))

check(bound>F("9.062"))
# A direction for the ungrouped record. Rayleigh quotient in g_T+g_X.
v=[F(t,10**6) for t in (10767,2454,-8241,-2171,3370,-38509,1000000,0)]
b,r,t,d,e,k,u,vx=v
x,y,z,w=[F(j,Q) for j in m+mTX]
a=-b-d-2*(x*e-y*k+z*u-w*vx)
# S^* (g_T+g_X) is (x+iy,1+z+iw,1+z-iw).
h=1+z
y0=x*x+y*y
val=(a*y0+(b+d)*(h*h+w*w)+2*(u*(h*h-w*w)-2*h*w*vx)
     +2*((r*x-t*y)*h+(r*y+t*x)*w+(e*x-k*y)*h-(e*y+k*x)*w))
ray=val/(2*h)
check(sum(map(abs,v))<2)
raw_upper=tv(rows,v)+F("2e-9")
raw_lower=(ray-F("1e-9"))/raw_upper
print("ungrouped TV upper",show(raw_upper+F("1e-10")),
      "Rayleigh",show(ray),"K >",show(raw_lower))
check(raw_lower>F("6.88"))
print("PASS")
