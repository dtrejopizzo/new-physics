from fractions import Fraction as F
from math import comb,factorial
b,m,w=830,30,4
v=F(77952581,320000000)
d=F(1,25)
D=2*d
J=b-w+1
N=b*m*4
assert N==99600 and b%5==0
B=D**2*(4*w*w-1)/6+8*d*d/w
A=(4/v**2-1)/(m*w)
V=sum(comb(4,j)*A**j*(1+2*sum(F(w-h,w)**j for h in range(1,w))) for j in range(1,5))/J
risk=B**2+V+4*b*D**2/J**2
assert risk<F('.024')
gap=F('.0315')
assert (F('.195')-gap)**2>F(4,5*m)
assert v*(1-F('.36')**2/2)-F('.195')>gap
assert N*gap**2/8>12
assert sum(F(12**i,factorial(i)) for i in range(30))>100000
print("bias",B,"risk upper in millionths",1+int(risk*10**6),"ticks",2*b)
