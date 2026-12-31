from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**i/factorial(i) for i in range(51))
def cosine(x,n):
    return sum((-x*x)**i/factorial(2*i) for i in range(n+1))
# cos(action/2) = 7/13
lo,hi=F('2.004'),F('2.005')
assert cosine(lo/2,7)>F(7,13)>cosine(hi/2,8)
eps=F('.0003')
assert F('.0012')/4==eps
assert F('.069')**2/16<eps
tau=F('.00033')+F('.56')*eps
v=F('.0003')
bias=(F('.005795')+F('1.6')*F('.000015')+F('3.2')*tau*F('.049'))**2
risk=(bias+4*(F('2.055')+F('5.2')*tau)*F(49001,49000)/51000+4*v*tail(F(80)))/(1-2*tail(F('.1')**2/(2*v)))
print('upper in 1e-9 rad^2',-(-risk*10**9//1))
assert risk<F('.000196801')
