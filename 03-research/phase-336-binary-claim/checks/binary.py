from fractions import Fraction as F
from math import factorial
n=50000
r=F(1,100)
delta=F(1,10000)
p=F(325,10000)+F(17,9000)
pos=F(99,100)**2*F(7071,10000)*(1-F(1,100)-F(1,80))
neg=F(99,100)**2*F(7072,10000)/5
assert 2*7071**2<10000**2<2*7072**2
for q,x,cap,z in [(F(14,100),F(295,10000),3350,F(112,100)),(F(10,100),F(23,1000),2400,F(112,100)),(F(8,100),F(19,1000),1950,F(114,100))]:
 a=1+x
 b=1-F(3,5)*x
 c=a-F(16,5)*x/q
 assert 0<c<b<1<a and (1-q/2)*a+q*c/2==b
 assert 3*a+5*b==8
 def f(v):return (1-v)/a+v/c
 assert f(q)>f(q/2)>1/b
 w=((1-r)/a+r/b+(1-delta)/b+delta*f(q))/2
 l=(1-r/2)/b+r/2*f(q/2)
 assert w<l
 def m(y):return (w+l+(w-l)*y)/2
 m0,m1,m2=m(pos),m(0),m(-neg)
 assert 0<m0<m1<m2 and m2*m0<=m1*m1
 base=m0*(1+p*((m1/m0)**2-1))
 y=n*(1-base)
 assert y>0
 miss=10**9/sum(y**i/factorial(i) for i in range(120))
 u=F(854,1000)
 demand=q*(u+(1-u)*r)/2
 excess=(1+demand*(z-1))**n/z**cap
 print(q,x,cap,'expected below',1+int(n*demand),'miss overflow total per billion',*[1+int(t*10**9) for t in (miss,excess,miss+excess)])
