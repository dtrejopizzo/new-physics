from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(494,1000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
rad=F(12,100)
def j(v,f):
    x=4*rad**2*f/v**2
    return (1+x/9+x*x/18)/v
a=sum(j(v,1) for v in (F(3,10),F(17,30),F(4,5),F(1)))/4
b=sum(j(v,F(1,3)) for v in (F(173,1000),F(2,3)-F(173,1000),F(1),F(1)))/4
assert F(173,1000)**2<4*R**2/3
from functools import lru_cache
scale=10**8
I=q*q/2
P=14/(rad*rad*n)
def up(x):return int(x*scale)+1
Z=up(I*b)
@lru_cache(None)
def val(d):return up(P+I*j(F(d,3000),1))
def passes(x,y,z,w):
    # eigenbasis of transverse block, four times scale
    A=2*(x+y)
    B=2*(z+w)
    C=2*(x-y)**2
    D=2*(z-w)**2
    E=x+y+z+w+4*Z
    L=E*A*B-C*B-D*A
    assert L>0
    return 8*scale*100*((A+B)*L+A*A*B*B+C*B*B+D*A*A)>547*A*B*L
stack=[([900]*4,[6000]*4)]
tested=0
while stack:
    low,high=stack.pop()
    tested+=1
    for i in range(2,-1,-1):high[i]=min(high[i],high[i+1])
    for i,s in enumerate((900,2600,5000,8000)):
        low[i]=max(low[i],s-sum(high[:i]),low[i-1] if i else 0)
    if any(x>y for x,y in zip(low,high)):continue
    x,y,z,w=map(val,low)
    if passes(x,y,z,w) and passes(x,z,y,w) and passes(x,w,y,z):continue
    i=max(range(4),key=lambda k:val(low[k])-val(high[k]))
    assert high[i]-low[i]>1,(low,high)
    mid=(low[i]+high[i])//2
    a1,b1=low.copy(),high.copy()
    a1[i]=b1[i]=mid
    stack.extend(((low,b1),(a1,high)))
print('matrix boxes',tested)
m=2500
lo,hi=F(695,1000),F(699,1000)
assert 2*R<1-hi and m*(hi-lo)**2<=F(1,25)
assert F(55,100)*(1-2*e*l)**2<F(36,10000)
S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
T=(1-lo)*S+F(4,3)*hi*(1-e)/(2*e)
A=(l*l+u*u)*(1-lo)*F(155,100)**2+(1+hi/3)*(F(45,100)**2+(1-e)*F(22,10))/2
den=2*q*q*e*l*u*lo
sp=root(1/(8*e*e))
sk=F(1,5)
sz=root(q*q*(1+hi)/4)
ss=(sz+F(1,5)*q*q*e*(sk/2+F(12,100)*hi*sp))/den
sg=F(34,100)*sp+u*u*F(50,49)*ss
upper=F(N,N-2*m)*2*(A+2*T/G**2)/q**2+F(N,m)*R*R*sg**2/G**2+N*R**2*F(18,10000)**2
print('lower strict 5.47, upper ceiling millionths',int(upper*10**6)+1,
      'guaranteed reduction ppm floor',int((1-upper/F(547,100))*10**6))
assert upper<F(538,100)
