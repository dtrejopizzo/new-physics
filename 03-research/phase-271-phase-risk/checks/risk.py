from fractions import Fraction as F
from math import factorial
R,m,c=map(F,['.11','.51','.8'])
N,n,k=100000,24000,2000
assert 2*n+k==50000
exponent=2*(m*N-50000)**2/N
tail=1/sum(exponent**i/factorial(i) for i in range(41))
v=(1-(c-R**2/2)**2)/k
lower=4/(N*m*c*c/2+10/R**2)
for eps in map(F,['0','.005']):
    eta=eps+R**2/3
    bias=R**2/4+eta
    upper=(F(3,n)+4*R**2*(v+bias**2+eta**2))/c**2+4*R**2*tail
    assert upper<lower*(F('.92') if eps==0 else F('.98'))
    print('spread',eps,'upper in 1e-9 rad^2',-(-upper*10**9//1))
print('lower in 1e-9 rad^2',lower*10**9//1)
