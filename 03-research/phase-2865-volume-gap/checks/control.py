from fractions import Fraction as F
from math import factorial,comb
D=3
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
 return sum((-1)**(k//2)*a**k/factorial(k)*sum(F(comb(k,r)*(-1)**(k-r),2**(k-r)*(l+r+1)) for r in range(k+1)) for k in range(0,82,2))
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
assert F(8)**82/factorial(82)<F(1,10**40)
m=7
def check(t,G,A):
 return ok([[t*G[i][j]-A[i][j]-10**9*int(i==j) for i in range(m)] for j in range(m)])
Id=[[int(i==j)*10**22 for i in range(m)] for j in range(m)]
@lru_cache(None)
def cs(d):
 x=pi*5*d/8
 return sum((-1)**(k//2)*x**k/factorial(k) for k in range(0,112,2))
def both(A):
 return [[round(2*cs(i-j)*A[i][j]) for i in range(m)] for j in range(m)]
G2=both(G)
assert F(12)**112/factorial(112)<F(1,10**50)
for r,t in [(-1,10000),(0,F('.17')),(1,10),(2,1000)]:
 assert check(t,G2,Id if r<0 else both(mat(r))),r
z=F('.000117')
c=F('6.125')
tau=F('.002001')
assert (10+tau*tau*1000)+c*c*(F('.17')+tau*tau*10)<F('4.06')**2
assert F('.413')**2>F('.17')+tau*tau*10
assert 265**2>70000
def step(K,A,B):
 K,A,B=map(F,(K,A,B))
 assert B*B*(1-K*K-F('.014')**2)>1
 E=z*(B*F('4.06')+B*B*A*F('.014')*F('.413'))/F('.999999')
 peak=265*F('1.000001')*E
 l2=200*F('1.000001')*E
 q=10*z+F('.005')*(peak+c*F('.014'))
 norm=F('3.5')*l2/c+q+4*z
 print('upper millionths peak L2 preloss',*(int(x*10**6)+1 for x in (peak,l2,norm)))
 return peak,norm
for K,A,B,a,k in [('.99','32','7.2','1.25','.55'),('.55','1.25','1.21','.16','.08'),('.08','.16','1.004','.127','.058')]:
 p,norm=step(K,A,B)
 assert p<F(a) and norm<F(k)
assert F('.8')*F('.058')**2<F('.0027')
risk=1/(100000*F('.0027')*F('.64')/(1-F('.28')**2)+(F(22,7)/F('.35'))**2)
assert risk>F('.0037')
assert F('.8')/F('.83')<F('.983')**2
assert F('.983')+F('.000365')/F('.894')<F('.99')
# dilution of residual squared length
initial=1-F('12.25')*z*z
s0=F('.014')**2/initial
x=c*2*F('.31')
upper=sum(x**j/factorial(j) for j in range(21))+2*x**21/factorial(21)
assert (1-F('.99')**2+F('12.25')*z*z)*upper<initial
assert min(2*c*(F('.5')-s0),c*c*F('.31')/2-c*s0)>F('5.8')
print('risk lower billionths',int(risk*10**9),'high branch central squared drive integral above 5.8')
