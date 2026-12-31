from fractions import Fraction as F
from math import isqrt, factorial
from itertools import permutations,product
rows=[]
for p in permutations(range(3)):
    parity=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for s in product((-1,1),repeat=3):
        if s[0]*s[1]*s[2]!=parity: continue
        for x,y in product(range(2),repeat=2):
            i,j=p[x],p[1-x]
            e=s[0]*s[1]*(-1)**y
            rows.append((i,j,e))
assert len(rows)==96
for i,j,e in product(range(3),range(3),(-1,1)):
    assert rows.count((i,j,e))==(8 if i!=j else 0)
N=80000
g=F('.099')
# Bernstein inversion via direct exponent
assert sum(F(9,2)**k/factorial(k) for k in range(15))>88
dx,dy=F('.0024'),F('.0047')
for t,v,B in [(dx,F('.03'),F('2.14')),(dy,F('.06'),F('4.26'))]:
    assert N*t*t>=9*(v+B*t/3)
assert dx*dx+dy*dy < (F('.54')*g*g)**2
assert F('.58')-F('.58')**3/6>F('.54')
risk=F(4,88)+2*F('.1')/(20000*g*g)
assert risk<F('.048')
print('96 labels, 12 balanced rows, phase miss below .048 at .58 rad')
def up(x):
    n = 10**14
    return F(isqrt(int(x*n*n))+1,n)

def tail(p):
    q=F(105,1000)
    r=q*(1-p)/(p*(1-q))
    return ((1-p+p*r)**200/r**21)**200

def ppm(x):
    return int(10**6*x)+1

Q=F('.11')
H=F('.10')
z=F('.0005')
m=g*g*(1+2*F('.98'))/(3*up(F(2)))
b=Q*Q*(up(F(1,8))+4*z)
total=ppm(tail(H))
for name,k,c,B in [('G',F('.135'),0,b),('L',F('.20'),F(1,2),0)]:
    u,v=up(1/(1+k*(1-c))),up(1/(1-k*(1+c)))
    assert u<v and u+v>2
    w=up(1+k*B)*(1+H*H*((u+v)/2-1)+m*(u-v)/2)
    assert 0<w<1
    miss=ppm(up(F(20))/(1+80*(1-w))**1000)
    print(name,'miss upper ppm',miss)
    total+=miss
print('joint power lower ppm',10**6-total)
print('combined lower ppm',10**6-total-48000)
