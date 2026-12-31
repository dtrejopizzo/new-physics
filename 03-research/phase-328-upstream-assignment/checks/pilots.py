from fractions import Fraction as F
A,B=F(65,66),F(67,840)
al,au=F(152,1000),F(157,1000)
bl,bu=B*(F(1,3)-F(48,5000))*7/44,B*50/(3*314)
c2=A*B*(1-F(64,1000)*3/5)**2/(3*F(22,7))**2
G=F(78,100)
emin,emax=F(9,100),F(11,100)
low,high=F(90,100),F(97,100)
S=au+bu
gain=G*low
D=F(1958,10000)+G**2*F(11,10)*S*high
R=emax-emin+(F(82,100)*high-gain)*F(55,100)*S
pmin=emax+G*low
pmax=emin+F(82,100)*high
def risk(B,L,m):
 N=B*L
 n=N-2*m
 def gap(width):return width**2*N/(4*(N-1))*(F(1,m)+F(1,n))
 v=(pmin*(1-pmin)+emax*(1-emax))/m+2*(gap(pmax-pmin)+gap(emax-emin))
 return (D+(L-1)*R**2)/(4*n*gain**2*c2)+F(16,100)*v/gain**2
for delay in (0,1,2,3,4,5,10):
 r,L,m=min((risk(99999//(delay+L),L,m),L,m) for L in range(1,101) for m in range(1000,5001,500) if 99999//(delay+L)*L>2*m)
 print(delay,L,m,99999//(delay+L),1+int(r*10**6))
assert low<F(97,100)**3<high<F(99,100)**3
assert low<F(96,100)/F(105,100)<high
B,L,m=2083,43,1500
assert B*(5+L)+1<=100000
print('signals guards controls flush padding',B*L-2*m,5*B,2*m,1,99999-B*(L+5))
assert risk(B,L,m)<F(2451,10**6)
print('improvement per mille',int(1000*(1-risk(B,L,m)/F(3068,10**6))))
