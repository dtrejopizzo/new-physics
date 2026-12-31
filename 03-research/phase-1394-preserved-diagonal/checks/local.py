from fractions import Fraction as F
def mul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def scale(a,k):
    return [[k*x for x in row] for row in a]
t=[[2,-1,-1],[-1,2,-1],[-1,-1,2]]
assert mul(t,t)==scale(t,3)
h=[[1,-1],[1,1]]
assert mul(h,list(zip(*h)))==[[2,0],[0,2]]
for j in range(1,1001):
    e=F(1,j+1)
    a,b=[4*(1-e)**2/(1-e+r*e/2) for r in (1,2)]
    assert b/(a-b)==2/e-1
print('trine and two-basis identities, 1000 exact slack ratios')
# U_b U_b^T gives the amplitudes of the accessible and hidden pair.
for u,norm in [([[1,0],[0,1]],1),(h,2)]:
    assert mul(u,list(zip(*u)))==[[norm,0],[0,norm]]
print('both decoded basis isometries have identical auxiliary amplitudes')
