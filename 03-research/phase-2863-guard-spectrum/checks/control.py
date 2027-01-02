from fractions import Fraction as F
from math import factorial,comb
D=1
L=F(3,2)
pi=F('3.14159265358979323846264338327950288419716939937510')
def mul(a,b):
 return [sum(a[j]*b[i-j] for j in range(len(a)) if 0<=i-j<len(b)) for i in range(len(a)+len(b)-1)]
def der(a):return [a[i]*i/L for i in range(1,len(a))]
w=[0,0,1,-2,1]
p=mul(w,[0,L,-L])
from functools import lru_cache
@lru_cache(None)
def moment(j,l):
 if not j:return F(1,l+1)
 # integral s^l exp(i a s), shift to midpoint later via direct series
 a=pi*L*j/2
 return sum((-1)**(k//2)*a**k/factorial(k)*sum(F(comb(k,r)*(-1)**(k-r),2**(k-r)*(l+r+1)) for r in range(k+1)) for k in range(0,60,2))
def mat(r):
 def entry(i,j):
  d=abs(i-j)
  def integ(a):
   return L*sum(x*moment(d,k) for k,x in enumerate(a))
  if r<0:return integ(p)
  a,b=pi*i/2,pi*j/2
  z=integ(mul(w,w))
  if r==0:return z
  y=integ(mul(der(w),der(w)))
  if r==1:return y+(a*a+b*b)*z/2
  # Fourier transform of derivative product via integration by parts
  return integ(mul(der(der(w)),der(der(w))))+(a*a+b*b+4*a*b+(a-b)**2)*y+(a**4+b**4)*z/2
 return [[round(entry(i,j)*10**22) for i in range(-D,D+1)] for j in range(-D,D+1)]
def ok(A):
 for k in range(len(A)):
  if A[k][k]<=0:return False
  for i in range(k+1,len(A)):
   for j in range(k+1,len(A)):
    A[i][j]-=F(A[i][k]*A[k][j],A[k][k])
 return True
G=mat(-1)
def atan(z):
 return sum((-1)**i*F(1,(2*i+1)*z**(2*i+1)) for i in range(45))
assert abs(16*atan(5)-4*atan(239)-pi)+F(20,5**91)<F(1,10**49)
assert F(12,5)**60/factorial(60)<F(1,10**56)
for r,t in [(-1,12000),(0,F('.17')),(1,11),(2,1200)]:
 A=mat(r)
 assert ok([[t*G[i][j]-(int(i==j)*10**22 if r<0 else A[i][j])-10**9*int(i==j) for i in range(3)] for j in range(3)])
z=F('.000117')
assert z*F('.894')*F('3.5')>F('.000365')
assert 32*z*F('1.5')+F(1,10**8)<F('.006')
assert F('1.007')*F('.994')>1
assert 50*z+39*F('.0002')<F('.014')
assert F('1.007')**2*32*F('.014')<F('.46')
tau=F('.002001')
h=F('.413')+tau*F('3.32')
hp=F('3.32')+tau*35
E=z*(F('1.007')*hp+(F('.46')+F('6.125')*F('1.007'))*h)/F('.999999')
peak=190*E
assert 190**2>3*12000
mass=(F('.895')*(F('1.000001')*peak+F('.014'))+F('.000365'))**2
print('peak, pilot mass upper millionths',int(peak*10**6)+1,int(mass*10**6)+1)
assert mass<F('.035')
assert mass<F('.019')
assert 1-F('.080')/(45000*F('.02')**2)>F('.9955')
