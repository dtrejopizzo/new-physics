from fractions import Fraction as F
from math import factorial,isqrt
J=F(1324273973,1536000000)
H=F(3,5)
e=sum(F(1,factorial(i)) for i in range(15))
def up(x):
 return F(isqrt(int(x*10**24))+1,10**12)
T=F(1,100)
a=1-F(106,25)*T*T
lo=F(999,1000)
rows=[]
for p,n,h in [(4,8,8),(10,F(68,25),F(28,5)),(2,F(212,25),F(28,5))]:
 # p nominal weight, n leading numerator of 1-a, h of b
 l=p-8*T*T
 u=p+8*T*T
 rows.append((l,u,h*lo/u,h/l,n*lo*(1+a)/u,2*n/l))
L=a*sum(l*b for l,u,b,B,d,D in rows)/sum(u*D for l,u,b,B,d,D in rows)
U=sum(u*B for l,u,b,B,d,D in rows)/(a*sum(l*d for l,u,b,B,d,D in rows))
V=sum(u*max(abs(b-U*D),abs(B-L*d))**2 for l,u,b,B,d,D in rows)/16
bound=H+(up(H/e)/a**2+T*up(V))**2
print('reset',-(-V*10**6//1),-(-bound*10**6//1))
w=F(43,100)
N=25000
t=F(1,N)
z2=2*w*t/H
assert z2<4*T*T
x=w+w*w*t/(1-w*t)
low=sum((-x)**j/factorial(j) for j in range(14))
y=w-w*w*t/(6*H**2)
high=sum((-y)**j/factorial(j) for j in range(15))
def derivative(r,z):
 return z-(1-z)*r-(1-z*z)*r/(1+r*r*z)**2
def root(z):
 l,u=F(0),F(1)
 for i in range(32):
  m=(l+u)/2
  if derivative(m,z)>0:l=m
  else:u=m
 return l,u
l=root(low**2)[0]
u=root(high**2)[1]
assert high**2<F(1,2)
def energy(r,z):
 return 2+2*r*z-(1-z)*r*r-(1-z*z)*r*r/(1+r*r*z)
r=F(32,100)
X=w/H*(H-z2/6)**2*low**2*energy(r,low**2)
Y=(H-z2/2)**2/(H+z2/2)
print('split',int(l*10**6),-(-u*10**6//1),int(X*10**6),int(Y*10**6),int((X+Y)*10**6))
assert X+Y>bound
