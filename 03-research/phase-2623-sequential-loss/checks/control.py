from fractions import Fraction as F
from math import comb,isqrt
q,v=F(96,625),F(2,5)
a=v*v/2
def bits(i):return bin(i).count('1')
def quantum(n):
    R=range(2**n)
    def key(i,j):return bits(i),bits(j),bits(i&j)
    pairs={key(i,j):(i,j) for i in R for j in R if bits(i)>bits(j)}
    def rho(i,j):
        d=abs(bits(i)-bits(j))
        return v**bits(i^j)*[1,v/2][d]/2**n if d<=1 else F(0)
    def deriv(i,j):return 2*(bits(i)-bits(j))*rho(i,j)
    def L(i,j,k):return int(key(i,j)==k)-int(key(j,i)==k)
    rows=[[sum(rho(i,t)*L(t,j,k)+L(i,t,k)*rho(t,j) for t in R) for k in pairs]+[2*deriv(i,j)] for i,j in pairs.values()]
    for h,row in enumerate(rows):
        c=row[h]
        row[:]=[x/c for x in row]
        for j,b in enumerate(rows):
            if h!=j:
                b[:]=[x-b[h]*y for x,y in zip(b,row)]
    def mat(i,j):return sum(row[-1]*L(i,j,k) for k,row in zip(pairs,rows))
    # Check the full Sylvester system independently of orbit selection.
    M=[[mat(i,j) for j in R] for i in R]
    P0=[[rho(i,j) for j in R] for i in R]
    for i in R:
        for j in R:
            assert M[i][j]==-M[j][i]
            assert sum(M[i][k]*P0[k][j]+P0[i][k]*M[k][j] for k in R)==2*deriv(i,j)
    assert sum(M[i][j]*deriv(i,j) for i in R for j in R)/v**4<F([2622582,3298917,3905998][n-3],10**6)
    def coeff(k,t):
        return sum(mat(i^((1<<k)-1),i)*(-1)**(bits(i&((1<<t)-1))+t//2) for i in R)/2**n/v**2
    return coeff(1,1),coeff(2,1),coeff(3,1),coeff(3,3)
def floor_state(n,k):
    R=range(2**n)
    rows=[[v**bits(i^j)*[1,v/2,0][min(2,abs(bits(i)-bits(j)))]-F(k,100)*(i==j) for i in R] for j in R]
    for h,row in enumerate(rows):
        assert row[h]>0
        for b in rows[h+1:]:b[:]=[x-b[h]*y/row[h] for x,y in zip(b,row)]
for n,k,c,b in [(3,77,878,62),(4,70,835,54),(5,64,799,47)]:
    floor_state(n,k)
    C,B,H,Y=quantum(n)
    assert C>F(c,1000) and abs(B)<F(b,1000)
    if n==3:assert max(H*H+Y*Y,2*H*H)<F(96,1000)**2
    r=F(b,1000)
    C0=F(c,1000)
    assert (C0-r)**2>F([665,609,565][n-3],1000)
    assert r/(C0-r)<F(77,1000) and r*r/(C0*(C0-r))<F(6,1000)
    if n==3:
        r=2*r+F(96,1000)
        t=r+F(96,1000)
        assert (C0-r)**2>F(43,100) and t/(C0-r)<F(1,2) and t*r/(C0*(C0-r))<F(13,100)
    print('positive pivots and local projections',n)
k,h=F(49,100),F(38,100)
class P(list):
    def __add__(s,t):
        if not isinstance(t,P):t=P([t])
        return P([(s[i] if i<len(s) else 0)+(t[i] if i<len(t) else 0) for i in range(max(len(s),len(t)))])
    __radd__=__add__
    def __neg__(s):return P([-x for x in s])
    def __sub__(s,t):return s+-t
    def __rsub__(s,t):return -s+t
    def __mul__(s,t):
        if not isinstance(t,P):t=P([t])
        r=P([0]*(len(s)+len(t)-1))
        for i,x in enumerate(s):
            for j,y in enumerate(t):r[i+j]+=x*y
        return r
    __rmul__=__mul__
def positive(p,n=512):
    assert len(p)<=n+1
    assert all(sum(x*F(comb(i,k),comb(n,k)) for k,x in enumerate(p) if k<=i)>0 for i in range(n+1))
z=P([0,1])
def test(w,g,s,b,l):
    w,g,s,b,l=F(w,1000),F(g,1000),F(s,1000),F(b,10000),F(l,10**7)
    positive(w-8*b*g*(2-3*k+(4*k-5*h)*z+6*h*z*z)-4*b*b/l*(1-z)*(1+k*z+h*z*z)*(1+k*z+h*z*z),512)
    return (8*b*s,l)
w=[comb(5,j)*q**j*(1-q)**(5-j) for j in range(6)]
Q=[0,1,F(1857375,10**6),F(2622582,10**6),F(3298917,10**6),F(3905998,10**6)]
scale=98*v**4/(1+5*q)
oracle=scale*sum(x*y for x,y in zip(w,Q))
R=F(1045,1000)
assert oracle<R
p=q/196
N=100000
base=extra=F(0)
def charge(weight,W,G,S,b,l,bb,ll):
    global base,extra
    c,t=test(W,G,S,b,l)
    d,u=test(W,G,S,bb,ll)
    assert u>t
    base+=weight*(c-t*p*(N+12*R))
    extra+=weight*t*p*(R-1)
    return weight*(d-c-(u-t)*p*N)/2,weight*(u-t)*p*(1-R/2)/2
first=w[1]*(1-F(2,25)**2)+w[2]*F(849,1000)
single=first+(77*w[3]*F(878,1000)**2+70*w[4]*F(835,1000)**2+64*w[5]*F(799,1000)**2)/100
terms=[charge(single,1000,1000,1000,116,5671,128,6949),
       charge(w[2],842,1093,928,91,4150,100,5044),
       charge(77*w[3]/100,665,1077,994,77,3780,84,4522),
       charge(70*w[4]/100,609,1077,994,70,3410,77,4180),
       charge(64*w[5]/100,565,1077,994,65,3170,72,3920),
       charge(77*w[3]/100,430,1500,870,43,1850,47,2230)]
offset,slope=[x*F(98,100) for x in map(sum,zip(*terms))]
assert slope>extra and offset<0
loss=base+extra*offset/slope
for x in [0,-offset/slope,N]:
    ratio=oracle-scale*(base-extra*x+max(0,offset+slope*x))
    print('allocation floor',int(x),'upper ppb',int(ratio*10**9)+1)
assert oracle-scale*loss<1
assert -offset/slope>8000
assert 25*q*(1-q)/(2*(1+5*q)*8000*(F(1,2)-F(5,8000))**2)<F(2,100)
assert oracle-scale*loss<F(999771,10**6)
