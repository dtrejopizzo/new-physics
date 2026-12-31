from fractions import Fraction as F
N=100000
blocks=100
n=N//(4*blocks)
P=F(1,4)
eta=P*F(1999,2000)
eps=F(51,1000)
v=F(999,1000)
low=v*v*(1-F(1,800))
mid=(1+low)/2
empty=(1-eta)**n
D=1/((n+1)*eta)+3/((n+1)*(n+2)*eta**2)
# 1/k <= 1/(k+1)+3/((k+1)(k+2))
A=F(29,25)
assert (F(76,1000))**2>2*eps**2 and (1+F(76,1000))**2<A
sd=F(46,10000)
assert sd**2>=2*eps**2/n
C=F(21,10)
T=1+sd**2+A*(1-low+C*sd)
var=2*T*D+2*(2-low)*D**2+C**2*sd**2
assert A<F(11,10)**2
cost=N*P/4
sea=4*N*F(12,4**48)
hi=cost*(var/(blocks*mid**2)+((1-low)/(2*mid))**2+16*blocks*empty+sea)
q=F(33,100)
a=F(4,15)
assert (q/a)**33*((1-q)/(1-a))**67>2
lo=cost*(4/(N*P*q*F(8,7)+1536)-sea)
print('upper ceil ppm',int(hi*10**6)+1,'lower floor ppm',int(lo*10**6))
assert hi<lo
