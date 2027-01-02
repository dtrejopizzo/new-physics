from fractions import Fraction as F
from math import factorial
eta=F('.8')
delta=F('.0004')
a=F('1.11976')
def sine_upper(x):
 return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(7))
assert sine_upper(a)<F('.9')
for N,s in [(10000,F('.08')),(100000,F('.253'))]:
 assert N*delta**2*eta/(1-eta)<=s*s
 print('queries',N,'testing error lower millionths',int((1-sine_upper(s))*500000))
print('necessary queries',int(a*a*(1-eta)/(eta*delta**2))+1)
print('necessary transmission ppm lower',int(10**6*a*a/(a*a+10000*delta**2)))
p=eta*(delta-delta**3/6)**2
n=18000000
assert sum((n*p)**j/factorial(j) for j in range(18))>10
print('direct counting sufficient queries',n)
x=3927*delta
coslo=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(10))
assert -F('.00001')<coslo<coslo+x**20/factorial(20)<F('.00001')
assert int(a*a*(1-eta)/(eta*delta**2))+1==1959161
