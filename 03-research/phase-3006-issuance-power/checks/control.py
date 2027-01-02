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
c=Q('.897')
def moments(l,h):
    lo,hi=bound(P,l,h)
    second=bound([v-2*u for v,u in zip(B,P)],l,h)[1]+1+Q(342,S)
    z=1-lo+Q(170,S)
    if h==Q(".655"): assert 1-hi-Q(170,S)>Q(".01238") and ((1+c*c)*second+2*c*z*z)/(1+c)**2<Q(".000325")
    else: assert z<Q(".01141")
    print('D1,D2',int((1-hi)*10**9),int(z*10**9),int(((1+c*c)*second+2*c*z*z)/(1+c)**2*10**9))
moments(Q('.650'),Q('.655'))
moments(Q('.679'),Q('.680'))
def tail(a,d):
    p=(1+a*(1-d))/2
    u=p.numerator
    v=p.denominator-u
    N=10000
    m=(N+1)*u//(u+v)
    scale=10**25
    total=scale
    hit=scale*int(m>=8161)
    for direction in (-1,1):
        w=scale
        i=m
        while w and 0<=i+direction<=N:
            if direction==1:w=w*(N-i)*u//((i+1)*v)
            else:w=w*i*v//((N-i+1)*u)
            i+=direction
            total+=w
            if i>=8161: hit+=w
    return Q(hit,total+10**9),Q(hit+10**9,total)
assert tail(Q('.650')*(1+c)/2,0)[1]<Q('.05')
def major(d):return Q('.085')-6*d+120*d*d
for i in range(250):
    d=Q(i,10000)
    assert tail(Q('.655')*(1+c)/2,d)[1]<major(d+Q(1,10000))
assert major(Q('.025'))>0
assert Q('.085')-6*Q('.01238')+120*Q('.000325')<Q('.05')
for i in range(360):
    d=Q(i,10000)
    assert tail(Q('.6442'),d+Q(1,10000))[0]>Q('.936')-26*d
k2=(Q('.9802')*Q('.98'))**2/2
assert Q('.679')**2<k2<Q('.680')**2 and k2*((1+c)/2)**2>Q('.6442')**2
assert 2*(10520-12500*Q('.95')**4)**2/50000>4
assert 2*(12500*Q('.97')**4-10520)**2/50000>11
assert 2*Q(90)**2/520>30
assert Q('.936')-26*Q('.01141')-Q(1,2**11)-Q(2,2**30)>Q('.638')
print('threshold 8161, false < .05, nominal issuance > .638')
for per in (1,2,5,10):
    a=Q('.6442')*(1-Q(2*per,1000))
    vals=[tail(a,Q(i+1,5000))[0] for i in range(500)]
    best=max((min(min(y+Q(i*j,5000) for i,y in enumerate(vals)),Q(j,10))-j*Q('.01261'),j) for j in range(1,32))
    print(per,best[1],int((best[0]-Q(1,2**11)-Q(2,2**30))*10000))
assert 1-bound(P,Q('.65'),Q('.68'))[0]+Q(170,S)<Q('.01261')
assert k2*Q('.98')**2>Q('.655')**2
