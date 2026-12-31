from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(100))
e=F(2,100)
assert F(99,100)*(1-e*e/2)**12*(1-F(6,100)**2/2)>F(985,1000)
assert 7*e**4+20*e**12<F(1,10000)
D=F(5,1000)
assert F(4,1000)+26*e**4<D*F(98,100)
risk=F(0)
peaks=[]
for n,t,a in [(75000,F(3,100),F(38,100)),(25000,F(1,10),F(22,100))]:
    d=t*F(98,100)
    H=4/d
    v=2*F(1001,10000)/(n*d*d)
    p=2*F(1091,10000)/(n*d*d)
    peaks.append(p)
    K=(3-2*a)/(1-a)**2
    risk+=v*(1+2*H/n+K*(3*p+H**2/n**2))+4*tail(a*a/(2*(p+H*a/(3*n))))
risk+=8*peaks[0]*peaks[1]+D**2+4*D*sum(peaks)
print('risk upper millionths rounded up',1+risk*1000000//1)
assert risk<F(427,100000)<F(966,1000)/226
delta=F(7,100)
assert delta**2-delta**4/12>F(1,226)
assert F(999,1000)**3-F(7,1000)>F(99,100)
