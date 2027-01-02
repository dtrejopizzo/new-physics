from fractions import Fraction as F
from math import factorial
N=100000
# attempts, surviving events by coordinate, signed differences
rows=[(40000,16000,16000,1600,2400),(20000,8000,8000,4000,0),
 (20000,8000,8000,-2000,3464),(20000,8000,8000,-2000,-3464)]
for n,a,b,c,d in rows:
 assert n>=a+b and a>=abs(c) and b>=abs(d) and (a-c)%2==(b-d)%2==0
assert sum(t[0] for t in rows)==N
print('attempts',N,'zero events',N-sum(t[1]+t[2] for t in rows))
for j in (1,2):
 v=16*F(rows[0][j],N)/F(2,5)**2+16*F(max(t[j] for t in rows[1:]),N)/F(1,5)**2
 assert v==48
r=F(44,10)
assert sum(r**j/factorial(j) for j in range(24))>80
lam=F(1,1000)
assert lam*20<=F(1,2)
b=lam*v+r/(lam*N)
s=F(799,1000)
assert 4*F(3464,5000)**2>3*s*s and F(4,5)>s
assert 2*b*b<F('.163')**2*s*s
print('coordinate residual',b,'radius below .163 at coverage at least .95')
assert F(1,1)/F(2,5)+3/F(3,5)==F(15,2)
assert F(15,2)**2< F(101,100)**2*(4+2*F(1732,1000))**2 and 1732**2<3000000
print('proxy within one percent of optimum')
