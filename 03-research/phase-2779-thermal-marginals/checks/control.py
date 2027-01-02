from fractions import Fraction as F
from math import factorial
for n in (100,85):
    t=F(1,n)
    E=1/sum((n*F(1,20))**j/factorial(j) for j in range(40))
    w=288*t**3*E
    mid=4*w/(1-w)
    full=mid/(1-F(96,100))
    path=mid/(1-F(78,100))
    risk=1/(16000*path+(F(22,7)/F(35,100))**2)
    assert full<F(1,1000) and path<F(1,1000) and risk>F(12,1000)
    print(n,'Fisher upper billionths (mid, full, path)',*[int(z*10**9)+1 for z in (mid,full,path)],'risk floor millionths',int(risk*10**6))
    assert F(35,100)**2*16000*path<F(49,100)**2
    assert F(35,100)**2*F(51,100)>F(62,1000)
    print('marginal-only two-point risk exceeds .062')
