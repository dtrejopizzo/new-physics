from fractions import Fraction as F
from math import isqrt
T=600
base=sum((F(2*n+1,2)-F(isqrt(n*(n+1)*10**24),10**12))/2**(n+1) for n in range(12))
base+=F(104,4096)+F(832,10**6)+F(56,10000)
for eps in (0,F(1,10**6),F(2,10**6),F(1,10**5)):
    delta=12*(F(351,T**2)+F(717,T**3)+eps*(T+3+F(21,T)))
    risk=base+(10*delta+F(18,1000))**2
    print(eps,'risk upper x1e6',-int(-risk*10**6//1))
    if eps<=F(1,10**6):assert risk<F(3,8)
    else:assert risk>F(3,8)
