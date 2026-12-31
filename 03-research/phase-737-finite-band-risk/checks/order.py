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
def edge(w,i,j,upper):
    x,z=bank[i]
    y,u=bank[j]
    rho=D(1)
    for r in tab(w):
        p,q=dot(x,r),dot(y,r)
        if p>q:p,q=q,p
        err=eps*max(sum(map(abs,v[1:])) for v in [x,y])
        assert err<p<=q<1-err
        if upper:p,q=min(p+err,(p+q)/2),max(q-err,(p+q)/2)
        else:p,q=p-err,q+err
        rho=min(rho,(p*q).sqrt()+((1-p)*(1-q)).sqrt())
    return [rho**100000*(a-b)/2 for a,b in zip(z,u)]
for parity in [0,1]:
    cap=max(dot(v,v) for i in range(68) for j in range(i) if (i-j+(i==67))%2==parity for v in [edge(D('1.25'),i,j,True)])
    print('parity',parity,cap,flush=True)
    assert cap<[D('.00332'),D('.01337')][parity]
x,z=bank[8]
y,u=bank[27]
diff=[a-b for a,b in zip(x,y)]
P=D('.021329')
gap=D('.0009964')
Q=P+gap
def information(p):return gap**2/(p*(1-p))
def test(a,b):
    err=eps+(b-a)**2/32
    for r in tab(a)+tab(b):
        if r[1]<err or abs(r[2])+err>D('.014') or r[3]<err+D('.000001'):return False
        h=abs(dot(diff,r))+err*sum(map(abs,diff[1:]))
        for state,ref in [(x,P),(y,Q)]:
            p=dot(state,r)-err*sum(map(abs,state[1:]))
            if p<D('.00001') or p>D('.3') or h*h>=information(ref)*p*(1-p)-D('1e-19'):return False
    return True
leaves=[]
def cover(a,b,depth=0):
    if test(a,b):leaves.append(depth);return
    assert depth<15,(a,b)
    cover(a,(a+b)/2,depth+1)
    cover((a+b)/2,b,depth+1)
cover(D('1.25'),D(3))
print('cells',len(leaves),max(leaves))
def binom(p):
    f=(1-p)**100000
    for k in range(3101):
        if k>=1300:yield f
        f=f*(100000-k)*p/((k+1)*(1-p))
loss=sum(2*a*b/(a+b) for a,b in zip(binom(P),binom(Q)))*sum((a-b)**2 for a,b in zip(z,u))/4
print('risk',loss)
assert loss>D('.01706')
for point in [x,y]:
    for d,g,s,t in product([D('.00029'),D('.00035')],[D(0),D('.0001')],[D(0),D('.02')],[D('.10'),D('.14')]):
        a,b,m,n=[v+w for v,w in zip(point,[d,g,-s,t])]
        assert 0<a<D('.001') and b>D('.9') and a+b<D('.99999') and norm([m,n])<b-D('.0001')
Z=[a-b for a,b in zip(z,u)]
margin=(1/x[1]-1/y[1])*(Z[1]*D('.1')-Z[0]*D('.02'))-norm(Z)*2*D('.0001')/D('.9')
print('projection margin',margin)
assert min(Z)>0 and margin>D('.0002')
print('retained',loss*(1+margin/dot(Z,Z))**2)
assert loss*(1+margin/dot(Z,Z))**2>D('.01710')
counts=[28630,34030,29380,7960]
kept=[28544,33928,29292,7936]
assert sum(kept)+300==100000
assert D('.017022')*max(D(n)/m for n,m in zip(counts,kept))<D('.017075')
