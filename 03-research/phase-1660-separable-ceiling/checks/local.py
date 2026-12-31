from fractions import Fraction as F
for i in range(1,100):
 t=F(i,100)
 u=1-t
 P=u+t*t
 d=t*t/4
 a=u+d
 even=a+d
 odd=2*d
 J=t*u+4*even*odd/P
 assert J==t/P
 H=1-u*u/(u+t*t/2)
 assert J>H and J<2*H
 if i%10==0:print(i,J,H,2*H)
U=F(3384332,10**6) # 1659, row 995 5 5 20
N=50000
R=F(17,100)
pi2=F(22,7)**2
for J in (1,F(2,3)):
 L=4/(J*(1+(F(2,3)-4/pi2)*R**2/(1-2*R**2))+2*pi2/N/R**2)
 print(J,int(L*10**6),int(U*10**6),int((1-U/L)*10**6))
