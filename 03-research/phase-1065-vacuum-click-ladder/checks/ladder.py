from fractions import Fraction as F
N=2
K=2*N
M=3*N
W=sum(M**j for j in range(K+1))
d=F(4,5)
s=F(9,50)
tau=F(1,150)
assert W*tau**2<s/2
mu=min(d,1-d)**K
b=F(1,4)
assert (6-3)**2>8
B=1+2*(1+2*K/tau)
C=(96*K*B**(2*K)*W+7/b)/mu
floor=(s-W*tau**2)/C
print('W mu B',W,mu,B)
print('deficit floor',floor)
assert floor>F(1,10**37)
