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
from functools import lru_cache
def angle(t):return Q('.907')-Q('.09')*(t-Q('.95')**4/4)
@lru_cache(None)
def factor(e):
    p=e**4/4
    Z=10**16
    a=p.numerator
    b=p.denominator-a
    v=0
    for i in range(341):
        L=49400*p+i-360
        R=1/L+(49400*p+1041)/(8399*L**2)+Q(1,10**14)
        x=R/(1-angle(Q(i,340))**2)
        v+=comb(340,i)*a**i*b**(340-i)*(1+int(x*Z))
    return Q(1+v//(a+b)**340,Z)
def risk(e,f,k,j):
 c=angle(f**4/4)

 N=Q(49740,4)*e**4
 L=N-359
 R=factor(e)
 d=Q('0.01239');t=Q('0.000473');z=Q('0.000003')
 ratio=1/(1+12500*f**4*j**2*(1-g*g)/(2*(1-j*j*g*g)))
 def arm(h,b,u,v,w):
    den=h*h
    A=2*(1+b*b-2*b*k*w)/den
    B=4*Q('.68')*j/den
    err=max((1-u)**2+2*(1-u)*u*(d if u<1 else Q('.01035'))+u*u*t,(1-v)**2+2*(1-v)*v*(d if v<1 else Q('.01035'))+v*v*t)
    if w!=1:err=max((1-u)**2,(1-v)**2)
    main=(A+B*d)*R
    if w!=1:
        H=Q('.68')*(2*k-Q('.68'))
        R0=1/(L-1)+(N+1041)/(8399*(L-1)**2)+Q(1,10**14)
        main=2*((1-H)*R+H*R0)/den+B*d*R
    return (main+2*d*err+z/2+2*t*(1+v)**2*err+
        2*v*v*(A*d+B*t)*R+(A*A+2*A*B*d+B*B*t)*R/(8399*(1-angle(0)**2))+Q(1,10**14)+Q(22,7)**2/502**2)/ratio
 ha=param;hb=Q('.718')
 return arm(ha,Q('.68'),Q('1.414')*k*k/ha,j/ha,1),arm(hb,Q('.68')*angle(1),k/hb,j/hb,angle(1)), (200-Q(1,10**10)-Q(".02")+L*(1-d)*(1+c)/2)/(12500*e**4)-g


param=Q('.666')
rows=[risk(Q(i,1000),Q(i+1,1000),Q(j,4000),min(Q(j+1,4000),Q('.707107'))) for i in range(950,1000) for j in range(2620,2829)]
print([int(t*10**6) for t in (max(x[0] for x in rows),max(x[1] for x in rows),min(x[2] for x in rows))])
assert 1-bound(P,l,h)[1]-Q(170,S)>Q('.01035')
assert Q('.707107')**2>Q(1,2)
assert all(max(a,b)<Q('.993') and credit>0 for a,b,credit in rows)
assert 2*(49400*Q('.95')**4/4-9000)**2/49400>44
assert 2*Q(130)**2/600>55 and 3*Q(3,8)**44<Q(1,10**14)
assert 49740*2+500+20==100000
# At nominal, full risk and equal-count product floor.
k2=(Q('.9802')*Q('.98'))**2/2
assert Q('.679')**2<k2<Q('.67925')**2
a,b,_=risk(Q('.97'),Q('.97'),Q('.679'),Q('.67925'))
nom=max(a,b)/(1+12500*Q('.97')**4*Q('.67925')**2*(1-g*g)/(2*(1-Q('.67925')**2*g*g)))
print('nominal risk upper millionths',int(nom*10**6)+1)
assert nom<Q('.00161')<Q(1,501)
