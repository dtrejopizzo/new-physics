from fractions import Fraction as F
from math import isqrt
def up(x):
    return F(isqrt(x*10**30//1)+1,10**15)
rho=F(23,1000)
assert rho*rho>F(1,1900)
s=t=F(1)
for j in range(1,40):
    t*=F(7635,1000*j)
    s+=t
assert s>1900
d=F(3,2)*up(F(5))*F('0.0028')+F('0.003')
p=(up(F('0.012028'))+(1+rho)*d)**2
bad=2*((1+p*F('0.6'))**40/F('1.6'))**250
miss=(up(bad)+F('0.00634'))**2
print('defect upper ppm',-(-p*10**6//1),'miss upper billionths',-(-miss*10**9//1))
assert miss<F('0.000041')
