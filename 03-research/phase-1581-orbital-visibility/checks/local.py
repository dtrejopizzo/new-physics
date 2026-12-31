from itertools import combinations,product
from fractions import Fraction as F
signs=[s for s in product((-1,1),repeat=6) if sum(s)%4==2]
chars={tuple(s[i]*s[j] for s in signs) for i,j in combinations(range(6),2)}
assert len(chars)==15 and all(sum(c)==0 for c in chars)
a=2*F(1,12)**2+4*F(1,24)**2
b=2*F(1,4)**2
assert a==F(1,48) and b==F(1,8)
q=F(19,20)**2
v=2*(q/2-q/6)**2+4*(q/6)**2
assert v==q*q/3
risk=8*(400/a+800/b)+16*400/a
assert risk==512000
print(len(signs),len(chars),a,b,v,risk)
