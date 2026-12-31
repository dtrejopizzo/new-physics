from fractions import Fraction as F
from math import factorial
def atan(n):
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(24))
p=16*atan(5)-4*atan(239)
eps=F(20,5**49)
def series(x,odd):
    return sum((-1)**j*x**(2*j)/factorial(2*j+odd) for j in range(5))
def bracket(n,odd):
    y=(p+eps)/n
    return series(y,odd)-y**10/factorial(10+odd),series((p-eps)/n,odd)
D,M,N=6144,502,100000
for L,W,B in [(256,200000,600000),(64,400000,300000),(128,270000,420000),(64,350000,198000)]:
    J=(N-1)//L
    assert W>=M and L%2==0
    assert F(2*B*B,L*(D-1)**2)>32
    failure=2*(J+1)*F(10,27)**32
    c,_=bracket(D+1,0)
    v,_=bracket(M+1,0)
    z,_=bracket(W+1,0)
    loss=N*(1-(c*v)**2+2*(J*(1-z)+failure))
    print('block',L,'levels',W+2*B+2,'resets',J,'scaled upper millionths',(loss*10**6).__ceil__())
    assert loss<F('3.94')
print('exact last cut',M+(N-1)*(D-1))
