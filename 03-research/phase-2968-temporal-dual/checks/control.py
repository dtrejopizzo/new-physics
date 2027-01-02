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
def exp_hi(x):
 return sum(x**i/fac(i) for i in range(50))+x**50/fac(50)/(1-x/51)
p,S,t=F(5),F(26),F('.15')
w=6*(1-t)
upper=F('.965')
assert count(w,int(upper*D)-err)==3
action=p*p*(1-4*p/(3*S))
prefix=S*S*t**3/3
assert S*t<p and 2*p<S and action>F('17.5')
assert exp_hi(prefix)*(1-F(a,D))<1-upper
print('joint capacity',action,'prefix action ceiling',prefix)
print('uniform intensity ceiling ppm',int((1-(1-upper)/exp_hi(prefix))*10**6)+1)
