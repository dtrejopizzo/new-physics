from fractions import Fraction as F
for n in (100,200,1000):
    e=F(1,n)
    q=2*e+e*e
    p=e+e*e
    z=e+q
    cost=(2*(1+3*p)+2*z)/(1-q)**2
    assert (e/5+e*e/100)*(1+2*e*e/100)+2*e*e/100<e
    assert 2<cost<F(9,4)
    print(n,cost)
e=F(1,100)
q=2*e+e*e
p=e+e*e
z=e+q
N=1000
second=(1+3*p+z+3*q*q/(4*z*z*N))/(1-1/(z*N))
bound=(1+3*p+z+second)/(1-q)**2
assert bound<F(9,4)
print('finite',bound)
