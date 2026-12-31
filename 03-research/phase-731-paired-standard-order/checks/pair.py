from fractions import Fraction as Q
m=Q('.9')
def variance(v):
    return v/2+v*v/(m*m)
assert variance(Q('.001')) < Q('.000502')
assert variance(Q('.09')) == Q('.055')
assert 2*(Q('.000502')+Q('.01')*Q('.055'))<Q('.046')**2
assert 2*Q('.055')<Q('.332')**2
assert (Q('.046')+Q('.332'))/Q('.98')<Q('.386')
assert Q('.398')**2>4*Q('.432')**2*Q('.301')*Q('.699')
print("scaled root saving", (Q('.432')*m-Q('.386'))/2)
