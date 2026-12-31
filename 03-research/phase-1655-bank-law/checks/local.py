from fractions import Fraction as F
N=50000
s=500
v=F(1,4*s)
eps=F(101,10**9)
for i in range(1,10):
    t=F(i,10)
    u=1-t
    H=1-u*u/(u+t*t/2)
    b=t*t/4
    a=u+b
    assert H==1-(u+t*t)+4*a*b/(a+b)+2*b
    G=2-8*u*u/(4*u+F(3,2)*t*t)
    def meter(x):
        return (x-225*eps)**2/(x+F(s,N)+eps*N)+(x-2*v-225*eps)**2/(x+2*v+eps*N)
    J=meter(H)
    print(i,-(-G*10**6//1),J*10**6//1,2*H*10**6//1,(J/G-1)*10**6//1)
from math import comb,factorial
eps=4*N*(F(factorial(16)**2,9*comb(32,16)*33*16**33)+F(1,2**90))
assert eps<F(1,10**18)
for i in (4,5,6):
    t=F(i,10)
    u=1-t
    H=1-u*u/(u+t*t/2)
    G=2-8*u*u/(4*u+F(3,2)*t*t)
    for j in (90,95,99):
        f=F(j,100)**2
        J=meter(f*H)
        print("flag",i,j,J*10**6//1,(J/G-1)*10**6//1)
for j in (80,90,95,99):
    t=F(1,2)
    G=F(22,19)
    f=F(j,100)**2
    J=meter(t+f/10)
    print("fallback",j,J*10**6//1,(J/G-1)*10**6//1)
# Explicit central purification at t=1/2. iA = (iY)^T Z - Z (iY).
from itertools import product,combinations
def state(b):
    out={}
    for r in (0,1):
        for bits in product((0,1),repeat=1+len(b)):
            w=[i+2*j for i,j in zip((r,)+b,bits)]
            if len(set(w))<len(w):continue
            k=(r,sum(1<<i for i in w))
            out[k]=out.get(k,0)+(-1)**(sum(bits[1:])+sum(i>j for i,j in combinations(w,2)))
    return out
def image(vec,op):
    out={}
    for (r,k),a in vec.items():
        if op=="X": out[1-r,k]=a
        elif k//4 in (1,2):
            z=(1-2*r)*(3-2*(k//4))
            for label in [(1-r,k),(r,k^12)]:
                out[label]=out.get(label,0)+a*z
    return out
def dot(x,y):return sum(a*y.get(k,0) for k,a in x.items())
bank=[(),(0,),(1,),(0,1)]
for b,c in product(bank,repeat=2):
    x,y=state(b),state(c)
    h=image(y,"A")
    assert dot(x,h)==dot(x,image(y,"X"))==0
    assert dot(image(x,"X"),h)==dot(x,y)
    assert dot(image(x,"A"),h)==dot(x,y)*(2+F(len(b)==1,2))
print("gauge matrices OK")
