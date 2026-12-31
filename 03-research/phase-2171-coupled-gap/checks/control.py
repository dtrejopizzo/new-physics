from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(498,1000)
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
    return 8*scale*100*((A+B)*L+A*A*B*B+C*B*B+D*A*A)>578*A*B*L

for slab in range(11):
    # T trace >= -1+i/20 and <= -1+(i+1)/20 except last slab
    floor=F(173,1000)
    if slab<10:
        r=1-F(slab+1,20)
        for k0 in range(1,151):
            x=F(k0,50)
            floor=max(floor,F(1,2)+x*r-root(1-4*x/3+4*x*x)/2)
    ds=[floor,max(floor,F(2,3)-floor)]
    for prefix in (F(5,3),F(8,3)):
        ds.append(max(ds[-1],prefix-sum(ds)))
    assert ds[1]==floor or sum(ds[:2])==F(2,3)
    assert sum(ds[:3])==F(5,3) and sum(ds)==F(8,3)
    Z=up(I*sum(j(v,F(1,3)) for v in ds)/4)
    stack=[([900]*4,[6000]*4)]
    tested=0
    while stack:
        low,high=stack.pop()
        tested+=1
        for i in range(2,-1,-1):high[i]=min(high[i],high[i+1])
        for i,s in enumerate((900,2600,5000,8000+200*slab)):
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
m=2200
lo,hi=F(65,100),F(68,100)
c=F(665,1000)*e
r0=lo*(1-u)/(1-e*u)/c
r1=hi*(1-l)/(1-e*l)/c
d=max(1-r0,r1-1)
disc=min(2*e*p*(1-e*p) for p in (l,u))
var=u**4*(1+hi)/(2*q*q*c*c*disc)
var*=1+3/(m*disc)
bias=F(1,5)*(2*u*root(1/(8*e*e))+u*u*d*root(m))
real=F(38,10000)
assert F(1,2)-u*u/50>=G-real and l*l+u*u<=G+real
# Event K=0 bounded by (1-disc)^m
sg2=var+bias**2+m*real**2+m*(1-disc)**50
S=F(1,2)+2*u*(1-e)/e+F(1,2)*F(6,100)**2
T=(1-lo)*S+F(4,3)*hi*(1-e)/(2*e)
A=(l*l+u*u)*(1-lo)*F(155,100)**2+(1+hi/3)*F(45**2,100**2)/2+(1+hi/3)*(1-e)*F(22,10)/2
assert F(55,100)*(1-2*e*l)**2<F(36,10000)
upper=F(N,N-2*m)*2*(A+2*T/G**2)/q**2+F(N,m)*R*R*sg2/G**2+N*R**2*F(18,10000)**2
print('upper ceiling millionths',int(upper*10**6)+1,'scaled gamma mse',int(sg2*10**6)+1)
assert upper<F(572,100)
print('reduction ppm floor',int((1-upper/F(578,100))*10**6))
