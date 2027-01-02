from fractions import Fraction as F
from math import factorial
from itertools import permutations
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
n=69999
q=F('.35')
eta=F('.02')
cap=25500
R=F('.12')
t=F('.03')
assert el(F('6.77'))>54*16
assert (2*F('.98')**2-1)**2 < (1+F('.707'))/2 and F('1.414')**2<2
reg=(3*F('6.77')/eta+2*eta*cap)/(n*q)
floor=F('.225')*(1-F('.15')**2/8)*F('.98')
var=4*(1/(1-q)+R**2/q)/n
delta=1/el(2*F(cap-n*q)**2/n)+1/el(n*q*t*t/(4+2*t))
eps=580000/el(20)+F(1,10**8)
for L in (F('.105'),F('.083')):
 assert L+reg+t<floor*(1 if L==F('.105') else F('.9'))
 risk=var/L**2+R**2*delta+4*R**2*eps
 print('threshold',L,'risk upper ppm',int(risk*10**6)+1,'inconclusive upper ppm',int((delta+eps)*10**6)+1)
 assert risk<R**2-4*R**2*eps
print('regret upper ppm',int(reg*10**6)+1)
for i in range(3):
 assert sorted(p[i] for p in permutations(range(3)) if sum(v==j for j,v in enumerate(p))==1)==[0,1,2]
