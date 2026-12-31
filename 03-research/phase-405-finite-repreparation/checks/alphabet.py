from fractions import Fraction as F
# Explicit commuting calibration with three input cells and two reports.
s=[F(1,4),F(1,4),F(1,2)]
r=[F(1,8),F(3,8),F(1,2)]
cells=[[0,1],[2]]
def recover(v):
    out=[0]*len(v)
    for c in cells:
        for j in c:
            out[j]=s[j]*sum(v[k] for k in c)/sum(s[k] for k in c)
    return out
assert recover(s)==s
assert sum(abs(x-y) for x,y in zip(recover(r),r))/2==F(1,8)
print('commuting half distance',F(1,8))
for d in [1,2,4,8]:
    m=32
    M=m**d
    # cube lower bound with radius 1/(4m), upper with K=3/2
    assert M*F(1,2*m)**d<=F(1,2)
    print('dimension',d,'alphabet',M,'entropy lower',F(1,96*d*m*m),'upper',F(3,2*m*m))
