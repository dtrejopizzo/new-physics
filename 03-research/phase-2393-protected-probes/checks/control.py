from fractions import Fraction as F
from math import factorial
for u in (-1,1):
    for lam in (F(-1),F(1,3),F(1)):
        assert sum(t*(1+lam+(1-lam)*t*u)/4 for t in (-1,1))==u*(1-lam)/2
assert sum(((-1)**(i*k))*[[1,1],[1,-1]][i][k] for i in range(2) for k in range(2))==4
assert sum(1j**j for j in range(4))==0
g=1-F('.08')**2/2-F(88,10**6)
assert g>F('.996') and 8*g**4>F('2.8')**2
assert F('1.414')**2<2 and (2+F('1.414'))/4>(F('2.58')/F('2.8'))**2
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(45))
false=8*tail(3500*F('.3')**2/32)
miss=tail(F(4000,128))+tail(3500*F('.28')**2/32)
risk=256/(16000*F('2.8')**2)
assert false<F('.0005') and miss<F('.0002') and risk<F('.0021')
print('risk upper',risk,'false alarm < .0005, miss < .0002, electrons',16000*6)
