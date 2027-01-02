from fractions import Fraction as F
from math import isqrt
R,L,v=map(F,['.35','.8','.8'])
goal=F('.002028031')
def cost(info):
 a=1/(v*v*info)
 b=(1+(R/L)**2)*(a-L*L)
 s=10**12
 return a+b+2*F(isqrt(int(s*s*a*b)),s)
def floor(c,n):
 return R*R*c/(c+n*R*R)
c=cost(F('.035899'))
needed=c*(1/goal-1/(R*R))
print('risk lower trillionths',int(floor(c,90000)*10**12))
print('minimum nonmonitor shots',int(needed)+1)
assert floor(c,90000)>F('.002063889')
assert floor(cost(F('.0365')),90000)>goal
assert F('.005')*F('.35')-F('.0025')*F('.35')==F('.000875')
