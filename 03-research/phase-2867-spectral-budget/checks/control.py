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
E=F('.065')
assert F('.255')**2>E
delta=F('.000365')+F(1,10**8)
mass=(F('.895')*b/c*F('1.000001')*F('.255')+delta)**2
risk=1/(100000*I*mass+(F(22,7)/R)**2)
print('score upper millionths, mass upper millionths, risk lower billionths',int(I*10**6)+1,int(mass*10**6)+1,int(risk*10**9))
assert risk>F('.002021337')
D=128
A=11
assert 4*A*A*F(comb(4*D,2*D),2**(4*D))<25
assert F('.855')**D*A<F('.000001')
assert F('.71')**2>F('.5')
base=1-(F(22,7)*F('.06')/4)**2/2
assert base**(2*D)>F('.74')
assert sum(4**i/F(factorial(i)) for i in range(10))>50
low=F('.1')*(A*F('.74')*F('.98'))**2
assert eta*(b/c)**2*low>1
print('late energy lower millionths',int(low*10**6))
assert F('2.502')*F('.138')**2<E
assert 2*F('.000117')*F('1.007')<F('.00026')
