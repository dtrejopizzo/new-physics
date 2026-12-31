from fractions import Fraction as F
from math import factorial
n=50000
r=F(1,100)
delta=F(1,10000)
p=F(325,10000)+F(17,9000)
pos=F(99,100)**2*F(7071,10000)*(1-F(1,100)-F(1,80))
neg=F(99,100)**2*F(7072,10000)/5
q=F(14,100)
def base(rho,x):
 a=1+x/rho
 b=1-F(3,5)*x/rho
 span=F(16,5)*x/q
 assert span<1 and q<=rho and b>0
 A=1-x/a
 B=1+F(3,5)*x/b
 C=A+q*span/(1-span)
 L=A+q*span/(2*(1-span))
 assert A<B<L<C
 w=((1-r)*A+r*B+(1-delta)*B+delta*C)/2
 l=(1-r)*B+r*L
 assert w<l
 def m(y):return (w+l+(w-l)*y)/2
 m0,m1,m2=m(pos),m(0),m(-neg)
 assert 0<m0<m1<m2 and m2*m0<=m1*m1
 return m0*(1+p*((m1/m0)**2-1))
from math import factorial
def upper(x):
 assert x>0
 return 1/sum(x**i/factorial(i) for i in range(120))
demand=q*(F(854,1000)+F(292,1000)*r)/2
excess=upper(3350*(F(12,100)-F(12,100)**2/2)-n*demand*F(12,100))
for rho in [F(i,10) for i in range(6,10)]:
 v,x=min((base(rho,F(j,10000)),F(j,10000)) for j in range(100,301))
 print(rho,x,1+int(10**9*(10**9*upper(n*(1-v))+excess)))
