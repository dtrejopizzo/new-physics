from fractions import Fraction as F
from math import comb
m,N=17,100000
q=F(1,10)+F(1,16)*(F(1,2)-F(1,10))
b=sum(comb(m,j)*q**j*(1-q)**(m-j) for j in range(9,18))
assert b==F(78862278359,1125899906842624)
J=N*b*b/24
L=1/(1+J)
assert L>F(999979,1000000)
print("b",b,"J upper",J,"risk lower",L,"floor millionths",L*10**6//1)
