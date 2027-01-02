from fractions import Fraction as F
from math import comb,factorial
def low(x):
    return sum(x**i/factorial(i) for i in range(120))
fail=1/(F('.54')**60*low(F('.23')*224))+600/low(F('.45')*128*F('.7')**2)
assert fail<F('.000001')
b,m,w=705,30,4
v=F(77952581,320000000)
d=F(1,25)
D=2*d
J=b-w+1
B=D**2*(4*w*w-1)/6+8*d*d/w
A=(4/v**2-1)/(m*w)
V=sum(comb(4,j)*A**j*(1+2*sum((i/w)**j for i in range(1,w))) for j in range(1,5))/J
f=(1+F('.965')**2)/2
risk=((B+1-f)**2+V+4*b*D**2/J**2)/f**2+F('.000004')
assert risk<F('.037')
assert 4*b*m+60*256==99960
assert (F('.185')-F('.034'))**2>F(4,180)
assert F('.965')*v*(1-D**2*F(179,24))>F('.219')
assert 1/low(84240*F('.034')**2/8)+fail<F('.00001')
print("risk upper millionths",int(10**6*risk)+1,"failure upper billionths",int(10**9*fail)+1)
