from fractions import Fraction as F
from itertools import product
assert (5+15)*F(1,16)==F(5,4)
assert F(5,4)/5==(5-F(5,4))/15==F(1,4)
assert (24*F(1,6)-4)==0
for c in product([F(i,10) for i in range(-10,11)],repeat=3):
 tr=2*sum(c)
 tr2=2*sum(2*x*x-1 for x in c)
 chi=((tr*tr+tr2)/2-1)/20
 assert chi==(2*sum(c)**2+2*sum(x*x for x in c)-4)/20
 if min(c)>=0: assert chi>=(6*min(c)**2-1)/5
floor=F(1,36)-F(5,576)
assert floor==F(11,576) and F(16,36*384)<4*floor**2
assert F(512,3)*F(5,4)*F(15,2)==1600
assert 4*(32*F(75,4)+F(5,4)*1600)==10400
print('grid',21**3,'threshold cosine squared',F(1,6),'floor',floor,'RMS coefficient',10400)
