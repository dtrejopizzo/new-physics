"""Exact algebra controls for AI. No sampling of a supremum."""
from fractions import Fraction as F

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def circle(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))

points=[circle(F(i,3)) for i in range(-5,6)]
count=0
for x in points:
    assert dot(x,x)==1
    for y in points:
        total=tuple(a+b for a,b in zip(x,y))
        assert dot(total,sub(x,y))==0
        for b in points+[(F(0),F(0)),(F(11,10),F(-2)),(F(3,5),F(1,3))]:
            assert dot(total,sub(x,b))==dot(sub(x,b),sub(y,b))+1-dot(b,b)
            count+=1
# Exact commutator on four cardinal reports before the cutoff.
def matmul(a,b):
    return [[dot(row,col) for col in zip(*b)] for row in a]

for a in [F(4,3),F(7,5),F(2)]:
    x,y=[F(1),F(0),F(-1),F(0)],[F(0),F(1),F(0),F(-1)]
    def score(v):
        return [[(i==j)*s+(a-1)*(s+t)/4 for j,t in enumerate(v)] for i,s in enumerate(v)]
    A,B=score(x),score(y)
    AB,BA=matmul(A,B),matmul(B,A)
    for i in range(4):
        for j in range(4):
            assert AB[i][j]-BA[i][j]==(a*a-1)*(x[i]*y[j]-y[i]*x[j])/4
print(count,"dual identities and 48 ideal commutator entries passed")
