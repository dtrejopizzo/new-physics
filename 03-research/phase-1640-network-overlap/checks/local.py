from fractions import Fraction as F
from itertools import product
def weight(y):
    i,j,k,l=y
    p,q=i+l,j+k
    m=(1,2,1)
    return F(1 if p==q else 2,m[p]*m[q])
edges=[(weight((0,)+y),weight((1,)+y)) for y in product(range(2),repeat=3)]
H=sum(a*b/(a+b) for a,b in edges)
assert sum(a+b for a,b in edges)==15
print("harmonic sum",H)
for K in (8,108,10008):
    A=4*H/(K+4)
    B=F(15,2*K+2)
    g,j=max((min(A*(1-F(i,1000))**2,B*F(i,1000)**2),i) for i in range(1001))
    print(K,j,g,g*1000000//1,g*(5*K+4))
    if K==8: gap=g
t=F(19,20)
r=(F(1,9*134**9)+F(1,2**80))*19/1249
for n in (25000,10**11,10**12,5*10**12,10**13,10**14):
    c=F(9,1000)
    a=c/30
    U=1920/t**8+16*r*(182/t**8)**2+n*2*32**2*(182/t**8)**2*16**16*r**16
    L=(1-16*n*r)*225/((15-gap)*t**8/(128*(1-11*c/10))+270/(n*a*a))
    print(n,-(-U*1000//1),L*1000//1)
