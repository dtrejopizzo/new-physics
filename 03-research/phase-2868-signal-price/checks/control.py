from fractions import Fraction as F
from math import comb,factorial
eta=F('.8')
b=F('3.5')
c=b*b/2
R=F('.35')
s=F('.32')
assert s*R<F('.16')
I=max((eta-s)**2/(1-((eta-s)*R)**2),s*s/(1-(eta*F('.8')+s*R)**2))
assert I<F('.238')
theta=F('.01')
pad=(12*theta**2+576*theta**3)*F('.01')
chi=2*(F('.056')+2*pad)
assert chi<F('.112072')
g=F('.000365')
for E in (F('.065'),F('.55'),F('.57')):
 r=F('.895')*b/c*F('1.000001')*F(1,10**8)*(__import__('math').isqrt(int(E*10**16))+1)+F(1,10**8)
 contrast=chi*r*r+2*r*g+g*g
 risk=1/(100000*I*contrast+(F(22,7)/R)**2)
 print('E',E,'contrast upper billionths',int(contrast*10**9)+1,'risk lower billionths',int(risk*10**9))
 assert risk>F('.002021337')
