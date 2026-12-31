from fractions import Fraction as F
from math import comb
M=100000
N=M//2
c=F('.1075')
def P(q):
    x=q-c
    return x**3-19*F('.0025')**2*x
for parity in [0,1]:
    Q=[(F(90+5*j,1000),F(comb(7,j),64)) for j in range(parity,8,2)]
    u=sum(w*P(q)**2 for q,w in Q)
    L=sum(w*(1-(1-q)**6) for q,w in Q)
    print(u,L)
for k in range(1100,3000):
    t=F(k,10000)
    if P(t)>0 and t>F('.12') and P(t)**2>M*u:break
print('cap',t)
a=F('.2')
floor=4/(M*(t+F('.02'))*(1+1/(1-2*a*a))+2*F(22,7)**2/a**2)
risk=2*(1/(N*L)+3/(N*L)**2+F(1,10**10)+F('.004053')**2)
print('floor, risk',floor*10**9//1,risk*10**9//1)
from math import isqrt
scale=10**12
pi=F(22,7)
b=F('.0005')+pi/2*F('.00031')+F('.00025')
for j in range(1,6):
    delta=2*sum(F(1,r)-F(isqrt(scale**2//(1+r*r))+1,scale) for r in range(1,j+1))
    slot=pi*F('1.733')/delta
    b+=F(6-j,6)*(slot*F('.00131')+F('.00025'))**2
risk=2*(1/(N*L)+3/(N*L)**2+F(1,10**10)+(2*b)**2)
print('bias and risk upper billionths',2*b*10**9//1+1,risk*10**9//1+1)
t=F('.165')
limit=F('3.1e-13')
Lmin=F('.493')
assert P(t)**2>M*limit and t>c+5*F('.0025')
assert u<limit and L>Lmin
floor=4/(M*(t+F('.02'))*(1+1/(1-2*a*a))+2*pi*pi/a**2)
risk=2*(1/(N*Lmin)+3/(N*Lmin)**2+F(1,10**10)+(2*b)**2)
assert floor>F('.000102') and risk<F('.000101') and (1-Lmin)**40<F(1,10**10)
assert F('1e-7')*P(1)**2>limit
print('class lower and upper billionths',floor*10**9//1,risk*10**9//1+1)
