from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**j/factorial(j) for j in range(100))
e=F(2,100)
assert F(99,100)*(1-e*e/2)**12*(1-F(6,100)**2/2)>F(985,1000)
assert 7*e**4+20*e**12<F(1,10000)
D=F(5,1000)
assert F(4,1000)+80*e**4<D*F(98,100)
risk=F(0)
peaks=[]
for n,t,a in [(73500,F(3,100),F(38,100)),(24500,F(1,10),F(22,100))]:
    d=t*F(98,100)
    H=4/d
    v=2*F(1001,10000)/(n*d*d)
    p=2*F(1091,10000)/(n*d*d)
    peaks.append(p)
    K=(3-2*a)/(1-a)**2
    risk+=v*(1+2*H/n+K*(3*p+H**2/n**2))+4*tail(a*a/(2*(p+H*a/(3*n))))
risk+=8*peaks[0]*peaks[1]+D**2+4*D*sum(peaks)
print('risk upper millionths rounded up',1+risk*1000000//1)
assert risk<F(437,100000)<F(99,100)/226
delta=F(7,100)
assert delta**2-delta**4/12>F(1,226)
assert F(999,1000)**3-F(7,1000)>F(99,100)
from itertools import combinations, product
groups={}
for x in combinations(range(1,7),3):
    l=tuple(int(1 in x)+int(j in x)-1 for j in range(2,6))
    groups.setdefault(tuple(v%2 for v in l),[]).append(x)
    for b in product((0,1),repeat=4):
        assert abs(sum((2*u-1)*v for u,v in zip(b,l)))<=4
assert len(groups)==10 and all(len(v)==2 and set(v[0]).isdisjoint(v[1]) for v in groups.values())
assert risk<F(4354,10**6)
pi=F(22,7)
slots=[26,26,11,37,6]
for B,t in zip([24*pi/5+F(12,100)]*2+[2*pi,7*pi,pi],slots):
    x=F(t,10000)
    assert x*12000>=2*B and x*x*10**8>=2*pi*B
assert F(sum(slots),10000)+F(9,1000)<F(1,49)
assert 98000*50==100000*49
assert 1000000//11//4==22727
base=F(0)
for n,t,a in [(3*22727,F(3,100),F(38,100)),(22727,F(1,10),F(22,100))]:
    d=t*F(98,100)
    v=2*F(1001,10000)/(n*d*d)
    p=2*F(1091,10000)/(n*d*d)
    base+=v*(1+8/(d*n)+(3-2*a)/(1-a)**2*3*p)
assert base>F(1,226)
print('ten labels; deadline slots',sum(slots),'/10000; 10 percent overhead loses bound')
