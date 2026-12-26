"""UW1-UW4. Six reports for LF4. Run python3 -I -S -B -W error checks/six.py.
Reviewed quadrature, propagation, coefficients and ratios from filter.py (030).
All table choices and tests use integer/rational arithmetic, no sampled states.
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
    check(mr**2+mi**2 < (Q*3999//1000000)**2)
    check(cr**2+ci**2 < (Q*99//100000)**2)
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


ini,m=start()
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
        result.append(row)
    return result


def groups(rows,u,v,limit):
    weights=[]
    labels=[]
    bal=[0]*5
    # Population split, then balance the four coherence columns.
    adjusted=[a*u+d*v+h*10**7-1463696*b+587008*c+707622*e for a,b,c,d,e,h in rows]
    vectors=[(b,c,e,adjusted[j]//10**7) for j,(a,b,c,d,e,h) in enumerate(rows)]
    scores=[10000*a-10980*d-1468*b+149*c-621*e-602*h for a,b,c,d,e,h in rows]
    chosen=[x>=0 for x in scores]
    target=[sum(row[i] for row,yes in zip(vectors,chosen) if yes) for i in range(4)]
    for j in sorted(range(len(rows)),key=lambda j:-sum(x*x for x in vectors[j])):
        r=vectors[j]
        if abs(scores[j])>limit*max(map(abs,r)):
            continue
        adj=[x-y if chosen[j] else x+y for x,y in zip(target,r)]
        if sum(x*x for x in adj)<sum(x*x for x in target):
            target=adj
            chosen[j]=not chosen[j]
    # Fine scalar correction before subdivision.
    rem=sum(w for yes,w in zip(chosen,adjusted) if yes)
    for j in sorted(range(len(rows)),key=lambda i:-abs(adjusted[i])):
        z=adjusted[j] if chosen[j] else -adjusted[j]
        if abs(rem-z)<abs(rem) and abs(scores[j])*10**7<2000*abs(z):
            rem-=z
            chosen[j]=not chosen[j]
    for yes,(a,b,c,d,e,h) in zip(chosen,rows):
        if yes:
            ranks=[b,c,-b-c]
            i=ranks.index(max(ranks))
        else:
            i=3 if e>=0 else 4
        labels.append(i)
        x=adjusted[len(labels)-1]
        weights.append(x)
        bal[i]+=x
    order=sorted(range(len(rows)),key=lambda j:-abs(weights[j]))
    for first,last in ((0,3),(3,5)):
        for j in order:
            i,w=labels[j],weights[j]
            if first<=i<last:
                k=bal.index(min(bal[first:last]) if w>0 else max(bal[first:last]),first,last)
                if (bal[i]-bal[k])*w>w*w:
                    bal[i]-=w
                    bal[k]+=w
                    labels[j]=k
    return labels


def invert(A):
    d=len(A)
    a=[row[:]+[int(j==i) for j in range(d)] for i,row in enumerate(A)]
    for i in range(d):
        w=a[i][i]
        check(w!=0)
        a[i]=[u/w for u in a[i]]
        for j in range(d):
            if j!=i:
                a[j]=[r-a[j][i]*x for r,x in zip(a[j],a[i])]
    return [row[d:] for row in a]



def faces(A,k):
    # Invert bright rows, with coordinate k set to zero. Last outcome
    # is implicit. Measure all differences of inverse columns.
    inv=invert([row[:k]+row[k+1:] for row in A[:5]])
    cols=[list(c[:k])+[0]+list(c[k:]) for c in zip(*inv)]+[[0]*6]
    bound=0
    for i,x in enumerate(cols):
        for y in cols[:i]:
            v=[a-b for a,b in zip(x,y)]
            pop=abs(v[0])+abs(v[3])
            coh=sum(v[j]**2 for j in (1,2,4,5))
            bound=max(bound,sum(map(abs,v)))
            if k!=5:
                check(pop<22325 and F(1001,1000)*coh < (22325-pop)**2)
    print("deleted",k,"l1 column spread <",bound//1+1)
    if k==5:
        check(bound < 500)
        u=[-sum(d*row[5] for d,row in zip(c,A)) for c in inv]+[F(1)]
        check(all(sum(x*y for x,y in zip(row,u))==0 for row in A))
        check(F(".000146")<u[0]<F(".000147"))
        check(F(".000161")<u[3]<F(".000162"))
        check(sum(map(abs,u))<F("1.3"))
        print("kernel",*(show(x) for x in u))


def show(x):
    n=abs(x)*10**11//1
    return ("-" if x<0 else "")+f"{n//10**11}.{n%10**11:011d}"


def table(rows):
    labels=groups(rows,1468,1613,900)
    print("cell counts",*(labels.count(k) for k in range(5)))
    # Exact integer row sums following B rounding to 1e-16.
    den=10**16
    tmp=[[0]*6 for _ in range(5)]
    base=[F(0)]*5
    for (k,pm,_),row,i in zip(raw,rows,labels):
        base[i]+=s*weights[k]*pm/(2*Q**2)
        for j,x in enumerate(row):
            tmp[i][j]+=x
    base.append(1-sum(base))
    A=[[F(x,den) for x in row] for row in tmp]
    A.append([-sum(col) for col in zip(*A)])
    print("f | delay b Re Im | translate b Re Im")
    for b,row in zip(base,A):
        print(show(b),*(show(x) for x in row))
    for k in (0,3,5):
        faces(A,k)
    # Held states f+(1-i)g/2 with incident normalization.
    for k,(x,y) in zip((0,3),((0,0),m)):
        norm=F(3,2)+F(x+y,Q)
        vals=[b+(r[k]+r[k+1]-r[k+2])/(2*norm) for b,r in zip(base,A)]
        check(min(vals)>0 and sum(vals)==1)
        print("negative phase",*(show(t) for t in vals))
    return A


def converse(A,rows):
    # Terminal cells left ungrouped, one flag by complement.
    col=(10000,-1468,149,-10980,-621,-602)
    z=[sum(x*y for x,y in zip(row,col)) for row in rows]
    D=F(sum(map(abs,z))+abs(sum(z)),2*10**20)
    print("raw contrast TV",show(D))
    E=F("1e-9")
    check(D+3*E<F(".3107"))
    q=A[5]
    check(q[0]-E>F(".56359") and q[3]-E>F(".56359"))
    check(q[0]+F("1.098")*q[3]-3*E>F("1.23758"))
    check(sum(q[i]**2 for i in (1,2,4,5))<(F(".00017911")-2*E)**2)
    a=F(".00017911")/F("1.23758")
    b=F(".00017911")/F(".56359")
    check(F(".99949")**2<1-F(".001")-F(".004")**2)
    check(F(".99949")-b-F("2.31")*a>22200*a*F(".3107"))
    check(F(1,22325)-2*E>F(1,22330))
    print("ideal 22200 < K < 22330")


rows=quantize(raw)
A=table(rows)
converse(A,rows)
print("PASS")
