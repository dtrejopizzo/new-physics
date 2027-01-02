from fractions import Fraction as F
assert 8*F(22,7)*13<400
assert F(1,2)/F(39,1000)<13
x=F(32*13*13,200**2)
assert x/(1-x)<1
def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
H=[[17,2],[2,15]]
Y=[[0,-1],[1,0]]
assert mul(mul(H,Y),H)==[[0,-251],[251,0]]
print('transport, testing and transverse identity OK')
