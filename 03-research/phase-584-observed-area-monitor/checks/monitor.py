from fractions import Fraction as F
from math import factorial
noise=116/sum(F(32**j,factorial(j)) for j in range(80))
assert noise<F(2,10**12)
assert 40+25==65 and 65+25==90
a=F(988,1000)*F(32,100000)
s=sum((-F(45,100))**j/factorial(j) for j in range(6))
assert F(14,1000)**2<s*(a-F(1,10**12))
assert F(99,100)*(F(14,1000)-F(1,20000))**2-noise>F(3,5)*a
c=F(22,14)*F(232*10**6,5*10**14)
loss=F(424,10**6)**2+c*c+F(31,10**8)+F(8,10**9)+noise
assert loss<F(5,10**7)
print('clean upper ppt',1+int(loss*10**12))
print('readings per audit',58*64*40000)
print('monitor error upper attounits',1+int(noise*10**18))
