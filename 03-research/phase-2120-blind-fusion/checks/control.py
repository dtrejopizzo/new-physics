from fractions import Fraction as F
from itertools import product
from math import prod,isqrt
def experiment(e,alt,d):
    tab={}
    for j in (1,2):
        for s,L in ((0,F(1,100)),(j,F(99,100))):
            for a,b in product(range(2),repeat=2):
                W=L*F(1 if a==b else 19,40)
                p=[e*(s==1)/2,e*(a+(s==2 and alt==b))/2,e*b/2]
                for bits in product(range(2),repeat=3):
                    row=tab.setdefault(bits[:d],[0,0])
                    row[j-1]+=W*prod(t if bit else 1-t for t,bit in zip(p,bits))
    assert all(sum(v[i] for v in tab.values())==1 for i in (0,1))
    return {k:((a+b)/2,(a-b)/2) for k,(a,b) in tab.items()}
L=F(99,100);g=F(1,2);b=F(9,80);v=g*b
def psd(x,y,z):
    return x>=0 and z>=0 and x*z>=y*y
def solve(e,alt):
    t=experiment(e,alt,3)
    if alt==2: alt=0
    a,u=t[0,1,0];c,w=t[0,0,1]
    f=e*v*(1-L/2-e*L/4);h=e*v*(L/2-e*L/4)
    assert a*c>f*f
    off=(2*h-f*(u/a+w/c))/(a+c-f*f*(1/a+1/c))
    i=(u-f*off)/a;j=(w-f*off)/c
    direct=sum(y*y/x for x,y in t.values())
    J=direct+u*i+2*h*off+w*j-u*u/a-w*w/c
    slope=2*h*off
    return J,direct,slope
for e in [F(2,5),F(9,10),F(1)]:
    J,_,slope=solve(e,1)
    assert J==max(solve(e,z)[0] for z in range(3)) and slope>0
    tab=experiment(e,1,3)
    def var(i,j):
        return sum(tab[tuple(map(int,x))][0] for x in (i,j))
    def info(pairs):
        return sum(amp**2/var(i,j) for i,j,amp in pairs)
    I=info([('100','010',2*e*g*L*(1-e/2)/8),('101','011',2*e*e*L*g/16)])
    K=info([('100','001',2*e*e*L*b/4),('110','011',2*e*e*L*b/4)])
    A=9/J
    C=F(5,8)*9*(1/I+1/K)
    weight=A/(A+C)
    ceiling=(1-weight)**2*A+weight**2*C
    assert 0<ceiling<A and ceiling==A*C/(A+C)
    print(e,'I K',int(I*10**6),int(K*10**6),'single lower',int(A*10**6),
          'collective upper',int(ceiling*10**6)+1,'relative decrease ppm',int(weight*10**6))
