"""Coherent pole, tapered five-level capture, Fermi leakage and two comparison tests."""
from fractions import Fraction as F
from itertools import permutations
from math import isqrt, prod

def check(b):
    if not b:
        raise ArithmeticError('tangent test')

def plus(*args):
    return [sum((p[i] for p in args if i<len(p)),F(0)) for i in range(max(map(len,args)))]

def times(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]+=x*y
    return r

def scale(c,a):
    return [c*x for x in a]

def deriv(a):
    return [i*x for i,x in enumerate(a) if i]

def shift(a):
    check(a[0]==0)
    return a[1:]

def integrate(a):
    return sum(x*(1-F(1,10)**(i+1))/(i+1) for i,x in enumerate(a))

def gram(a,b):
    return integrate(times(times([0,2],a),b))

def determinant(A):
    n=len(A)
    s=0
    for perm in permutations(range(n)):
        x=1
        for i,j in enumerate(perm):
            x*=A[i][j]
            if sum(k>j for k in perm[:i])%2:
                x=-x
        s+=x
    return s

def pd(A):
    check(A==list(map(list,zip(*A))))
    for i in range(1,len(A)+1):
        check(determinant([r[:i] for r in A[:i]])>0)

k=[0,1]
u=[0,0,1]
D=[1,0,0,0,F(1,4)]
c=times(times(k,[F(-1,10),1]),[1,-1])
g=times(c,c)
base=times(D,g)
raw=times(D,base)
# f'(k)/D, where f(k^2) = D^2 g.
df=plus(times(D,deriv(g)),scale(2,times(deriv(D),g)))
check(times(D,df)==deriv(raw))
v=[base,scale(F(-1,2),shift(df)),plus(scale(-1,df),scale(F(-1,2),shift(base))),times(u,base),times(k,base)]
G=[[gram(times(D,x),y) for y in v] for x in v]
pd(G)
p=G[0][0]/gram(raw,raw)
B=[[[*deriv(r)],[*deriv(times([0,0,F(1,2)],r))]] for r in v]
J=[[10*sum(integrate(times(a,b)) for a,b in zip(x,y)) for y in B] for x in B]
C=250
pd([[C*C*w-z for w,z in zip(row,col)] for row,col in zip(G,J)])
A=[[G[i][j]/G[0][0]-G[i][0]*G[0][j]/G[0][0]**2 for j in range(1,5)] for i in range(1,5)]
pd(A)
pd([[x-(A[i][i]/1500 if i==j else 0) for j,x in enumerate(row)] for i,row in enumerate(A)])
Q=10**9
def bounds(x):
    a=x*Q
    return a.numerator//a.denominator
def report(label,x,y=None):
    print(label,bounds(x),bounds(x if y is None else y)+1)
report("success",p)
for i in range(4):
    report("squared tangent "+str(i),A[i][i])
def radius(i,j):
    return isqrt(int(Q**2*(1-A[i][j]**2/(A[i][i]*A[j][j]))))
r=[radius(0,2),radius(1,3)]
early=2+F(sum(r),Q)
report("early",early,early+F(2,Q))
def poly(x):
    return determinant([[a*(1 if j<2 else -1)/A[j][j]-x*int(i==j)
                         for j,a in enumerate(row)] for i,row in enumerate(A)])
def root(a,b):
    a,b=F(a),F(b)
    s=poly(a)
    check(s*poly(b)<0)
    for _ in range(45):
        c=(a+b)/2
        if s*poly(c)>0:
            a=c
        else:
            b=c
    report("root",a,b)
    return a,b
roots=[root(x,y) for x,y in [('-1','-.01'),('-.01','0'),('0','.1'),('.1','1')]]
lo,hi=[2+sum(r[i] for r in roots[2:]) for i in range(2)]
report("late",lo,hi)
report("incident early",p*early,p*(early+F(2,Q)))
report("incident late",p*lo,p*hi)
report("incident advantage",p*(early-hi),p*(early+F(2,Q)-lo))
check(p*early>F('2.557') and p*hi<F('2.482'))
check(p*(early-hi)>F('.07578'))
check(1-p>0)
check(1-3000*F(1,4000)>0)
# Continue from cross.py's exact transmitted Gram and two supports.
def exp_low(x):
    check(0 < x < 30)
    t=y=F(1)
    for i in range(1,101):
        t*=x/i
        y+=t
    return y

def blank_utility():
    a=sum((G[0][j]/G[0][0])**2/A[j-1][j-1] for j in (1,2))
    check(a < 4*(1-p)**2)
    return a/(1-p)
omega=blank_utility()
q=F('.998')
report('loss flag bonus',omega)
report('full common',p*lo+omega,p*hi+omega)
report('full early',p*early+omega,p*(early+F(2,Q))+omega)
new=q*p*early+omega-(1-q)*p*omega/(1-p)
report('capture early before contamination',new,new+2*p*q/Q)
report('capture common before contamination',q*p*lo+omega-(1-q)*p*omega/(1-p),
       q*p*hi+omega-(1-q)*p*omega/(1-p))
# A floor exp(-4) > .0183 on input-independent empty records.
t=F(4)**101
for j in range(1,102):
    t/=j
check((exp_low(F(4))+2*t)*F('.0183')<1)
old=(1-F('.0183'))*(p*(early+F(2,Q))+omega)+F('.0183')*omega*(1-p)
report('old price upper expression',old)
# Check gate, determinant and command bounds.
eps=F(250,20000)**2
gap=1-q/(1-eps)
check(gap>F('.001844') and q<(1-eps)**2)
check(exp_low(F('6.3'))*gap>1)
check(exp_low(F('6.2'))+2*F('6.2')**101/prod(range(1,102))<500)
pi=F('3.14159')
upperpi=F('3.14160')
theta=F(10,112)
H=F(35,16*5000)
check(H<F('.00044'))
check(F('.4')**2*2*pi>1 and F('.231')**2*6*pi>1)
bound=F('.232')
check(F('.231')+F('.4')*H<bound)
w=F('3.4')
check(27*gap*w**3>(6*bound)**2)
peak=F('1.85')
check(peak**2>w)
check(F('5.41')**2*gap>bound**2)
check(peak+theta*(F('5.41')+w*peak/2)<F('2.62'))
Cbound=F(2715)
check(Cbound*gap>5*(1+H)**2)
check(F('31.5')+theta**2*Cbound<F('7.30')**2)
check(2*(1+theta*F(3,2))<F('2.27'))
check(4*(50012+2*theta**2*F(6,5))<200049)
# 100 ps clock, t0=100 ps/(2 pi).
check(795<50000*F(1,10)/(2*upperpi) and 50012*F(1,10)/(2*pi)<796)
check(w*2*upperpi*10**10<214*10**9)
check(peak**2*2*upperpi*10**10<465000**2)
check(F('2.62')**2*2*upperpi*10**10<657000**2)
# Fermi sea leakage. Verify the squared fourth derivative norm.
h=[0,0,0,0,35,-84,70,-20]
for _ in range(4):
    h=deriv(h)
check(sum(F(x,i+1) for i,x in enumerate(times(h,h)))==100800)
sea=F(201600*7**7,4*8**8*50**7)/pi
check(sea<F('1.01e-9'))
check(1/exp_low(F(20))<F('2.1e-9'))
startup=F('2.1e-9')
total=2*sea+sea*sea+startup
check(total<F('4.2e-9'))
print('sea, total TV upper x 1e12',1+int(sea*10**12),1+int(total*10**12))
# Reporting statistics. Eight signed groups and two bases.
charge=56*total
a=56*F('.0001')
check(new-charge>F('2.587'))
check(p*hi+omega+56*startup<F('2.519'))
check(old+56*startup<F('2.547'))
for lower,upper,cut,n,margin in [
    ('2.587','2.519','2.553',2000000,'.028'),
    ('2.587','2.547','2.567',6000000,'.014')]:
    g=F(margin)
    check(F(lower)-a-F(cut)>g and F(cut)-a-F(upper)>g)
    e=2*n*g*g/328
    check(exp_low(e)*F('.001')>1)
    print('cut',cut,'launches',10*n,'one-sided ceiling x 1e9',1+int(Q/exp_low(e)))
# A zero-score empty record is guaranteed only with the blank restriction.
check(q*p*early-charge>F('2.551'))
check(F('2.551')-a-F('2.515')>F('.028'))
check(F('2.515')-a-p*hi-charge>F('.028'))
print('PASS')
