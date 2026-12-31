from fractions import Fraction as F
from math import factorial,isqrt
J=F(1324273973,1536000000)
H=F(3,5)
e=sum(F(1,factorial(i)) for i in range(15))
def up(x):
 return F(isqrt(int(x*10**24))+1,10**12)
for j in [0,5,10,11,12,15,20]:
 t=F(j,1000)
 a=1-F(106,25)*t*t
 D=1-a*a
 W=H/(a*a)
 U=H+(up(W/(e*a*a))+up(D*(1+W)))**2
 print(j,-(-U*10**6//1),int((J-U)*10**6))
 if j==10:assert U<J
