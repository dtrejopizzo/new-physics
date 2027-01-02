from fractions import Fraction as F
from math import factorial
from itertools import permutations
def el(x):
 return sum(F(x)**i/factorial(i) for i in range(100))
H=list(permutations([-1,0,1]))
for i in range(3):
 for j in range(3):
  assert sum(h[i]*h[j] for h in H)==(4 if i==j else -2)
R,t,sig=map(F,['.12','.045','.01'])
assert sig**2==F(4,40000)
assert 2*F('.923')**2-1<F('.707') and F('1.414')**2<2
delta=54*8/el(30000*(F('.923')*t)**2/4)
eps=580000/el(20)+F(1,10**8)
def cost(L):
 if L<=t:return R**2
 d=L-t
 a=min(1/L,d/(d*d+sig**2/R**2))
 return sig**2*a*a+R**2*(1-a*d)**2
print('pilot plus TV ppm ceiling',int((delta+eps)*10**6)+1)
for c in [F(2,3),F('.9'),F(1)]:
 L=F('.225')*(1-F('.15')**2/8)*c-t
 risk=cost(L)+4*R**2*(delta+eps)
 print('response',c,'empirical floor ppm',int(L*10**6),'risk upper ppm',int(risk*10**6)+1)
 assert risk<R**2-4*R**2*eps
print('zero fallback envelope ppm',int((R**2+4*R**2*(delta+eps))*10**6)+1)
