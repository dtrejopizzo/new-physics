from fractions import Fraction as F
from math import comb,factorial,isqrt
M=99968
D=14
def power16(v):
    for _ in range(4):
        v=[sum(comb(k,j)*v[j]*v[k-j] for j in range(k+1)) for k in range(D+1)]
    return v
S=[]
for k in range(D+1):
    S.append((M**(k+1)-sum(comb(k+1,j)*S[j] for j in range(k)))//(k+1))
mom=power16([F(sum(comb(k,j)*2**j*S[j] for j in range(k+1)),M**(k+1)) for k in range(D+1)])
def inner(a,b):
    return sum(x*y*mom[i+j] for i,x in enumerate(a) for j,y in enumerate(b))
basis=[]
K=[F(0)]*(D+1)
for i in range(8):
    p=[F(0)]*i+[F(1)]
    for b,norm in basis:
        c=inner(p,b)/norm
        for j,x in enumerate(b):
            p[j]-=c*x
    norm=inner(p,p)
    assert norm>0 and all(inner(p,b)==0 for b,_ in basis)
    basis.append((p,norm))
    for j,x in enumerate(p):
        for k,y in enumerate(p):
            K[j+k]+=x*y/norm
assert sum(x*y for x,y in zip(K,mom))==8
def exp_lo(z):
    return sum(z**k/factorial(k) for k in range(60))
def trace_bounds(t):
    # q lower and upper from alternating Taylor bounds at a small argument
    z=2*t/M
    q=sum((-z)**k/factorial(k) for k in range(8))
    Q=q+z**8/factorial(8)
    assert 0<q<Q<1
    def weighted(r,offset):
        v=[]
        for k in range(D+1):
            v.append(((1+offset)**k+r*sum(comb(k,j)*2**(k-j)*v[j] for j in range(k)))/(1-r))
        w=power16([x/M**(j+1) for j,x in enumerate(v)])
        return sum(x*y for x,y in zip(K,w))
    # translate one digit by M, i.e. add 2 to the sum or 2/16 per digit
    factor=t*(1+F(16,M))
    upper=4*M*weighted(Q,0)/exp_lo(factor)
    lower=4*M*exp_lo(-factor)*(1-1/exp_lo(t))*(weighted(q,0)-16*weighted(Q,F(M,8))/exp_lo(2*t))
    return lower,upper
def up(x):
    return -(-x*10**12//1)
def root(x):
    return F(isqrt(x.numerator*10**30//x.denominator)+1,10**15)
B=32
t=F(9,4)
lo,hi=trace_bounds(t)
assert lo>0 and lo/(1+lo)>F(14,100)
# Uniform midpoint average bounded above by the continuous exponential integral.
W=1/(exp_lo(t)*(2*t)**16)
delta=F(24,100)**8/factorial(8)
area=F(8,5)
change=16*(F(1,100000)+F(1,M))
r=(F(1,10**11)+F(1,50)+area*(F(3,800)*change+delta))**2
single=4*(M-B)*area**2*(root(W)+delta)**2/(1-r)
repeat=hi*B/M
thermal=single+repeat
joint=F(8971910722,10**12)+4*thermal
sep=F(1234628247050,10**12)-4*thermal
assert (16+2*9999)<M
assert exp_lo(-2*t)/2>F(1,200)
assert exp_lo(F(50))>10**12
print('inverse temperature',t)
print('all projected defect lower and upper trillionths',int(lo*10**12),up(hi))
print('all projected distance lower trillionths',int(lo/(1+lo)*10**12))
for name,x in [('single visits',single),('revisits',repeat),('thermal TV',thermal),('joint risk',joint)]:
    print(name,'upper trillionths',up(x))
print('separate lower trillionths',int(sep*10**12))
assert joint<F(1,100) and sep>1
