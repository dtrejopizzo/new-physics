from math import factorial as fac,lcm,comb
from fractions import Fraction as F
def at(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n+1))
pi=F(3141592653589,10**12)
assert pi<16*at(F(1,5),15)-4*at(F(1,239),6)
assert pi+F(1,10**12)>16*at(F(1,5),14)-4*at(F(1,239),7)
N=34
err=F(1,10**8)
def mul(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(r,c)) for c in cols] for r in a]
def tr(b,o):
    ids=list(range(o,N+1,2))
    u,v=b.numerator,2*b.denominator
    D=fac(N)*v**N
    L=lcm(*range(1,2*N+2))**2
    d=[(-1)**(i//2)*u**i*(D//(v**i*fac(i))) for i in ids]
    A=[[c*(L//(i+j+1)) for j in ids] for i,c in zip(ids,d)]
    B=[[c*(L//(i+j+1)-(1-o)*(L//((i+1)*(j+1)))) for j in ids] for i,c in zip(ids,d)]
    H=mul(A,B)
    for _ in range(4):
        H=mul(H,H)
    return F(sum(H[i][j]*H[j][i] for i in range(len(ids)) for j in range(len(ids))),(D*L)**64)*(b/pi)**32
def moment(i):
    return F(1,i+1) if i%2==0 else 0
def price(b,k,h):
    m=[sum(comb(k,j)*h**j*sum((-1)**r*comb(j+1,r)*moment(i+2*r) for r in range(j+2)) for j in range(k+1)) for i in range(N+1)]
    peak=(1+h)**k/m[0]
    if 2*F(912,1000)*peak>5 or 8*F(912,1000)*peak*(k+1)>100:return F(1)
    norm=sum(comb(2*k,j)*h**j*sum((-1)**r*comb(j+2,r)*moment(2*r) for r in range(j+3)) for j in range(2*k+1))/m[0]**2
    c=[(-1)**(i//2)*(b/2)**i*m[i]/(fac(i)*m[0]) for i in range(0,N+1,2)]
    return norm*(1+err)-b/(pi+F(1,10**12))*sum(x*y/(2*i+2*j+1) for i,x in enumerate(c) for j,y in enumerate(c))
assert F(14,1)/pi*(2+F(7)**35/fac(35))*F(7)**35/fac(35)<err
for j in range(12,28):
    a,b=F(j,2),F(j+1,2)
    q,k,h=min((price(a,k,h),k,h) for k,h in [(0,F(0)),(4,F(1,10)),(5,F(3,10)),(5,F(1,2)),(4,F(1)),(5,F(1))])
    t=max(tr(b,o) for o in range(2))
    if j<27: assert 0<q and 0<1-err-5*q and t<(1-err-5*q)**32
    print(a,k,h,-((-q*10**7)//1),int((1-t)*10**7),0<1-err-5*q and t<(1-err-5*q)**32)
