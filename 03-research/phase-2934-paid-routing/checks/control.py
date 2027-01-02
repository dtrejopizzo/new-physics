from itertools import permutations,combinations
from fractions import Fraction as F
from math import factorial
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
keys=list(permutations(range(4)))
pairs=list(combinations(range(4),2))
def D(x):
 return ((0 in x)-(1 in x))*((2 in x)-(3 in x))
def row(a):
 return tuple(D([a[i] for i in x]) for x in pairs)
assert len(set(map(row,keys)))==6
def response(a):
 return F(sum(D(x)*D([p.index(a[p[i]]) for i in x]) for p in keys for x in pairs),96)
assert sorted(response(a) for a in keys)==[F(-1,2)]*8+[0]*12+[1]*4
for x in pairs:
 assert sum(D([a.index((1,0,2,3)[a[i]]) for i in x]) for a in keys)==0
R=F('.12')
s=F('.225')
eps=580000/el(20)+F(1,10**8)
lo=R**2-4*R**2*eps
print('erased lower ppm',int(lo*10**6))
for small in (False,True):
 t=F('.03') if small else F('.04')
 x=t*F('.923')
 den=s*(1-F('.15')**2/8)*F('.9')-t
 exponent=30000*x*x/4
 if small: exponent/=F('.411')+2*x/3
 failure=48/el(exponent)
 root=F('.00475') if small else F('.01')
 assert root**2>=4*(s if small else F(1))/40000
 risk=(root+R*t)**2/den**2+4*R**2*(failure+eps)
 print('no pair creation',small,'pilot failure upper ppm',int(failure*10**6)+1,'risk upper ppm',int(risk*10**6)+1)
 assert risk*(5 if small else 1)<lo
assert F('.998')**2500<F('.01')
assert el(F('2.5'))>10
