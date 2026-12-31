from fractions import Fraction as F
from itertools import product
# lower and upper bounds on 6/(4+2 sqrt(2))
lo=F(6)/(4+2*F(1414214,10**6))
hi=F(6)/(4+2*F(1414213,10**6))
assert 1414213**2<2*10**12<1414214**2
for power in [F(99,100),1-F(306,10**12)]:
 k=0
 while lo**k*power>F(1,10**9):k+=1
 assert hi**k*power<=F(1,10**9)
 print("necessary pairs",power,k)
# check every local pure response for the random audit game
S=(-1,1)
T=list(product(S,repeat=4))
def payoff(a,b):
 return F(sum(max(r*(a[2*x+i]+(-1)**(x*y)*s*t*b[2*y+j]) for r in S)
              for x,y in product((0,1),repeat=2)
              for i,s in enumerate(S) for j,t in enumerate(S)),32)
assert max(payoff(a,b) for a,b in product(T,repeat=2))==F(3,4)
print("one-arm ceiling",F(3,4))
