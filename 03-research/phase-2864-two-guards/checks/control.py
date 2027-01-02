from fractions import Fraction as F
from math import factorial,comb
D=2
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
assert F(24,5)**60/factorial(60)<F(1,10**40)
m=5
def check(t,G,A):
 return ok([[t*G[i][j]-A[i][j]-10**9*int(i==j) for i in range(m)] for j in range(m)])
Id=[[int(i==j)*10**22 for i in range(m)] for j in range(m)]
for r,t in [(-1,1600000),(0,F('.17')),(1,12),(2,2000)]:
 assert check(t,G,Id if r<0 else mat(r)),r
def cs(d):
 x=pi*5*d/8
 return sum((-1)**(k//2)*x**k/factorial(k) for k in range(0,96,2))
def both(A):
 return [[round(2*cs(i-j)*A[i][j]) for i in range(m)] for j in range(m)]
G2=both(G)
assert F(8)**96/factorial(96)<F(1,10**60)
for r,t in [(-1,1100),(0,F('.16')),(1,10),(2,1000)]:
 assert check(t,G2,Id if r<0 else both(mat(r))),r
z=F('.000117')
c=F('6.125')
tau=F('.002001')
def peak(B,R,h0,h1,h2,W):
 return F('1.000001')*W*z*(B*(h1+tau*h2)+(R+c*B)*(h0+tau*h1))/F('.999999')
a=peak(F('1.007'),F('.46'),F('.413'),F('3.465'),45,2829)
print('right upper millionths',int(a*10**6)+1)
def bothpeak(B,R):
 return peak(B,R,F('.4'),F('3.163'),32,75)
for B,R in [(F('2.7'),F('.24')),(F('1.03'),F('.004'))]:
 print('both upper millionths',int(bothpeak(B,R)*10**6)+1)
assert 2829**2>5*1600000 and 75**2>5*1100
assert a<F('2.11')
assert z*F('.894')*F('3.5')>F('.000365')
assert 50*z+39*F('.0002')<F('.014')
for peak0,r,B,R,out in [('2.11','.42','2.7','.24','.14'),('.14','.03','1.03','.004','.052')]:
 A,r,B,R=map(F,(peak0,r,B,R))
 assert A*(1+r*r)<c*r and r>F('1.007')*F('.014')
 x=A*r
 expup=sum(x**i/factorial(i) for i in range(10))+2*x**10/factorial(10)
 Z=F('1.007')*expup
 assert Z*(1+B*A*z*F('1.25'))<B
 assert B**2*A*F('.014')<R and bothpeak(B,R)<F(out)
q=10*z+F('.005')*(F('.052')+c*F('.014'))
mass=(F('.895')*F('3.5')*(F('.052')/c+q/F('3.5'))+F('.000365'))**2
risk=1/(100000*mass*F('.64')/(1-F('.28')**2)+(F(22,7)/F('.35'))**2)
print('q upper, mass upper, risk lower billionths',int(q*10**9)+1,int(mass*10**9)+1,int(risk*10**9))
