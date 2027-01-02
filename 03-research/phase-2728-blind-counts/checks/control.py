from fractions import Fraction as F
N=100000
m=F(399,1000)+F(399,1000)**2/3
r=F(1,15000)
a=F(3,20)
c=F(10074,10000)
w=F(8,3)
D=40900
inv=1/m+8/(9*F(42,100)*N*m*m)+N*w*200/(42000*D)
V=c*c*((4+4*r*r/3)*inv+N*w*w*200/(2*D*D))
s=c*F(16,9)/D
b=max(c-1,1-c*F(994,1000)+200*s)
B=N*(F(213,1000)*(b+15*s)+c*r)**2
tail=N*2*a*a*(F(1,2**50)+F(1,2**70)+F(N,10**14))
lower=4/(F(2,5)*(1+2*a*a*F(2,15)/(1-2*a*a))+20/(N*a*a))
assert 42000-400*w>D
assert V+B+tail<F(947,100) and lower>F(972,100)
print('upper',V+B+tail,'lower',lower)
assert F(11,4)**200/2**400 < F(1,2**70)
from itertools import combinations
def mark(o):
    return tuple((2 if len(o)==3 else 1)*((i in o)-(i+1 in o)) for i in (0,2))
for k,j in [(3,2),(4,2),(4,3)]:
    for t in combinations(range(4),k):
        rows=[mark(o) for o in combinations(t,j)]
        for axis in range(2):
            assert 3*sum(x[axis] for x in rows)==len(rows)*mark(t)[axis]
print('uniform subset averages OK')
