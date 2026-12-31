from fractions import Fraction as F
from itertools import product
from math import isqrt
eta=F(9801,10000)
gamma=F(98505,100000)
atom=F(45,1000)**4/8
guard=atom*eta/8
diff=atom*guard*((F(189,11))**2-1)
assert atom*eta/2>F(1,10**7)
assert guard>F(1,10**8)
assert gamma*F(17,10)*diff/16>F(1,10**13)
print('guard and mismatch lower',guard,gamma*F(17,10)*diff/16)
r=F(-9,10)
# second projection ab,ac. Diagonal mass, off-diagonal divided by sqrt(3)
tab={1:((1+3*eta)/8,-gamma/8),2:((3+eta)/8,gamma/8),
     4:(F(1,2),0),3:((1-eta)/2,0),5:(3*(1-eta)/8,0),6:((1-eta)/8,0)}
left={0:F(1,2),2:(1-eta)/8,1:3*(1-eta)/8}
p=d=0
for bits in product((0,1),repeat=6):
 a,b,c,u,v,w=bits
 weight=F(1,2)
 for x,y in zip(bits,bits[1:]):weight*=(1+r*(-1)**(x+y))/2
 z,s=tab.get(4*u+2*v+w,(0,0))
 fac=weight*left.get(4*a+2*b+c,0)
 p+=fac*z
 d+=fac*s
assert p>0 and d>0 and 12*d*d<=p*p
print('probability, coherence/sqrt3',p,d)
print('conditional negativity floor in billionths',isqrt(3*d*d*10**18//(p*p)))
assert 3*d*d*100>p*p
print('CHSH squared optimum within chosen plane',4+48*d*d/(p*p))
print('expected accepted pairs per 50000, floor',50000*p//1)
