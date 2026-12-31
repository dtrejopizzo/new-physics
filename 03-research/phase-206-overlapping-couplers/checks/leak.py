from fractions import Fraction as F
from math import isqrt
def root(x):
    return F(isqrt(x*10**36//1)+1,10**18)
d=F(3,2)*2*F(7,10)*F(4,1000)
p=(root(F(12028,10**6))+d)**2
bad=2*((1+p*F(7,10))**40/F(17,10))**250
miss=(root(bad)+F('0.00634'))**2
print('row error',d,'defect upper ppm',-(-p*10**6//1))
print('miss upper billionths',-(-miss*10**9//1))
assert miss<F(41,10**6)
