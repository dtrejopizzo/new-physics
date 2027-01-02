from fractions import Fraction as Q
from math import factorial
def lower(x):
    return sum(x**k/factorial(k) for k in range(21))
lo,hi=Q(145,100),Q(22,10)
assert 2*(Q(1,10)+Q(6,10))<lo
R=Q(413,1000)
S=Q(568,1000)
assert R**2*(1+hi**2)<1<S**2*(1+lo**2)
v=Q(81,100)/64
assert Q(113,1000)**2>v
d=max(Q(1,2)-R,S-Q(1,2))+2*v/Q(9,10)**3+Q(113,1000)/(1+lo**2)
assert d<Q(16,100)
gain=1-(Q(22,7)*d/2)**2
s=Q(707,1000)*Q(97,100)*Q(995,1000)**6*Q(98,100)**2*gain
t,h=Q(16,1000),Q(22,1000)
failure=4/lower(55000*t*t/2)+2/lower(45000*h*h/4)+Q(1,10**8)
assert failure<Q(1,20)
assert s>Q(597,1000) and s*Q(9,10)-2*t-Q(2,1000)>Q(1,2)
root=Q(1415,1000)
err=h+root*Q(2,1000)
radius=(root*(t+Q(2,1000))+err)/(s-err)
assert radius<Q(89,1000)
print('spacing',lo,hi,'contrast deviation <=',d,'slope > .597')
print('radius < .089, joint failure < .05, shots',55000+45000)
