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
    return [2*x*isqrt(S*S//d),2*x*x*S//d,2*x*y*S//d][t]
def moment(t):
    W=[[weight(i,j,t) for j in range(n+1)] for i in range(n+1)]
    T=[[sum(a*b for a,b in zip(row,col)) for col in zip(*W)] for row in zip(*F)]
    P=[Q(0)]*(2*n+1)
    a,b=[(1,0),(2,0),(1,1)][t]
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
l,h=Q(673,1000),Q(686,1000)
def gain2(p,mu):return ((p*p+(1-p)**2)*mu)**2/2
assert l*l<gain2(Q(988,1000),Q(976,1000))<gain2(Q(992,1000),Q(984,1000))<h*h
m0=Q(9886,10000)
c=Q(895,1000)
s=1-c*c
k0=Q(6795,10000)
mu0=Q(98,100)
delta=Q(1,10**14)
def attempt(e,f,low,hi):
    N=12500*e**4
    L=N-359
    assert (N-9000)**2*2/50000>60
    assert 2*130**2/600>55
    R=1/L+(N+680+361)/(8400*L**2)+delta
    m=Q(98835,100000)
    diff=Q(28,100000)
    var=Q(31,100000)
    sin2=Q(229,10000)
    a,b=low/k0,hi/k0
    d=max(abs(a-1),abs(b-1))
    j=b*Q(984,980)
    r=max(abs(a*Q(976,980)-1),abs(j-1))
    u=2*(1/k0**2-2*m0*a*m+m0*m0)*R
    v=2*(1/k0**2-c*c*(2*m0*a*m-m0*m0))*R
    def cosine(t,noise):
        return t*t*noise+(1-t*a)**2*var+2*(1-t*a)*t*d*m0*diff+(t*d*m0)**2
    A=cosine(Q(1,2),u)+u/(mu0**2*s*m0*m0)+sin2*(j*j*var/m0**2+2*j*r*diff/m0+r*r)
    B=cosine(Q(1,2),v/c**2)+Q(95,100)**2*v/s+sin2*(1-Q(95,100)*a)**2
    lower=1/(1+12500*f**4*hi**2*(1-g*g)/(2*(1-hi**2*g*g)))
    return A+delta,B+delta,lower,(201-600*delta+L*m*(1+c)/2)/N-g
ml,mh=bound(P,l,h)
rl,rh=bound(B,l,h)
vl,vh=bound([v-2*m0*u+(m0*m0 if i==0 else 0) for i,(u,v) in enumerate(zip(P,B))],l,h)
print('moment bounds in billionths (floors)',*[int(z*10**9) for z in (ml,mh,rl,rh,vh)])
assert ml-Q(170,S)>Q(98835,100000)
assert max(mh-m0,m0-ml)+Q(170,S)<Q(28,100000)
assert vh+Q(342,S)<Q(31,100000)
assert 1-rl+Q(2,S)<Q(229,10000)
assert bound(G,l,h)[0]>201
assert 3*Q(1,2**55)<delta
rows=[attempt(Q(e,1000),Q(e+1,1000),l+i*(h-l)/13,l+(i+1)*(h-l)/13) for e in range(960,980) for i in range(13)]
assert all(max(a,b)<Q(897,1000)*z and margin>0 for a,b,z,margin in rows)
print('max upper A,B, max ratio, min score slack in millionths (floors)',
      *[int(p*10**6) for p in (max(t[0] for t in rows),max(t[1] for t in rows),max(max(a,b)/z for a,b,z,_ in rows),min(t[3] for t in rows))])
assert max(max(a,b) for a,b,_,_ in rows)<Q(1505,10**6)
