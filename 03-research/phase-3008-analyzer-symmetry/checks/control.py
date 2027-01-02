from fractions import Fraction as Q
from math import comb,isqrt
n=85
g=Q(12,13)
# Matrix of coefficients in (1+t)^i(1-t)^(n-i).
F=[[comb(n,i)*sum((-1)**(j-u)*comb(i,u)*comb(n-i,j-u) for u in range(j+1)) for j in range(n+1)] for i in range(n+1)]
def integral(i,j):
 if i%2 or j%2:return Q(0)
 return Q(comb(i,i//2)*comb(j,j//2),2**(i+j)*comb((i+j)//2,i//2))
def bound(poly,l,h):
    n=len(poly)-1
    b=[sum(poly[j]*comb(j,i)*l**(j-i) for j in range(i,n+1))*(h-l)**i for i in range(n+1)]
    z=[sum(b[i]*Q(comb(j,i),comb(n,i)) for i in range(j+1)) for j in range(n+1)]
    return min(z),max(z)
S=10**25
def weight(i,j,t):
    x,y=2*i-n,2*j-n
    d=x*x+y*y
    return [2*x*isqrt(S*S//d),2*x*x*S//d,2*x*y*S//d,2*x**3*isqrt(S*S//d)//d,6*x*x*y*isqrt(S*S//d)//d,2*x**4*S//d**2,6*x*x*y*y*S//d**2,8*x**3*y*S//d**2][t]
def moment(t):
    W=[[weight(i,j,t) for j in range(n+1)] for i in range(n+1)]
    T=[[sum(a*b for a,b in zip(row,col)) for col in zip(*W)] for row in zip(*F)]
    P=[Q(0)]*(2*n+1)
    a,b=[(1,0),(2,0),(1,1),(3,0),(2,1),(4,0),(2,2),(3,1)][t]
    for i,row in enumerate(T):
        for j,col in enumerate(zip(*F)):
            if (i+a)%2 or (j+b)%2:continue
            P[i+j]+=integral(i+a,j+b)*sum(x*y for x,y in zip(row,col))/(S*4**n)
    return P
P=moment(0)
B=[u+v for u,v in zip(moment(1),moment(2))]
G=[Q(0)]*(2*n+1)
for j in range(42):
    for i in range(j+1):
        G[2*i+1]+=4*(84-2*j)*Q(comb(2*j,j),4**j)*comb(j,i)*(-1)**i*integral(2*i+2,0)
m0=Q(9886,10000)
C=[x+y for x,y in zip(moment(3),moment(4))]
D=[x+y+z for x,y,z in zip(moment(5),moment(6),moment(7))]
l,h=Q(655,1000),Q(708,1000)
def stats(a,b):
 for n in range(1,5):
    z=[Q(1)]+[Q(0)]*170
    for j,p in enumerate([P,B,C,D][:n],1):
        z=[v+(-1)**j*comb(n,j)*u for v,u in zip(z,p)]
    lo,hi=bound(z,a,b)
    print(n,[int(t*10**10) for t in (lo,hi)])
    assert hi+Q(10**12,S)<[0,Q(".01239"),Q(".000473"),Q(".000031"),Q(".000003")][n]
stats(l,h)
print('credit',int(bound(G,l,h)[0]))
def risk(e,f,k,j,c):
 N=Q(49990,4)*e**4
 L=N-359
 R=1/(L-1)+(N+1041)/(8399*(L-1)**2)+Q(1,10**14)
 d=Q('0.01239');t=Q('0.000473');z=Q('0.000003')
 ratio=1/(1+12500*f**4*j**2*(1-g*g)/(2*(1-j*j*g*g)))
 def arm(h,b,u,v,w):
    den=(1-c*c)*h*h
    A=2*(1+b*b-2*b*k*w)/den
    B=4*b*j*w/den
    err=max((1-u)**2+2*max(0,1-u)*u*d+u*u*t,(1-v)**2+2*max(0,1-v)*v*d+v*v*t)
    if w!=1:err=max((1-u)**2,(1-v)**2)
    return ((A+B*d)*R+2*d*err+z/2+2*t*(1+v)**2*err+
        2*v*v*(A*d+B*t)*R+(A*A+2*A*B*d+B*B*t)*R/8399+Q(1,10**14))/ratio
 ha=Q('.675');hb=Q('.718')
 return arm(ha,Q('.68'),Q('1.414')*k*k/ha,j/ha,1),arm(hb,Q('.68')*c,k/hb,j/hb,c), (200-Q(1,10**10)+L*(1-d)*(1+c)/2)/(12500*e**4)-g
rows=[risk(Q(i,1000),Q(i+1,1000),Q(j,1000),Q(j+1,1000),Q('.897')) for i in range(950,1000) for j in range(655,708)]
print('A,B max and margin min millionths',int(max(a for a,b,m in rows)*10**6),int(max(b for a,b,m in rows)*10**6),int(min(m for a,b,m in rows)*10**6))
assert min(m for a,b,m in rows)>0 and max(max(a,b) for a,b,m in rows)<Q('.931')
assert bound(G,l,h)[0]>200
def passprob(x):
 return sum(comb(20,i)*x**i*(1-x)**(20-i) for i in range(15,21))
assert passprob(Q(1,2))<Q('.05')
assert Q('.707')**2<Q(1,2)
p=passprob((1+Q('.707'))/2)
print('reference false numerator over 2^20',passprob(Q(1,2))*2**20,'nominal pass floor millionths',int(p*10**6))
N0=Q(49990,4)*Q('.95')**4
N1=Q(49990,4)*Q('.97')**4
assert 2*(N0-9000)**2/49990>55
assert 2*(10520-N0)**2/49990>4
assert 2*(N1-10520)**2/49990>11
assert 3*Q(1,2**55)<Q(1,10**14)
assert Q('.638')*p>Q('.59')
from itertools import product
# Conjugation signs in frames (identity, target, transverse, third).
S=[(1,1,1,1),(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]
for i,j in product(range(4),repeat=2):
 assert sum(a[1]*b[1]*a[i]*b[j] for a,b in product(S,repeat=2))==16*int(i==j==1)
print('all 16 signed tensor coefficients checked')
