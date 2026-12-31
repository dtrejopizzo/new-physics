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
assert -q1[1]>F('.318') and -q1[0]<F('.319') and -q2[1]>F('-.675') and -q2[0]<F('-.674')
# Same first setting, opposite first target, equal mass.
for i in range(4):
    groups=[[w for I,j,H,d,w in edges if I==i and d==s] for s in signs]
    assert sorted(groups[0])==sorted(groups[1])
# Coordinates in units 1/100. Gaussian bin masses rounded down to 1e-9.
M=10**9
def e_lower(x):
    return sum((-x)**j/factorial(j) for j in range(36))
mass=[int(2*M*e_lower(F(j*j,20000))/roots(2*hi)[1]/100) for j in range(2,251,2)]
assert min(mass)>0
# bin width .02; right endpoints should be 2,4,...,250
def lower(i):
    # c in [i,i+1]/100, s <= v/100
    v=isqrt(10000-i*i)+1
    total=0
    for j in range(-125,125):
        left=2*j*(i if j>=0 else i+1)
        right=2*(j+1)*(i+1 if j>=0 else i)
        for m,mass_d in enumerate(mass):
            low=left-2*(m+1)*v
            high=right+2*(m+1)*v
            hh=700*(low-4100)
            oo=89*min(11*(low+7100),7*(4100-high))
            total+=2*mass_d*mass[j if j>=0 else -1-j]*max(0,hh,oo,min(10000000,660*(-7100-high)))
    return F(total,M*M*10**9)
assert all(2*sum(x==18*w for x,(*_,w) in zip(values,edges) for _ in range(w))==
           sum(w for x,(*_,w) in zip(values,edges) if x) for values in tab.values())
assert max(sum(values) for values in tab.values() if sum(values)<174)==145
assert all(e[-1]==2 for e in edges[:4]) and all(e[-1]==1 for e in edges[4:])
assert all(sum(f[1]==e[1] for f in edges[4:])==2 for e in edges[:4])
assert len(set(e[1] for e in edges[:4]))==4
for j,e in enumerate(edges[:4]):
    i,c,H,target,w=e
    for l,f in enumerate(edges[4:],4):
        if f[1]!=c:continue
        assert H*target==-f[2]*f[3]
        assert all(tab[t][j]+tab[t][l]>0 for t in sat)
def charge(D,x,y):
    r=roots(energy(D)+F(1,10**12))[1]
    def term(t,p):
        delta=p-phi(-t)[0]
        assert 0<=delta if t>0 else delta<=0
        value=phi(r-t)[1]
        u=t*r-r*r/2
        return value+delta*(1+u+(u*u if u>0 else 0))
    return (7*term(x,F(3,8))+11*term(y,F(3,4)))/1000
loss=min(lower(i) for i in range(100))
print(int(loss*10**9))
D=F('2.76')
r=roots(energy(D)-F(1,10**12))[0]
assert roots(energy(D)+F(1,10**12))[1]<F('.13')
assert F('.71')*F('.13')+F('.13')**2/2<F('.11')
assert 3*F('.13')+F('.13')**2/2<F('.4')
assert F('.011')*F('.89')/8>F('.01')*F('.13')/2
value=charge(D,F('.41'),F('-.71'))-loss*r/2
print('upper billionths',1+int(value*10**9))
assert value<F('.01161')
