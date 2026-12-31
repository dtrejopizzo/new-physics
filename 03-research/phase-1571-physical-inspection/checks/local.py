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
def cost(w,K,r=0,bad=0):
    def term(j,a):
        p=[t*(i in j)+b*(i in w) for i in range(4)]
        return prod((p[i] if i in a else 1-(1-bad)*p[i])+r*((i in j)+(i in w)) for i in K)
    return sum((F(1,4) if j in AB else F(1,8))*term(j,a) for j in words for a in AB)/2
for k in range(5):
    for group in ([words[1]], [w for w in words if w not in AB],words):
        vals=[sum(cost(w,K) for w in group)/len(group) for K in combinations(range(4),k)]
        print(k,len(group),min(vals),max(vals),list(combinations(range(4),k))[vals.index(min(vals))])
s=F(499,500)
for k in (2,3,4):
    K=tuple(range(k))
    depth=4*k-1+4-k
    bad=max(1-s**6+F(9,400),1-s**(2*(4*k-1))+F(1,100))
    S=sum(cost(w,K,e,bad) for w in words if w not in AB)/4
    A=sum(cost(w,K,e,bad) for w in AB)/2
    V=2*(F(2,3)*S+F(1,3)*(F(2,1000)+F(1,25)**2)*A)
    for percent in (30,25,20,15):
        y=F(percent,100)
        old=t,b
        t,b=t*y,b*y
        I=t**4*sum(1/pair(w,0) for w in words)/24
        t,b=old
        oracle=1/(1+N*I)-P
        for copies in (6,8,10,14,20):
            a=y
            for j in range(copies-3):
                q=y*s*F(1599,1600)
                a=s*(q+(1-q)*a)
            a*=s**3
            last=sum(range(4*k,depth+1))
            good=s**(depth+sum(4*i-1 for i in range(1,k+1))+last)*F(1599,1600)**k*(1-F((4-k)**2,1600))*a
            wrong=1-s**last+F((4-k)**2,1600)
            l=(t-e)**2*F(9,10)*(good-wrong)*(1-F(1,10)/D)
            h=(t+e)**2
            noise=32*V/(N*D**2)
            scale=min(2/(l+h),l/(l*l+noise))
            gain=2*scale*l-scale*scale*(l*l+noise)
            U=1-F(199,200)**2*gain+P+F(1,10**12)+4*N*(2*k+1+4*copies)*F(1,10**13)
            print(k,percent,copies,depth+2*copies,up(U),int(oracle*10**6))
            if percent==15 and (k,copies) in [(3,14),(4,8)]:
                assert U<oracle
            if k==4 and copies in (8,10):
                half=N//2
                cut=F(56,100)
                d0=cut+(1-cut)/25
                assert half*(F(2,3)*F(9,10)*F(998,1000)-cut)**2>32
                low=(t-e)**2*F(9,10)*good*(1-F(1,5)/d0)
                cost0=32*V/(half*d0**2)
                z=min(2/(low+h),low/(low*low+cost0))
                risk0=1-F(199,200)**2*(2*z*low-z*z*(low*low+cost0))+P+F(1,10**12)+4*half*(9+4*copies)*F(1,10**13)
                print('half',percent,copies,up(risk0),int(oracle*10**6))
assert 8/F(27,10)**32<F(1,10**12)
group=[w for w in words if w not in AB]
p=[min(sum(cost(w,K) for w in group)/4 for K in combinations(range(4),j)) for j in range(5)]
assert all(2*p[j]<p[j-1]+p[j+1] for j in range(1,4))
assert all(1/p[j]<(4-j)*F(1,4)+j/(4*p[4]) for j in range(1,4))
print('split information ratio',p[2]*(1+1/p[4])/2)
