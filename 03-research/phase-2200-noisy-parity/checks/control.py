from fractions import Fraction as F
from math import comb
a=F(1,20)
R=1-a
N=100000
C=5
b=F(1,100)
def exp_bounds(x):
    assert 0<=x<1
    total=term=F(1)
    for j in range(1,7):
        term*=-x/j
        total+=term
    return total-term,total
Q=10**22
def power_bound(x,n,up):
    v=(x.numerator*Q+(x.denominator-1 if up else 0))//x.denominator
    y=Q
    while n:
        if n%2:y=(y*v+(Q-1 if up else 0))//Q
        n//=2
        v=(v*v+(Q-1 if up else 0))//Q
    return F(y,Q)
from math import isqrt
c=F(C,N)
f=1-R
g=1-2*b
k=31
p=F(99,100)**2*F(95,100)
delta=6*N*sum(comb(k,j)*p**j*(1-p)**(k-j) for j in range(k//2+1))
tv=F(11,5000000000)
scale=a/(a+delta+tv)
assert scale*(a+delta+tv)==a
single=R*g*c*exp_bounds(c)[0]
edge=2*C*b*power_bound(1-single,N-1,True)
multi=N*c*c/2
tail=C*C/F(2*comb(N//2,2))
base=(1-a)*exp_bounds(F(5,8))[1]**8
power=scale*(1-base-edge-multi-tail-delta-tv)
def moment(j,up):
    w=R*exp_bounds(j*c)[int(up)]+f*exp_bounds(j*b*c)[int(up)]
    return power_bound(w,N,up)
mu=moment(1,False)
variance=moment(2,True)-mu**2
cov=F(isqrt(int(variance*a*(1-a)*Q**2))+1,Q)
ceiling=1-(1-a)*mu+cov
print('physical opportunities and pointers',18*N*k,6*N*k)
print('decoder union error upper billionths',int(delta*10**9)+1)
print('edge, multiple upper millionths',int(edge*10**6)+1,int(multi*10**6)+1)
print('parity floor, visible upper millionths',int(power*10**6),int(ceiling*10**6)+1)
assert power>ceiling and power>F(99,100)
