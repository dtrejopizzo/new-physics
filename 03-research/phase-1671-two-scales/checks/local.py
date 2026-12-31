from fractions import Fraction as F
from math import factorial
H=F(3,5)
R=F(9,100)
def sin_bounds(x):
 s=sum((-1)**i*x**(2*i+1)/factorial(2*i+1) for i in range(8))
 return s,s+x**17/factorial(17)
def limits(k,a):
 z=a/(k*H*R)
 c=1-H*z*z/2
 l=k*R*(H*z-z**3/6)*(1-(H*z*R/c)**2/3)
 h=k*R*H*z/c
 assert 0<l<a<h
 return l,h,1-k*(1-c),z
coarse=limits(20000,F(8,5))
fine=limits(30000,F(11,5))
def response(u,v,angle,arr):
 l,h,am,z=arr
 L=l*u+angle
 U=h*v+angle
 lo,hi=sin_bounds((L+U)/2)
 lo-=(U-L)/2
 hi+=(U-L)/2
 return max(-1,min(lo,am*lo)),min(1,max(hi,am*hi))
def check(g):
 peak=0
 for i in range(500):
  l=F(i,500)
  u=l+F(1,500)
  D=response(l,u,0,coarse)
  costs=[]
  for s in (-1,1):
   E=response(l,u,-s*F(63,100),fine)
   costs.append(max((x-s*F(40,100))**2+F(33,100)**2-2*(x-s*F(40,100))*F(33,100)*v for x in (l,min(1,u/g)) for v in E))
  peak=max(peak,max(((1-w)*costs[0]+(1+w)*costs[1])/2 for w in D))
 h=H-max(coarse[3],fine[3])**2/2
 mid=(1+g)/2
 y=((1-g)/(1+g))**2+1/(50000*R**2*h**2*mid**2)
 total=peak+y
 assert total<F(6,35)
 print(g,*[-(-a*10**6//1) for a in (peak,y,total,total*R**2)],int((1-total/F(6,35))*10**6))
for g in [1,F(19,20),F(9,10),F(17,20)]:check(F(g))
from math import isqrt
z=F(1,10)
c=1-H*z*z/2
D=100*(H*z-z**3/6)*c**99*(1-(99*H*z*R/c)**2/2)
g=F(17,20)
mid=(1+g)/2
A=(1/(500*D**2)+1/(50000*(H-z*z/2)**2))/mid**2
B=2*R**2*((1-g)/(1+g))**2
def up(x):return F(isqrt(int(x*10**24))+1,10**12)
U=(up(A)+up(B))**2
print('short',int(D*1000),-(-U*10**9//1),R**2/48)
assert U>R**2/48
