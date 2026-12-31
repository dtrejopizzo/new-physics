from fractions import Fraction as F
from itertools import product
# Probability range over four raw input words for each immediate truth table
classes=set()
for table in product((0,1),repeat=4):
 q=[sum(table[j]*9**(2-bin(i^j).count('1')) for j in range(4)) for i in range(4)]
 classes.add((min(q),max(q)))
print(sorted(classes))
assert classes=={(0,0),(100,100),(1,81),(19,99),(10,90),(18,82)}
A=F(65,66);B=F(67,840)
pi=F(22,7); lo=F(314,100)
a=A/(2*lo);b=B/(6*lo)
amin=A*(1-F(8,300))/(2*pi)
M=F(932,1000)/(108*lo**2)
assert M<F(3,100)**2
w=F(64,100)*M
d=F(9,100)+F(32,100)*amin-F(64,100)*a*b
assert 1-2*F(1,10)-F(8,10)*(a+b)>F(1,2)
I=2*(w+w*w)/d/(1-w/(4*d*d))+102*w*w
N=100000
lower=1/(N*I+4*pi**2)
c2=A*B*(1-F(64,1000)*F(3,5))**2/(9*pi**2)
P=(a+3*b)/4
q=F(1,100)+F(8,10)*P
upper=q*(1-q)/(N*F(81,100)**2*F(3,4)*c2)+F(1,4*81**2)
print('Pair lower millionths',int(lower*10**6))
print('Copy upper millionths',int(upper*10**6)+1)
assert d>F(3,100) and q<F(1,2) and P<F(9,100)
assert lower>F(1164,10**6) and upper<F(1083,10**6)
assert upper<F(931,1000)*lower
