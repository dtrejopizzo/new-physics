from decimal import Decimal as D, getcontext
getcontext().prec=48
N=24000
pi=D('3.141592653589793238462643383279502884197169399')
def sc(x):
    s=c=D(1)
    for i in range(24,0,-1):
        s=1-x*x*s/(2*i*(2*i+1))
        c=1-x*x*c/(2*i*(2*i-1))
    return x*s,c
def ramp(t):
    return 4*(t+(-t).exp()-1) if t>0 else D(0)
pulses=range(4)
mom=[[[D(0)]*71 for _ in range(3)] for _ in pulses]
energy=[D(0)]*4
out=[[D(0)]*4 for _ in pulses]
for i in reversed(range(N)):
    t=D(2*i+1)/(2*N)
    x=t-D('.6')
    u,v=sc(3*x)
    s,c=sc(5*x)
    f=u/x/(3*pi).sqrt()
    g=(v-c)/x/(2*pi).sqrt()
    def pulse(a,b):
        y=t-D(a)/8
        z=t-D(b)/8
        return ramp(y)-ramp(y-D('.25'))-ramp(z)+ramp(z-D('.25'))
    left,right=pulse(0,3),pulse(2,6)
    bank=[left,right,pulse(0,6),pulse(4,6)]
    for j,h in enumerate(bank):
        w=h*(-energy[j]/2-h*h/(4*N)).exp()/N
        energy[j]+=h*h/N
        for k in range(71):
            mom[j][0][k]+=w
            mom[j][1][k]+=w*f
            mom[j][2][k]+=w*g
            w*=t
from math import factorial,comb
def coeff(a,b,k):
    return sum((-1)**l*comb(k,l)*a[k-l]*b[l] for l in range(k+1))/factorial(k)*(-1)**(k//2)
polys=[]
for E,(m,f,g) in zip(energy,mom):
    pol=[[D(0)]*72 for _ in range(4)]
    pol[0][0]=(1-(-E).exp())/2
    for k in range(71):
        if k%2==0:
            pol[0][k+1]=-coeff(m,m,k)/(2*pi*(k+1))
            pol[1][k]=(coeff(f,f,k)+coeff(g,g,k))/2
            pol[2][k]=coeff(f,g,k)
        else:pol[3][k]=-coeff(f,g,k)
    polys.append(pol)
def evaluate(p,x):
    v=D(0)
    for a in reversed(p):v=v*x+a
    return v
def rows(w):
    k=5-w
    return [[D(1),evaluate(a,w)+evaluate(b,k),evaluate(c,k),evaluate(d,k)] for a,b,c,d in polys]
def solve(A):
    B=[r+[D(i==j) for j in range(len(A))] for i,r in enumerate(A)]
    for i in range(len(A)):
        pivot=max(range(i,len(A)),key=lambda j:abs(B[j][i]))
        B[pivot],B[i]=B[i],B[pivot]
        if abs(B[i][i])<D('1e-30'):return None
        B[i]=[v/B[i][i] for v in B[i]]
        for j in range(len(A)):
            if j!=i:B[j]=[a-B[j][i]*b for a,b in zip(B[j],B[i])]
    return [r[len(A):] for r in B]
from functools import lru_cache
@lru_cache(None)
def tab(w):
    return rows(w)
from itertools import product
eps=D(".0000004")
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def norm(x):return dot(x,x).sqrt()
raw="""
-0.72584 -0.66852 -2.24517 0.58624 -1.55004 0.7741 0.61912
0.30758 -1.09699 0.28424 -1.56005 -0.42272 -0.7389 0.7603
0.30432 -1.10142 0.28233 -1.54619 -0.45146 -0.74073 0.75679
0.2946 -1.07551 0.29671 -1.48662 -0.36269 -0.67528 0.76795
0.31349 -1.08138 0.30573 -1.51722 -0.39618 -0.68435 0.76462
0.33939 -1.06082 0.3267 -1.58183 -0.38121 -0.69213 0.76926
0.24547 -1.04457 0.33732 -1.49602 -0.38883 -0.6568 0.77001
-0.07755 -0.18472 0.85454 2.54313 -1.01972 -0.19676 0.80373
-0.07747 -0.17907 0.89792 2.32846 -1.0007 -0.24816 0.79725
-0.099 -0.18014 0.93962 2.46122 -0.96993 -0.22816 0.79427
-0.17563 -0.19403 0.96364 2.65328 -0.92952 -0.189 0.79603
-0.16118 -0.19144 1.04503 2.5937 -0.88375 -0.18471 0.78672
-0.2166 -0.19918 1.12047 2.561 -0.87602 -0.21184 0.7756
-0.13346 -0.18391 1.27027 2.61092 -0.84234 -0.20229 0.75904
-0.06346 -0.1716 1.45493 2.85506 -0.87344 -0.2028 0.73818
-0.177511 -0.185846 0.885794 2.003024 -1.025807 -0.212112 0.802708
0.072947 -0.33526 0.812642 1.735786 -0.947121 -0.201679 0.789288
"""
bank=[]
for line in raw.strip().splitlines():
    d,x,y,h,k,j,l=map(D,line.split())
    n=norm([x,y])
    e=[x/n,y/n]
    v=[d/10000,D('.04949'),x/10,y/10]
    u=[h/10000,D(0),k/10,j/10]
    c=[D('.0005'),D('.9495'),-l*e[0],-l*e[1]]
    for s,t in product([-1,1],repeat=2):
        a,b,m,o=[ci+s*vi+t*ui for ci,vi,ui in zip(c,v,u)]
        assert 0<a<D('.001') and D('.9')<b and a+b<1 and norm([m,o])+D('.000001')<b
        bank.append(([a,b,m,o],[m/b,o/b]))
assert len(bank)==68
A=[tab(D(w))[i] for w,i in [(-10,2),(4,2),('6.75',2),(-10,3)]]
B=solve(A)
assert max(abs(dot(r,c)-D(i==j)) for i,r in enumerate(B) for j,c in enumerate(zip(*A)))<D('1e-36')
assert max(sum(map(abs,r)) for r in B)<D(10000)
M=[D('.001')+r[1]+norm(r[2:])+3*eps for r in A]
assert all(D('.001')<m<D('.2') for m in M)
sd=[(m*(1-m)).sqrt() for m in M]
def size(v):return abs(v[1])+norm(v[2:])
def apply(s):return [dot(r,s) for r in B]
def cube(w):
    return max(size(apply([a*b for a,b in zip(w,t)])) for t in product([-1,1],repeat=4))
C=cube(sd)
E=cube([D('1.42')*eps]*4)+D('1e-30')
K=C/(1-E)
print('cube',C,E,K)
print('segment risk',K*K/D(81000))
assert K<D('34.5')
# Translated hull using a nominal affine row
x=bank[8][0]
y=bank[27][0]
center=[D('.00032'),D('.00005'),D('-.01'),D('.12')]
a=[i+j for i,j in zip(x,center)]
b=[i+j for i,j in zip(y,center)]
v=[j-i for i,j in zip(a,b)]
r=A[0]
gap=abs(dot(r,v))
width=[D('.00003'),D('.00005'),D('.01'),D('.02')]
bias=dot(list(map(abs,r)),width)+3*eps
L=size(v)/D('.9')
noise=sd[0]/D(100000).sqrt()
R=(L*((noise**2+bias**2).sqrt()/gap)+size(width)/D('.9'))**2
print('hull',gap,bias,L,R)
assert R<D('.006')
assert K<D('34.38') and R<D('.005222')
width=D('.00023')
tube=(D('34.38')/D('.9')*((D('.00001')+width**2).sqrt()+width))**2
print('tube risk',tube)
assert tube<D('.0169')
from fractions import Fraction as F
Aq=[[F(x) for x in r] for r in A]
def det(a):
    if not a:return F(1)
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in a[1:]]) for j,x in enumerate(a[0]))
exact=[[(-1)**(i+j)*det([r[:i]+r[i+1:] for r in Aq[:j]+Aq[j+1:]])/det(Aq) for j in range(4)] for i in range(4)]
assert all(abs(v-F(w))<F(1,10**35) for row,col in zip(exact,B) for v,w in zip(row,col))
assert C/(1+E)>D('34.37')
print('exact inverse checked')
