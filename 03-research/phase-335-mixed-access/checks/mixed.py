from fractions import Fraction as F
from math import factorial
n=50000
lo,hi=F(70710678,10**8),F(70710679,10**8)
assert 2*lo**2<1<2*hi**2
for r in (lo,hi):
 beta=(1+r)/2
 gamma=(1+beta)/2
 for b in (gamma,beta):
  k=0
  while F(99,100)*b**k>F(1,10**9):k+=1
  print("first admissible",k)
p=F(325,10000)+F(17,9000)
bad=2*(1+p*F(3,10))**n/F(13,10)**2250
for q,x,cap,z,delta in [(F(63,1000),F(61,10000),3550,F(113,100),F(1,10000)),(F(21,100),F(1,100),11500,F(11,10),F(1,100))]:
 a=1+x
 b=1-3*x
 c=a-8*x/q
 assert 0<c<b<1<a and (1-q/2)*a+q*c/2==b
 r=F(1,100)
 both=(1-q)/a+q/c
 single=(1-q/2)/a+q/2/c
 assert both>single>1/b
 w=(1-r)/a+(r-delta)/b+delta*both
 l=(1-r)/b+r*single
 assert l>w
 M=(805*w+195*l)/1000
 y=n*(1-M)
 assert y>0
 miss=10**9/sum(y**i/factorial(i) for i in range(110))
 excess=(1+q*(z-1))**n/z**cap
 total=F(101,100)*miss+101*bad+excess
 print(q,cap,c,"per trillion",*[1+int(v*10**12) for v in (miss,excess,total)])
