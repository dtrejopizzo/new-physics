from fractions import Fraction as F
from math import factorial
N=100000
t=F('.923')*F('.027')-F('.004')
x=N*t*t/(2*(F('4.008')+F('4.004')*t/3))
def lower(z):
    return sum(z**j/factorial(j) for j in range(30))
assert lower(x)>200
assert lower(F(7))>1000
assert N*F('.062')**2/8>42
assert N*(F('.923')*F('.27')-F('.004'))**2/8>560
assert F('.009')**2>F('8.008')/N
assert (F('.009')+F('.004'))**2/F('.27')**2+F(1,10**18)<F('.0024')
print('false issue < 0.04, nominal risk < 0.0024, marginal pass < 1e-200')
