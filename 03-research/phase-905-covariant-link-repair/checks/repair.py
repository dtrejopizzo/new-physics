from fractions import Fraction as F
from math import factorial
for j in range(19):
    for t in range(19):
        y=[(t+i*j)%19 for i in range(3)]
        for a,b in ((0,1),(1,2),(0,2)):
            assert (y[b]-y[a])*(10 if b-a==2 else 1)%19==j
n=1800
assert sum(F(9**k,factorial(k)) for k in range(22))>8000
assert F(613,1000)**2>F(3,8) and 42**2<n
D=F(2,8000)+8*(1/(2*n*F(33,100)**2)+2*F(613,1000)/(F(23,100)**3*n*42))
base=F(97,100)*F(999,1000)*(1-D-F(1,1000))*F(4,5)*F(899,1000)*F(3,4)
M=32768
p=F(1,2000000)
e=18*F(22,7)**4/(M+1)**2
loss=2608000000*(p*e+6*p*p)
score=base-loss-F(6*16052076,10**10)
assert score>F(48,100)
print('transport penalty below',loss,'mean lower',score)
