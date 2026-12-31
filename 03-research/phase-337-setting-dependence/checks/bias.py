from fractions import Fraction as F
from math import factorial
n=50000
r=F(1,100)
delta=F(1,10000)
p=F(325,10000)+F(17,9000)
pos=F(99,100)**2*F(7071,10000)*(1-F(1,100)-F(1,80))
neg=F(99,100)**2*F(7072,10000)/5
from itertools import product
signs=(-1,1)
tables=list(product(signs,repeat=4))
hits=[]
settings=list(product((0,1),repeat=4))
for a,b in product(tables,repeat=2):
 row=[int(a[2*x+i]==signs[j] and b[2*y+j]==(-1)**(x*y)*signs[i]) for x,y,i,j in settings]
 assert sum(row)<=6
 if sum(row)==6:hits.append(row)
print(len(hits),list(map(sum,zip(*hits))))
assert set(map(sum,zip(*hits)))=={len(hits)*3//8}
q,x,cap,z=F(14,100),F(26,1000),3350,F(112,100)
a=1+x
b=1-F(3,5)*x
c=a-F(16,5)*x/q
def f(v):return (1-v)/a+v/c
hit=(1-r)/a+r/b
opposite=(1-delta)/b+delta*f(q)
w=(hit+opposite)/2
l=(1-r)/b+r*f(q/2)
assert hit<opposite<l
for eps in (F(1,1000),F(2,1000),F(3,1000)):
 scale=1+(a-b)*eps
 def m(y):return scale*((w+l+(w-l)*y)/2+eps*(l-hit))
 m0,m1,m2=m(pos),m(0),m(-neg)
 assert 0<m0<m1<m2 and m2*m0<=m1*m1
 base=m0*(1+p*((m1/m0)**2-1))
 y=n*(1-base)
 assert y>0
 miss=10**9/sum(y**i/factorial(i) for i in range(120))
 u=F(854,1000)
 demand=q*(u/2+(1-u)*r+eps)
 exponent=cap*(z-1-(z-1)**2/2)-n*demand*(z-1)
 assert exponent>0
 excess=1/sum(exponent**i/factorial(i) for i in range(100))
 print(eps,scale,1+int(n*demand),1+int((miss+excess)*10**9))
# CHSH-optimal eight local tables, signs stripped
T=list(product(signs,repeat=2))
best=[(a,b) for a,b in product(T,repeat=2) if sum((-1)**(i*j)*a[i]*b[j] for i,j in product(range(2),repeat=2))==2]
assert len(best)==8
for i,j in product(range(2),repeat=2):
 for u,v in product(signs,repeat=2):
  assert sum(a[i]==u and b[j]==v for a,b in best)==(3 if u*v==(-1)**(i*j) else 1)
print("isotropic tables",len(best))
# binary divergences in nats via log series
def log_bounds(x):
 t=(x-1)/(x+1)
 s=2*sum(t**(2*i+1)/(2*i+1) for i in range(30))
 e=2*abs(t)**61/(61*(1-t*t))
 return s-e,s+e
for k in (1,2):
 v=F(3,4*k)
 def rel(u,j):
  return u*log_bounds(u/v)[j]+(1-u)*log_bounds((1-u)/(1-v))[j]
 low=rel((1+F(70710678,10**8))/(2*k),0)
 high=rel((1+F(70710679,10**8))/(2*k),1)
 print("divergence nanonats",k,int(low*10**9),1+int(high*10**9))
