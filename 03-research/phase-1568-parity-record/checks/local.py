from fractions import Fraction as F
from math import comb,factorial
pi=F(22,7)
def moment(n):
    return sum(comb(8,j)**2*((2*j-8)*pi)**n for j in range(9))/comb(16,8)
# D(s) and exp(a s) match through quadratic order.
# compensated transfer coefficients c_n, absolute majorants
l,h=F(1414213,10**6),F(1414214,10**6)
assert l*l<2<h*h
u,a=F(2613125,10**6),F(2613127,10**6)
assert u*u<4+2*l<4+2*h<a*a
D=[(1,1),(u,a),(2+l,2+h),(u,a),(1,1)]
C=[(1,1),(0,0),(0,0)]
for n in range(3,8):
    terms=[[v*w for v in D[j] for w in C[n-j]] for j in range(1,5) if j<=n]
    C.append((u**n/factorial(n)-sum(map(max,terms)),a**n/factorial(n)-sum(map(min,terms))))
c=[max(abs(x),abs(y)) for x,y in C]
rem=a**8/factorial(8)+sum(D[j][1]*c[k] for j in range(5) for k in range(8) if j+k>=8)
assert rem<6 and c[6]<F(7,100)
N=100000
r=F(1,10**10)
B=400
dt=F(2,10**6)
R=rem*moment(8)/B**8+dt**2*moment(2)/2+dt*(F(2,5)*moment(4)/B**3+3*(20*moment(4)+moment(6)/20)/(2*B**4))
s=(1-r)*(1-c[6]*moment(6)/B**6)
d=1-(s-R)**2
P=4*N*(14*(d/(1-d)+2*R/(s-R))+22*F(1,10**13))
assert c[3]<F(2,5) and a**4/24+1<3
from fractions import Fraction as F
from itertools import combinations
from math import prod
words=list(map(frozenset,combinations(range(4),2)))
AB=(words[0],words[-1])
t,b=F(1,10),F(89,100)
e=F(1,1000)
def pair(w,r,targets=AB):
    def term(j,a):
        p=[t*(i in j)+b*(i in w) for i in range(4)]
        return prod((p[i] if i in a else 1-p[i])+r*((i in j)+(i in w)) for i in range(4))
    return sum((F(1,4) if j in AB else F(1,8))*term(j,a) for j in words for a in targets)
from math import comb
def subsets(w,k):
    return [frozenset(v) for v in combinations(w,k)]
def mass(k,r):
    return sum(pair(w,r) for w in subsets(range(4),k))/comb(4,k)
S=sum(pair(w,e) for w in words if w not in AB)/4
A=pair(AB[0],e)
V=F(2,3)*S+F(1,3)*(F(2,1000)+F(1,25)**2)*A
D=F(58,100)+F(42,100)/25
assert N*(F(2,3)*F(9,10)*F(998,1000)-F(58,100))**2>32
L=1/(1+N*t**4/(4*mass(2,0)))-P
T=1/(1+N*t**4/(8*mass(2,0)))-P
def up(x):return -(-x*10**6//1)
def corrected(w,eta):
    def term(j,a):
        p=[t*(i in j)+b*(i in w) for i in range(4)]
        return prod((p[i] if i in a else 1-(2*eta-1)*p[i])+e*((i in j)+(i in w)) for i in range(4))
    return sum((F(1,4) if j in AB else F(1,8))*term(j,a) for j in words for a in AB)
for percent in (40,30):
    y=F(percent,100)
    old=t,b
    t,b=t*y,b*y
    I=t**4*sum(1/pair(w,0) for w in words)/24
    t,b=old
    oracle=1/(1+N*I)-P
    s=F(499,500)
    bad=1-s**4+F(1,400)
    eta=1-bad/2
    S=sum(corrected(w,eta) for w in words if w not in AB)/4
    A=corrected(AB[0],eta)
    V=F(2,3)*S+F(1,3)*(F(2,1000)+F(1,25)**2)*A
    for copies in (8,10,12,14,16):
        a=y
        for j in range(copies-3):
            q=y*s*F(1599,1600)
            a=s*(q+(1-q)*a)
        a*=s**3
        good=s**36*F(1599,1600)**4*F(99,100)*a**5
        wrong=1-s**10+F(1,100)
        l=(t-e)**2*F(9,10)*(good-wrong)*(1-F(1,10)/D)
        h=(t+e)**2
        noise=32*V/(N*D**2)
        k=min(2/(l+h),l/(l*l+noise))
        gain=2*k*l-k*k*(l*l+noise)
        U=1-F(199,200)**2*gain+P+F(1,10**12)+4*N*(10+12*copies)*F(1,10**13)
        print(percent,copies,12+6*copies,5+6*copies,int((good-wrong)*10**6),up(U),int(oracle*10**6))
        if percent==30 and copies==10:
            assert U<oracle and copies+4==14
assert 8/F(27,10)**32<F(1,10**12)
def record(x):
    return tuple(bin((x>>(2*i))&3).count("1")%2 for i in range(4))+(bin(x&170).count("1")%2,)
def score(x):
    p=record(x)
    return (1-2*p[4]) if all(p[:4]) else 0
periods=[v for v in range(256) if all(score(x)==score(x^v) for x in range(256))]
assert len(periods)==8 and all(record(v)==(0,)*5 for v in periods)
for x in range(256):
    assert score(x)==prod(((x>>(2*i))&1)-((x>>(2*i+1))&1) for i in range(4))

for i in range(4):
    ops=[(2*i+1,4)]
    if i<2:
        ops.extend((2*j+(i if j==0 else 1-i),j) for j in range(4))
    assert all(len(set(col))==len(ops) for col in zip(*ops))
