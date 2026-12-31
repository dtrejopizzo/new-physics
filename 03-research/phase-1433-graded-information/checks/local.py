from fractions import Fraction as F
# Scalar probabilities at the center and gradients for the flagged record.
record=[(F(1,4),F(x,4),F(y,4)) for x,y in [(1,0),(-1,0),(0,1),(0,-1)]]
def fisher(rows):
    assert sum(p for p,x,y in rows)==1
    assert sum(x for p,x,y in rows)==sum(y for p,x,y in rows)==0
    return tuple(sum(z/p for p,x,y in rows for z in [f(x,y)]) for f in
                 [lambda x,y:x*x,lambda x,y:x*y,lambda x,y:y*y])
aligned=[(p/2,sign*(abs(x)+abs(y))/2,F(0)) for p,x,y in record for sign in [-1,1]]
assert fisher(record)==(F(1,2),0,F(1,2))
assert fisher(aligned)==(1,0,0)
print(fisher(record),fisher(aligned))
