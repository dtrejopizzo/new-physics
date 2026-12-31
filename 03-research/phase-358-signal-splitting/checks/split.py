from itertools import product
signs=(-1,1)
edges=[]
for x,y in product(range(2),repeat=2):
    for s,t in product(signs,repeat=2):
        H=(-1)**(x*y)*s*t
        d=(-1)**y if x==0 else -H
        w=1+H*(-1)**y if x==0 else 1
        if w: edges.append((2*x+(s>0),2*y+(t>0),H,d,w))
def score(u):
    def f(i,j,H,d,w):
        if u[i]*u[j+4]!=H:return 0
        return w*(18 if u[i]==d else 11)
    return [f(*e) for e in edges]
tab={u:score(u) for u in product(signs,repeat=8)}
assert max(map(sum,tab.values()))==174
sat=[u for u in tab if sum(tab[u])==174]
print(len(sat),sorted(set(map(sum,tab.values()))))
def distance(u,v):
    return sum(max(0,a-b) for a,b in zip(tab[u],tab[v]))
gap,u,v=max((distance(u,v),u,v) for u in sat for v in sat)
print(gap,u,v,tab[u],tab[v])
print(max((sum(max(a,b) for a,b in zip(tab[i],tab[j])),i,j) for i in tab for j in tab))
from fractions import Fraction as F
from math import factorial
from functools import lru_cache
from itertools import product
P,S,a,b,k=map(F,['.09','.16','.04','1/3','.005622'])
d=P/S
@lru_cache(None)
def expm(x):
    if x>100: return expm(x/4)**4
    assert 0<=x<=100
    # Exact alternating polynomial, then directed rounding to a grid.
    m=360
    assert 100**(m+1)*10**20<factorial(m+1)
    v=F(1)
    for i in range(m,0,-1):
        v=1-x*v/i
    return F((v*10**18)//1,10**18)
def integral(L,c,p,A,B):
    y=c*c*L+c*p*L**2+p*p*L**3/3
    terms=[(a,A),(b,B)]
    for t,v in terms:
        e=expm(L/t)
        y+=2*v*(c*t*(1-e)+p*t*(t-(t+L)*e))
    for (t,v),(s,w) in product(terms,repeat=2):
        r=t*s/(t+s)
        y+=v*w*r*(1-expm(L/r))
    return y
def energy(T):
    A=S*a*a/(a-b)
    B=-S*b*b/(a-b)
    return integral(d,-S*(a+b),S,A,B)+integral(T-d,P,0,A*(expm(d/a)-1),B*(expm(d/b)-1))
from math import isqrt
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
lo,hi=[4*sum(atan(F(1,j),n) for j in (2,3)) for n in (12,13)]
scale=10**12
def roots(x):
    i=isqrt(int(x*scale**2))
    return F(i,scale),F(i+1,scale)
def phi(x):
    assert abs(x)<1
    def partial(n):
        return sum(x**(2*i+1)/(2**i*factorial(i)*(2*i+1))*(-1)**i for i in range(n))
    if x<0:
        l,h=phi(-x)
        return 1-h,1-l
    return F(1,2)+partial(12)/roots(2*hi)[1],F(1,2)+partial(13)/roots(2*lo)[0]
def quant(p):
    l,h=F(-9,10),F(9,10)
    for _ in range(24):
        m=(l+h)/2
        if phi(m)[0]>p:h=m
        else:
            assert phi(m)[1]<p
            l=m
    return l,h
q1=quant(F(3,8))
q2=quant(F(3,4))
def curve(D,i):
    e=energy(D)+(-1)**(1-i)*F(1,10**12)
    r=roots(e)[i]
    return (7*phi(q1[i]+r)[i]+11*phi(q2[i]+r)[i])/1000,(174+gap*(2*phi(r)[i]-1))/16000
assert gap==86 and max(sum(map(max,tab[i],tab[j])) for i in tab for j in tab)==260
g=F('.01161')
for idx,l,h in [(0,'2.67','2.68'),(1,'4.51','4.52')]:
    u=curve(F(l),1)[idx]
    v=curve(F(h),0)[idx]
    assert u<g<v
    print(idx,l,1+int(u*10**9),h,int(v*10**9))
i=(1,1,1,-1,1,1,-1,1)
j=(-1,-1,1,-1,1,-1,1,1)
def row(l):
    return tuple(sum(z[2] for z in zip(tab[i],tab[j],tab[l])
                     if (z[0]>z[1])-(z[0]<z[1])==k) for k in [1,-1,0])
rows=set(row(l) for l in tab)
assert row(i)==(108,22,44) and row(j)==(22,108,44)
assert row((-1,1,-1,1,-1,1,1,-1))==(80,22,72) and row((1,-1,-1,1,-1,1,1,-1))==(22,80,72)
assert {(80,22,72),(22,80,72)}<=rows
assert all(x<=108 and y<=108 and z<=72 and max(x,y)+z<=152 for x,y,z in rows)
assert max(x+y for x,y,z in rows)==152 and {(108,44,22),(44,108,22)}<=rows
def tri(D,i):
    e=energy(D)+(-1)**(1-i)*F(1,10**12)
    r=roots(e)[i]
    return (174+58*(2*phi(r)[i]-1)+56*(2*phi(r/2)[i]-1))/16000
l,h=tri(F('4.505'),1),tri(F('4.506'),0)
assert l<F('.01161')<h
print('upper at 4.505 and lower at 4.506 in trillionths',1+int(l*10**12),int(h*10**12))
def signal(T,w,M,N):
    # squared norm of M times the clipped ramp plus N times the switching drive
    knots=[F(0),d,w,w+2*d,T]
    assert knots==sorted(knots)
    delta=[S*(M+N),-S*(M+N),-S*N,S*N]
    A=S*a*a/(a-b)
    B=-S*b*b/(a-b)
    total=0
    for j in range(4):
        ages=[knots[j]-t for t in knots[:j+1]]
        total+=integral(knots[j+1]-knots[j],
          sum(v*(t-a-b) for v,t in zip(delta,ages)),sum(delta[:j+1]),
          sum(v*A/S*expm(t/a) for v,t in zip(delta,ages)),
          sum(v*B/S*expm(t/b) for v,t in zip(delta,ages)))
    return total
groups=[[0,1,8,10],[2,3,5,7],[4,6],[9,11]]
allrows={tuple(sum(z[i] for i in group) for group in groups) for z in tab.values()}
for l in [(108,22,22,22),(108,44,22,0),(80,22,36,36)]:
    assert l in allrows and (l[1],l[0],l[3],l[2]) in allrows
T,w,eps=F(4),F('1.5'),F('.003')
err=F(1,10**11)
E=energy(T)
B=signal(T,w,0,1)
def cross(v):
    return (signal(T,v,1,1)-signal(T,v,1,-1))/4
a0=cross(w)
assert F('.159')**2<E-err<E+err<F('.16')**2
assert abs(a0)+err<F('.159')*F('.001')
assert B-err-F('.001')**2>F('.13')**2 and B+err<F('.132')**2
for j in [-1,1]:
    v=w+j*eps
    dx=j*(cross(v)-a0)
    assert dx-2*err>F('.099')*eps*F('.16')
    assert dx+2*err<F('.102')*eps*F('.159')
    db=abs(signal(T,v,0,1)-B)+2*err
    dy=(db+F('.17')**2*eps**2)/2+F('.001')*F('.102')*eps
    assert dy<F('.002')*eps*F('.13')
print('coordinates certified')
assert S*S*2*d<F('.17')**2
assert S*S*F(3,2)<F('.2')**2
assert (F('.16')**2+F('.132')**2)/F('.26')<F('.17')
assert F('.161')/F('.13')<F('1.25')
assert (1-F('.801')**2/2)*F('.398')>F('.26')
assert 2*hi*F('.398')**2<1<2*lo*F('.4')**2
t=F('.8')
grad=2*F('.26')*(F('.432')*t*t/2-F('.5')*t**3/3)-F('.001')
gain=22*(F('.099')*grad-F('.002')*F('.4'))*eps
cost=72*(F('.4')*F('.2')+F('.36')*F('.17')**2)*eps**2
assert (gain-cost)/16000>F(3,10**9)
print('gain lower trillionths',int((gain-cost)*10**12/16000))
hits=max(sum(x==18*e[-1] for x,e in zip(row,edges)) for row in tab.values())
print('maximum simultaneous individual hits',hits)
