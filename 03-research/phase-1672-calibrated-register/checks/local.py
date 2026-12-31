from fractions import Fraction as F
R=F(9,100)
g=F(17,20)
H=F(3,5)
pi=F(22,7)
assert 4*(2*R/4)**3/(24*R)==R**2/48
def risk(d,k):
 n=50000-k
 a=14
 z=pi/(d+1)
 m4=z**4+4*z*z/(d+1)
 var=z*z+m4
 h=F((d-1)*a,2*n)/H
 A=1/(H*n)+var/a**2
 B=((H+2*h*h)/n+4*h**4*R*R)/(H-2*h*h)**2
 C=2*R**2*(1/H-g*g)/k
 # 1.82+1.3 < pi
 tail=m4/(2*(F(13,10)**2/2-F(13,10)**4/24))**2+2/(F(27,10)**int(n*(H*F(4,100))**2/2))
 return (A+B+C)/g**2+4*R**2*tail
for d in [32,64,128,256]:
 for k in [2000,4000,6000]:
  u=risk(d,k)
  print(d,k,-(-u*10**9//1),int((1-u/(R**2/48))*10**6))
  if d==128 and k==4000:assert u<R**2/48
