from fractions import Fraction as F
from itertools import product
# Integer complex matrices scaled by common denominators 5 and 8.
for R,b in product((-1,1),repeat=2):
    A=[[4,-3j*R],[3j*R,-4]]
    B=[[3-3*b,4],[4,3+3*b]]
    logical=[[A[i][j]*B[1-i][1-j] for j in range(2)] for i in range(2)]
    assert logical==[[12*(1+b),-12j*R],[12j*R,12*(b-1)]]
    assert (8-B[0][0])*(8-B[1][1])==16
    assert (8+B[0][0])*(8+B[1][1])>=0
for b in (-1,1):
    vals=[0,0,0]
    for S,R in product((-1,1),repeat=2):
        value=b*(1+R*S*F(3,10)+S*F(2,5))
        for i,sign in enumerate([1,R*S,S]):
            vals[i]+=sign*value/4
    assert vals==[b,b*F(3,10),b*F(2,5)]
# p^2=1-p. Pairs denote a+b p.
def mul(x,y):
    a,b=x
    c,d=y
    return (a*c+b*d,a*d+b*c-b*d)
p=(0,1)
q=mul(p,p)
assert q==(1,-1) and mul(p,q)==(-1,2)
assert mul(q,q)==(2,-3)
assert mul(p,mul(q,q))==(-3,5)
assert 5*F(61803,100000)-3>F(3,10)**2
assert F(61803,100000)**2+F(61803,100000)<1
tau=F(3,10)
rho=F(1,16)
J=2
assert F(100000//J)*tau**2*rho**2/(2*J**3)<2
print('four exact product compressions, sign extraction, optimal strength above 3/10')
print('100000 attempts, J=2, rho=1/16: simultaneous tail exponent below 2, bound vacuous')
from math import factorial
n=50000
r=F(1,10)
L=2*J/(n*tau)
V=J**2/(n*tau**2)
exponent=r*r/(2*(V+L*r/3))
assert sum(exponent**i/factorial(i) for i in range(20))>250
print('real-component gate rho=1/10, exponent',exponent,'false accept <1/250, false reject <4/250')
