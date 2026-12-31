from fractions import Fraction as F
J=F(1324273973,1536000000)
assert F(3,5)*(1+F(3,4)**3)<J
for k,i in [(10,33),(20,25),(25,23),(40,19),(50,17),(100,12),(200,9)]:
 u=F(i,1000)
 c,s=(1-u*u)/(1+u*u),2*u/(1+u*u)
 C,S=[F(1)],[F(0)]
 for _ in range(10):
  x,y=C[-1],S[-1]
  C.append(c*x-s*y)
  S.append(s*x+c*y)
 def response(l):
  a=(3*C[5*l]+5*C[3*l])/8
  b=3*(S[5*l]+S[3*l])/8
  return a**k,k*b*a**(k-1)
 a,X=response(1)
 b,Z=response(2)
 h=F(3,10)+C[10]/8+C[8]/5-C[2]/40
 Y=h*h/(F(3,5)+F(36,625)*S[3]**2)
 r=-F(3,10)
 for ppm in (0,500,1000,2000,5000):
  p=(1-F(ppm,10**6))**(k-1)
  V=(3-p*b)/4+r*p*a+r*r/2
  Q=p*p*(X+r*Z/2)**2/(k*V)
  I=Q+Y
  print(k,i,ppm,int(Q*10**6),int(Y*10**6),int(I*10**6),int((1-J/I)*10**6))
  if k==50 and ppm==1000:assert I>J
