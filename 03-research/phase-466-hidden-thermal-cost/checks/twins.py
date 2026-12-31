from fractions import Fraction as F
import math
# One writer, one reader. Early interval length 1, temperature 5.
d=5
assert d>2*2
low=F(1,2)*(1-F(d*d,4*5**2))/4
assert low==F(3,32)
# exp(1)<3 by the geometric bound on factorial tails. exp(6)>400.
assert sum(F(6)**j/math.factorial(j) for j in range(16))>400
# sqrt(2)*n/(pi*(n^2-x^2)) <= 1/1000 on n>=1000, |x|<=30.
assert F(3,2)*1000/(3*(1000**2-30**2))<F(1,1000)
high=30*d*F(1,1000)**2+F(1,400)
assert low-high>F(9,100)
print('thermal contrast lower bounds',low,high,low-high)
for b in (F(1,10),F(1,10000)):
    for j in range(51):
        z=F(j,50)
        # Integrated emitted intensity divided by b
        h=z/(1-b+b*z)
        assert 1-b*h==(1-b)/(1-b+b*z)
print('102 capture-to-emission identities')
