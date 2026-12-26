"""Positive samples, certified continuum bounds. Quadrature from phase 032."""
from fractions import Fraction as F
from math import factorial, isqrt


def check(v):
    if not v:
        raise ArithmeticError("positive decoder failed")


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


def rule(lower,upper,n=20,panels=400):
    length=upper-lower
    check(0<length<=2*Q)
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
        yield lower+length*j//(n*panels), length*w//panels



table="""0.123675562536 -0.074304742036 -0.080763659635 0.037331171154 -0.054025888181 0.023967129037 -0.097070682304 -0.032181391585 0.043268104085
0.127265808769 -0.068697509914 -0.073250118554 -0.079614724326 -0.080933818930 0.020395908993 0.056444959811 -0.048872507495 -0.029748388037
0.172424980454 -0.124935038415 0.055213771307 -0.080389456167 -0.128495912640 -0.053202287661 -0.087480210136 0.017549378077 -0.049765538418
0.174314140957 -0.109480176588 0.073234573604 -0.067111543258 -0.138858375717 0.078930491522 0.013514122894 0.037600855893 0.049401701063
0.145378559537 -0.097969725215 0.105065418095 0.028282586910 -0.108542689423 -0.076919052937 0.044647875728 -0.037900471800 0.026222195536
0.131281010192 -0.075809583558 0.005511710242 0.111959687390 -0.092239237826 0.077598677780 0.024526378559 0.004691085374 -0.044238666818
0.003373652500 -0.003069319410 0.000584236663 0.001720877762 0.114758570408 0.005994634954 0.013433483237 0.004008690532 -0.002208035597
0.122258155338 -0.064505334205 -0.085621763262 0.047831760090 -0.075260243786 -0.076753013519 0.032160553531 0.060550195365 0.008347148706
0.000028129717 0.618771429341 0.000025831540 -0.000010359556 0.563597596094 -0.000012488168 -0.000176481321 -0.005445834361 -0.001278520520"""
R=[list(map(F,t.split())) for t in table.splitlines()]
def inverse(A):
 n=len(A)
 W=[list(t)+[int(j==k) for k in range(n)] for j,t in enumerate(A)]
 for j in range(n):
    b=max(range(j,n),key=lambda k:abs(W[k][j]))
    W[j],W[b]=W[b],W[j]
    W[j]=[x/W[j][j] for x in W[j]]
    for k in range(n):
        if j!=k:W[k]=[x-W[k][j]*y for x,y in zip(W[k],W[j])]
 return [r[n:] for r in W]

# Printed first eight reports define an affine map. Complete by subtraction.
Gx,Gy,Wx,Wy=map(F,"-0.003502086563 0.001535671497 -0.000762402883 0.000565366573".split())
def product(x,y,u,v):
    return x*u-y*v, x*v+y*u
def norm2(x,y):
    return x*x+y*y
def minors(v):
    a,b,c,d,e,p,q,r,s=v
    t,u=product(d,e,r,s)
    return a,a*b-norm2(d,e),a*b*c+2*(t*p+u*q)-a*norm2(r,s)-b*norm2(p,q)-c*norm2(d,e)
def mix(u,v,x,y):
    return [a*x+b*y for a,b in zip(u,v)]
def dot(u,v):
    return sum(x*y for x,y in zip(u,v))
def diag(a,b,c):
    return [a,b,c,0,0,0,0,0,0]

gx,wx=norm2(Gx,Gy),norm2(Wx,Wy)
P=[z/(1-gx-wx) for z in [1-wx,1-gx,1,*product(Wx,Wy,Gx,-Gy),-Gx,Gy,-Wx,Wy]]
V=inverse([r[1:] for r in R[:8]])
D=[]
for j in range(9):
    b,d,e,c,p,q,r,s=[sum(z*((k==j)-R[k][0]) for k,z in enumerate(row)) for row in V]
    a=1-b-c-2*(Gx*p-Gy*q+Wx*r-Wy*s)
    D.append([a,b,c,d,e,p,q,r,s])
    # Verify dual and affine trace identities.
    for k in range(8):
        check(R[k][0]+dot(R[k][1:],[b,d,e,c,p,q,r,s])==(k==j))
    print('dual',j+1,*("%.10f"%t for t in D[-1]))
    check(sum(abs(u) for u in [b,d,e,c,p,q,r,s])<24)
    for j0 in (-1,1):
        check(min(minors(mix(D[-1],P,j0,11)))>0)
def test(j,k):
    return mix(D[j],P,3,F(k)-1)
for j in range(9):
    if j!=6:
        check(min(minors(test(j,19)))>0)
check(min(minors(test(6,'24.017715')))>0 and minors(test(6,'24.017714'))[2]<0)
H=mix(test(6,23),diag(1,-F('0.16'),0),1,-10)
print('cone',*("%.7f"%z for z in minors(H)))
check(min(minors(H))>0)
print('all rays 24.017714 24.017715')

# Fixed point, rows ordered as (a,b,c,Re10,Im10,Re20,Im20,Re21,Im21).
def amp(space,L):
    lo,hi=Q//20,41*Q//20
    if space:
        lo,hi=sq(lo),sq(hi)
    n=250 if space else 400
    for u,w in rule(lo,hi,panels=n):
        x=u*u//Q if space else u
        y=u-(4*Q//5 if space else 105*Q//100)
        if not space:
            y=-y
        h=cis(PI*(x-105*Q//100)//(2*Q))[0]
        if space:
            h=h*sq(2*u)//Q
        s=cis((4-L)*y)
        t=cis(8*y)
        a,b=cis(2*PI*x//Q)
        c,d=cis(-32*(u if space else sq(u)))
        vals=[s,product(*s,a,b),product(*s,c,d)]
        z=h*w//Q
        co=[z]
        for k in range(1,33):
            z=z*(4*y)//(k*Q)
            co.append(z)
        yield co,t,[(a//q,b//q) for (a,b),q in zip(vals,(1,Q,Q))]
def fourier(space,L):
    # Each block holds the Taylor data for three amplitudes at one center.
    centers=range(4-L,L,8)
    out={m:[[0]*33 for _ in range(6)] for m in centers}
    for co,(a,b),z in amp(space,L):
        for m in centers:
            data=out[m]
            for j,(r,s) in enumerate(z):
                re,im=data[2*j:2*j+2]
                for k,c in enumerate(co):
                    re[k]+=r*c
                    im[k]+=s*c
                u,v=product(r,s,a,b)
                z[j]=(u//Q,v//Q)
    for m in centers:
        for j in range(3):
            re,im=out[m][2*j:2*j+2]
            for k,(r,s) in enumerate(zip(re,im)):
                if k%2:r,s=-s,r
                if k%4>=2:r,s=-r,-s
                re[k],im[k]=r//Q,s//Q
    return out

# Replacement by report 7. Search certificates chosen after inspection.
def repl(j,eta):
    return mix(D[j],D[6],3/eta,3-3/eta)
def mat(j,k,eta=F('0.8')):
    return mix(repl(j,eta),P,1,F(k)-1)
offsets=[(-20,-12),(-20,10),(-21,-15),(-22,-9),(-19,-4),(-20,7),
         None,(-20,-3),(-19,-24)]
multiple=[3,0,1,3,1,0,None,1,0]
for j in range(9):
    if j==6:continue
    a,b=offsets[j]
    W=mat(j,'23.50')
    check(min(minors(mix(W,diag(a,b,-a-b),1,1)))>0)
    check(min(minors(mix(W,diag(-F('1.65')**2,0,1),1,multiple[j])))>0)
    check(min(minors(mat(j,'23.59',F('0.83'))))>0)
    check(min(minors(mat(j,'24.72')))>0)
print("replacement all rays except 7", "0.83 23.59 0.80 24.72")

def form(data):
    # coefficients of the nine real test functions
    res=[[0]*65 for _ in range(9)]
    for i in range(33):
        a,b,c,d,e,f=[q[i] for q in data]
        for j in range(33):
            r,s,t,u,v,w=[q[j] for q in data]
            for col,vv in zip(res,(a*r+b*s,c*t+d*u,e*v+f*w,2*(a*t+b*u),
                                  2*(b*t-a*u),2*(a*v+b*w),2*(b*v-a*w),
                                  2*(c*v+d*w),2*(d*v-c*w))):
                col[i+j]+=vv
    return res
def poly(M,j):
    co=[int(Q*y) for y in j]
    return [dot(co,v) for v in zip(*M)]
def split(v,h):
    # v((t+h)/2), scaled by 2^64
    z=[w<<(64-i) for i,w in enumerate(v)]
    for i in range(63,-1,-1):
        for j in range(i,64):
            z[j]+=h*z[j+1]
    return z
def prove(v,depth=0):
    if v[0]>sum(map(abs,v[1:])):
        return 1,depth
    check(v[0]>0 and depth<26)
    a,b=prove(split(v,-1),depth+1)
    c,d=prove(split(v,1),depth+1)
    return a+c,max(b,d)
def val(v,p):
    n=0
    for x in reversed(v):
        n=n*p+x
    return n/Q**3
def integral(v,a,b):
    return sum(F(c,j+1)*(b**(j+1)-a**(j+1)) for j,c in enumerate(v))*4/Q**3
def run(space,L,lo,hi,w,l,r):
    tag="X" if space else "T"
    # Post-scan thresholds. All critical comparisons use integers or rationals.
    data=fourier(space,L)
    n=h=0
    event=[F(0)]*9
    alt=0
    for m,z in data.items():
        A=form(z)
        p=poly(A,test(6,hi))
        p[0]-=10**88
        a,b=prove(p)
        n+=a
        h=max(h,b)
        if space:
            for j in range(9):
                if j!=6:
                    p=poly(A,mat(j,'23.50'))
                    p[0]-=10**88
                    alt+=prove(p)[0]
        elif m==20:
            neg=val(poly(A,mat(3,'23.95')),F(7,8))
            den=val(poly(A,P),F(7,8))
            print("T replacement 4", "%.13f"%neg, "%.13f"%den)
            check(neg<-F("1e-8"))
        if abs(w-m)<=4:
            t=F(w-m,4)
            lower=val(poly(A,test(6,lo)),t)
            check(lower<-F("1e-8"))
            print(tag,"obstruction",str(w),"%.10f"%lower)
        l1,r1=max(l,m-4),min(r,m+4)
        if r1>l1:
            for j in range(9):
                v=[x*Q for x in A[j]]
                event[j]+=integral(v,F(l1-m,4),F(r1-m,4))
    print(tag,"certified",lo,hi,n,h,alt)
    print(tag,"event",l,r,*("%.10f"%(v*Q/(2*PI)) for v in event))
    events[tag]=[v*Q/(2*PI) for v in event]
    mu=dot(P,event)*Q/(6*PI)
    nu=dot(D[6],event)*Q/(2*PI)
    g=event[1]*Q/(2*PI)
    print(tag,"mixed delayed dual7 cost",*("%.10f"%v for v in (mu,g,nu,1-nu/mu)))
events={}
run(False,24,'23.643840','23.643842',F('5.368'),4,7)
run(True,224,'23.611498','23.611501',F('-14.481'),-17,-12)

# Two-coordinate finite demonstrations. Fourier events from run() above.
def spectral():
    # cos(2*pi*u)>=0 on the three intersections below.
    E=[0]*9
    for L,H in ((5,25),(75,125),(175,205)):
        for u,w in rule(L*Q//100,H*Q//100,panels=100):
            h=cis(PI*(u-105*Q//100)//(2*Q))[0]
            mass=w*h*h
            v=2*PI*u//Q
            x=-32*sq(u)
            a,b=cis(v)
            c,d=cis(x)
            e,f=cis(x-v)
            for i,z in enumerate((Q,Q,Q,2*a,-2*b,2*c,-2*d,2*e,-2*f)):
                E[i]+=mass*z
    return [F(t,Q**4) for t in E]

def binary(tag,E):
    mu=dot(P,E)/3
    vis=F(41,1000)
    U=[vis*dot(row,E)+(1-vis)*mu for row in D]
    check(min(U)>F('0.003') and max(U)<F('0.98'))
    bits=[int(2**20*u+F(1,2)) for u in U]
    print(tag,"20-bit",*bits)
    print(tag,"mass and gap","%.10f"%mu,"%.10f"%(vis*(E[3] if tag=="E" else E[1]-E[2])))
    for i in range(9):
        check(abs(F(bits[i],2**20)-U[i])<F("0.0000005"))
Z=spectral()
check(abs(Z[0]-F(1,2))<F("1e-9") and abs(Z[3]-F(2*Q,PI))<F("1e-9"))
print("E event",*("%.10f"%v for v in Z))
binary("E",Z)
for tag,E in events.items():
    binary(tag,E)
# Check a conservative lower bound on the flagged mass.
for j,B in enumerate(D):
    a,b,c,d,e,p,q,r,s=B
    h=F('0.112')
    k=F('0.27')
    def upper(x,y):
        return F(isqrt(int((x*x+y*y)*Q*Q))+1,Q)
    err=abs(b)*h*h+abs(c)*k*k+2*(upper(d,e)*h+upper(p,q)*k+h*k*upper(r,s))
    check(1-3*min(0,a-err)*F('1.006')<F('7.9'))
    if j==6:
        check(1-3*(a+err)*F('1.006')>-F('5.9'))
print("flag interval costs < 8, row 7 > -6")
print("PASS")
