from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**20//x.denominator)+1,10**10)
S=231
eps=24*(F(22,7)**2/32)**9+F(22,7)/9000
c=F(2,5)
a=F('.8')
N=100000
gain=(2*eps+up((c+2*eps)/N))/c/a
for r in range(1,8):
    def bound(m):
        b=N//m
        t=F(r,m-3*r)
        lam=(3+t+up((3+t)**2-8))/2
        scale=up(lam*m/(m-2*r))
        return (scale*up(S*(c+2*eps)/(a*b)+(2*eps*up(F(S))+up(F(2))*F(22,7*4096))**2)+gain+up(t*F(2,10**8))/a)**2
    loss,m=min((bound(m),m) for m in range(3*r+1,61))
    print('resets',r,'anchors',m,'length',N//m,'upper millionths',-(-loss*10**6//1))
    if r<=4: assert loss<F(1,8)

# Inputs: diagonal, then real/imaginary parts of entries 01,12,02.
Q=10**12
P=10**40
def roots():
    x=0
    for _ in range(10):
        x=isqrt(P*(P+x)//2)
    y=isqrt(P*P-x*x)
    u,v=P,0
    out=[]
    for j in range(4096):
        out.append((u*Q//P,v*Q//P))
        u,v=(u*x-v*y)//P,(u*y+v*x)//P
    return out
z=roots()
table=[(u,v,*z[2*j%4096]) for j,(u,v) in enumerate(z)]
def score(x,y):
    def coeff(i):
        a,b=x[i:i+2]
        c,d=y[i:i+2]
        return a*c+b*d,b*c-a*d
    a,b=coeff(3)
    c,d=coeff(5)
    e,f=coeff(7)
    a+=c
    b+=d
    cross=max(a*u+b*v+e*w+f*t for u,v,w,t in table)
    return Q*(sum((x[i]-y[i])**2 for i in range(3))+
              2*sum(x[i]**2+y[i]**2 for i in range(3,9)))-4*cross
def survivors(rows,r):
    assert len(rows)>3*r
    assert all(len(x)==9 and all(type(v)==int for v in x) for x in rows)
    pairs=sorted(((score(x,y),i,j) for i,x in enumerate(rows)
                  for j,y in enumerate(rows[:i])),reverse=True)
    live=set(range(len(rows)))
    for _,i,j in pairs:
        if not r: break
        if i in live and j in live:
            live.difference_update((i,j))
            r-=1
    return sorted(live)
x=(Q,0,0,Q,0,0,0,Q,0)
y=(Q,0,0,0,Q,0,0,-Q,0)
assert abs(score(x,y))<=16*Q**2
assert abs(score(x,x))<=16*Q**2
assert abs(score(x,tuple([0]*9))-5*Q**3)==0
rows=[x,y]*9+[x]+[(i*Q,)*3+(0,)*6 for i in range(2,6)]
kept=survivors(rows,4)
assert len(kept)==15 and max(kept)<19
print('synthetic surviving indices',kept)
