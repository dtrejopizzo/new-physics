from fractions import Fraction as F
from itertools import permutations
# Phasors and disk value with common denominator 5, means only.
p=[(5,0),(3,4),(4,3),(3,4),(5,0),(4,3)]
def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]
def cross(a,b):
    return a[1]*b[0]-a[0]*b[1]
x=(2,-3)
X=Y=B=n=0
for a,b,c,d,e,f in permutations(p):
    signal=(2*a[0]+3*a[1],2*b[1]-3*b[0])
    pilot=(c[0]+d[0],e[1]+f[1])
    X+=dot(signal,pilot)
    Y+=cross(signal,pilot)
    B+=c[0]*d[0]+e[1]*f[1]
    n+=1
mu=F(sum(dot(a,b) for a,b in permutations(p,2)),25*30)
assert F(B,n*25)==mu
assert F(X,n*250)==mu*F(x[0],5)
assert F(Y,n*250)==mu*F(x[1],5)
print('assignments',n,'pair mean',mu,'cross mean',F(X,n*250),F(Y,n*250))
# Fixed arc with v=4/5, r=3/4. Include unknown mean length.
v=F(4,5)
r=F(3,4)
assert 1-v*v==F(3,5)**2 and 1-v*v*r*r==F(4,5)**2
bound=((1+F(4,5)+r*(1+F(3,5)))/v)**2/4
assert bound==F(225,64)
print('fixed arc normalized lower',bound)
