from fractions import Fraction as F
from math import isqrt
N=50000
H=F(3,5)
def up(x):return F(isqrt(int(x*10**30))+1,10**15)
for R,j in [(F(1,20000),828569),(F(1,50000),831977)]:
 t=N*R*R
 assert 8/(6*(1-2*t))<F(6,5)**2 and 2/(1-2*t)<F(3,2)**2
 J=(up(F(j,10**6))+F(6,5)*t)**2/(1-t)
 K=F(832576,10**6)-11*t
 assert J<K
 print('small',R,-(-J*10**9//1),int(K*10**9),int(t*(K-J)*10**12/2))
L=N//2
R=F(9,100)
z2=F(86,100)/H/L
z=up(z2)
p=3*F(22,7)/L
low=(1-H*z2/2)*3*F(314,100)/L/(H*z)
high=p/(1-p*p/2)/((z-F(1,10**15))*(H-z2/6))
assert F(82,1000)<low<high<R
assert 1-F(106,25)*z2/4>0
tv=2*up(L*((F(106,25)*z2/4)**2+2*z2/4*R**2))
lower=low**2*(1-tv)
z=F(7,5)/(H*N*R)
c=1-H*z*z/2
lo=N*R*(H*z-z**3/6)*(1-(H*z*R/c)**2/3)
hi=N*R*H*z/c
assert lo>F(139,100) and hi<F(141,100)
u=F(139,100)
assert (u-u**3/6)*(1-N*(1-c))>F(9,10)
upper=F(35,100)*R**2+1/(N*(H-z*z/2)**2)
assert upper<lower
print('wide',int(low*10**6),-(-high*10**6//1),-(-tv*10**6//1),int(lower*10**9),-(-upper*10**9//1))
