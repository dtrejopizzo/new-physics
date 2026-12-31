from fractions import Fraction as F
lam=F(197,200)
inv=F(85,10)
assert inv**2*(1-lam-F(1,1000))>1
assert 12*inv**2<30**2
assert 12*(192+32)**2<780**2
assert inv*780+F(30**3,2)+F(30,2000)<21000
assert 30+F(21000,1000)<=51
assert 1+F(3,4)+F(9,32)>2
assert F(4*999,80000)<F(1,20)
assert 1-F(3,2000)==F(1997,2000)
assert 1-F(2,2000)==F(999,1000)
N=100000
blocks=100
n=N//(4*blocks)
P=F(1,4)
eta=P*lam**2*F(1997,2000)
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
sea=4*N*(F(12,4**48)+F(6,2**64))
hi=cost*(var/(blocks*mid**2)+((1-low)/(2*mid))**2+16*blocks*empty+sea)
q=F(33,100)
a=F(4,15)
assert (q/a)**33*((1-q)/(1-a))**67>2
lo=cost*(4/(N*P*q*F(8,7)+1536)-sea)
print('upper ceil ppm',int(hi*10**6)+1,'lower floor ppm',int(lo*10**6))
assert hi<lo
