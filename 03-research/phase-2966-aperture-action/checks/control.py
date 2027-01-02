from fractions import Fraction as F
from math import factorial as fac,comb
def atan(x):
 return sum((-1)**i*F(1,(2*i+1)*x**(2*i+1)) for i in range(20))
pi=F(314159265358979323846,10**20)
assert abs(16*atan(5)-4*atan(239)-pi)+F(20,5**41)<F(1,10**19)
v=F(1,64)
def margin(u,h=1):
 return 2*v*u*(1+h)/2-v-(F('.99')-v+F('.005')*(1-u/2))*(1-u*(1+h)/2)
D=10**15
a,b=0,D
while b-a>1:
 mid=(a+b)//2
 if margin(F(mid,D))>0:b=mid
 else:a=mid
assert margin(F(a,D))<0<margin(F(b,D))
print('u times 10^15 between',a,b)
N=71
assert 6*(6*pi)**(N+1)/fac(N+2)<F(1,10**10)
err=10**6
assert F(1,10**10)+F(N*N,2*10**18)+F(18,10**19)<F(err,D)
def positive(M):
 prev=1; pos=0
 for k in range(len(M)):
  p=M[k][k]
  assert p
  pos+=p*prev>0
  for i in range(k+1,len(M)):
   for j in range(i,len(M)):
    M[i][j],rem=divmod(p*M[i][j]-M[k][i]*M[k][j],prev)
    assert not rem
  prev=p
 return pos
def count(w,threshold):
 assert 0<w<=6
 C=[10**18*w*(-1)**j*(pi*w/2)**(2*j)/fac(2*j+1) for j in range((N+1)//2)]
 pos=0
 for parity in [0,1]:
  I=list(range(parity,N,2))
  G=[[F(1,i+j+1) for j in I] for i in I]
  # Gauss-Jordan inversion over the rationals
  M=[row+[F(i==j) for j in I] for i,row in zip(I,G)]
  for k in range(len(I)):
   M[k]=[v/M[k][k] for v in M[k]]
   for r in range(len(I)):
    if r!=k:
     z=M[r][k]
     M[r]=[x-z*y for x,y in zip(M[r],M[k])]
  inv=[row[len(I):] for row in M]
  scale=2**(2*N)
  H=[]
  for i,row in zip(I,inv):
   line=[]
   for j,x in zip(I,row):
    assert (scale*x).denominator==1
    coef=0 if i+j>=N else (-1)**j*round(C[(i+j)//2]*comb(i+j,i))
    line.append(scale*coef-1000*threshold*int(scale*x))
   H.append(line)
  pos+=positive(H)
 return pos
for w,x,sign,expected in [('5.9','.990',1,4),('6','.994',1,4),('6','.995',-1,3),('6','.999',1,3)]:
 k=count(F(w),int(F(x)*D)+sign*err)
 assert k==expected
 print('BT',w,'threshold',x,'shift sign',sign,'count',k)
def exp_lo(x):
 return sum(x**j/fac(j) for j in range(100))
def exp_hi(x):
 return exp_lo(x)+x**100/fac(100)/(1-x/101)
def actionratio(u,l,m):
 return (1-u/l)**(-3)/(1-u/m)
assert exp_hi(F(17))<actionratio(F(a,D),F(1),F('.995'))
assert exp_lo(F('17.5'))>actionratio(F(b,D),F('.999'),F('.994'))
u,L=F('.985'),F('.99')
assert margin(u)>0
assert exp_lo(F('21.2'))>(1-u/L)**(-4)
peak2=u*6/(L*(L-u))
assert peak2<1200 and 35**2>1200
assert (120+6*F(22,7))*35+1200*35/2<26000
print('action infimum (17,17.5); finite ramp action <21.2, rate <1200, slew <26000')
