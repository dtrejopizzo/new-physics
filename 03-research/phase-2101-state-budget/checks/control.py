from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
g=F(1,2);b=F(9,80);L=F(99,100);eta=F(1,2);r=F(1,2)
m,n,v,p=11000,27500,15500,7500
assert 2*m+2*n+v+p==100000
assert 1-F(5,2*20**2)>L
for B in (b,2*b):
    assert F(19,40)>2*B
    assert F(1,40)-F(1,4)+(2*B)**2<0
assert (g*F(1,2),g*2*b)==(1*F(1,4),1*b)
for e in (F(2,5),F(3,5),F(4,5),F(9,10),F(19,20)):
    X=e/F(98,100)
    P=up(F(8,3)*X/(1-X))
    S=P*(F(22,7)+F(1,100))+P**3/2
    A=up(F(1,m)*e*F(3,4))/(2*e*eta*L*r)
    C=up(F(1,n)*e**2*F(13,100))/(2*e**2*eta*L)
    V=up(F(1,v)*e/2)/(2*e)
    D=up(F(1,p))/(2*e*eta*L)
    co=A/(2*g)+C/(2*b)+V/(4*g*b)
    risk=2*up(2*co**2+D**2)
    print(e,*[1+int(x*1000000) for x in (P,S,A,C,V,D,risk)])
# Independent six-mode CAR test. Imaginary hopping is tested by its
# real coefficient, equivalent by a phase rotation on source 1 (bath vacuum).
from itertools import product,combinations
def field(i,d,j):
    if ((j>>i)&1)==d:return 0,j
    return (-1)**bin(j%2**i).count("1"),j^(1<<i)
def record(c,B,g,alt):
    src={(0,0):1-L,(1,1):L/2,(2,2):L/2,(1,2):L*c,(2,1):L*c}
    bath={(0,0):F(1,40),(1,1):F(19,40),(2,2):F(19,40),
          (3,3):F(1,40),(1,2):2*B,(2,1):2*B}
    def route(i,a):
        lost=int(i==2 and bool(a&2)!=alt)
        return (i if not lost else 0)+16*a,lost
    pairs=[]
    for (i,j),x in src.items():
        for (a,d),y in bath.items():
            l,u=route(i,a);r,vv=route(j,d)
            if u==vv:pairs.append((l,r,x*y))
    def moment(I,J):
        z=0
        ops=[(i,1) for i in I]+[(i,0) for i in reversed(J)]
        for l,r,val in pairs:
            for rows in product((0,3),repeat=len(ops)):
                a=l;s=1
                for (i,d),shift in zip(reversed(ops),rows):
                    sign,a=field(i+shift,d,a)
                    s*=sign
                    if not s:break
                if s and a==r:z+=s*val
        return z*(g if (1 in I)!=(1 in J) else 1)/F(2**len(I))
    return {(I,J):moment(I,J) for size in range(1,4)
            for I in combinations(range(3),size) for J in combinations(range(3),size)}
assert record(F(1,2),2*b,g,False)==record(F(1,4),b,F(1),False)
for c,B,G in [(F(1,2),2*b,g),(F(1,4),b,F(1))]:
    R=record(c,B,G,True)
    assert R[(0,),(1,)]==G*eta*L*r*c
    assert R[(0,1),(1,2)]==eta*L*B*c
    assert R[(0,1),(0,1)]+R[(1,2),(1,2)]==F(13,100)
print("19 original moments equal; alternate signed moments and occupancy bound verified")
