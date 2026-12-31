from fractions import Fraction as F
A,B=F(65,66),F(67,840)
al,au=F(152,1000),F(157,1000)
bl,bu=B*(F(1,3)-F(48,5000))*7/44,B*50/(3*314)
c2=A*B*(1-F(64,1000)*3/5)**2/(3*F(22,7))**2
m,n=20000,79999
N=m+n
s,S=al+bl,au+bu
v=F(11*89,10000)/m+F(1,10000)*N*N/(m*n*(N-1))
D=F(1958,10000)+F(82,100)**2*F(11,10)*S
upper=D/(4*n*F(78,100)**2*c2)+4*F(4,10)**2*v/F(78,100)**2
L,U=F(28,1000),F(3,100)
assert L**2<c2
h=F(2,5)
g=F(4,5)
for j in range(11,18):
 k=F(j,1000)
 assert k*h<F(1,100)
 # H=H0+R theta^2+4k^2 c^2 theta^4
 Rlo=-k*k*(1-2*s)+2*k*L-g*g*U*U-4*k*k*au*bu
 Rhi=-k*k*(1-2*S)+2*k*U-g*g*L*L
 H0=F(1,100)+F(8,100)*s
 H1=F(1,100)+F(8,100)*S+g*g*au*bu+Rhi*h*h+4*k*k*U*U*h**4
 H0+=min(0,Rlo)*h*h
 assert Rhi>0
 Hprime=2*h*max(abs(Rlo),Rhi)+16*k*k*U*U*h**3
 Mprime=8*k*U*h
 x=g*U-k*(1-S)
 assert g*L>k*(1-s)
 p=(F(1,5)+g*s)/2-H1-x*h
 z=1-F(1,5)-g*S-4*k*U*h*h
 assert min(p,z)>0
 I=2*(x*x+(Mprime/2+Hprime)**2)/p+Hprime**2/H0+(Mprime+Hprime)**2/z
 C=k*k/(F(9,100)*F(91,100))
 lower=1/(100000*max(I,C)+(F(22,7)/h)**2)
 both=1/(100000*max(I,2*C)+(F(22,7)/h)**2)
 print(j,int(both*10**6),int(I*10**6)+1,int(C*10**6)+1,int(lower*10**6),int(lower/upper*1000))
print("upper millionths",1+int(upper*10**6))
