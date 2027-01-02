from fractions import Fraction as F
from math import factorial
def upper(x):
    return 1/sum(x**j/factorial(j) for j in range(36))
n=25000
risk=4*(upper(n*F(26,1000)**2/2)+upper(n*F(36,1000)**2/4))
assert risk<F(21,10000)
assert 2*26**2<37**2 and 2*36**2<51**2
assert 1-F(102,826)>F(876,1000) and F(876,1000)**2>F(3,4)
t=F(44,1000)
assert t-t**3/6>F(37,863)
print('joint risk upper ppm',int(risk*10**6)+1,'angle <44 mrad')
