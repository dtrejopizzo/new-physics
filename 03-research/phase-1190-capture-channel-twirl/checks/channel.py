from fractions import Fraction as F
delta=F(1,2500)
assert F(3,2)*F(1,5000)+F(1,10000)==delta
lam=F(197,200)
p=lam/2
assert F(702,1000)**2>p
assert 1-(F(702,1000)+delta)**2>F(1,2)
assert F(12,4**48)+F(6,2**64)<F(1,10**18)
noise=12*(delta+F(1,10**9))**2
r=delta*(F(1404,1000)+delta)
h=p/F(100)+r
s=(p-r)**2-h*h
surv=F(1995,2000)
eta=(1-noise)*surv*s
contrast=1-2*(h*h+noise)/eta
assert 0<contrast<1
print('success and contrast floors ppm',int(eta*10**6),int(contrast*10**6))
N=100000
blocks=100
n=N//(4*blocks)
P=F(1,4)
eps=F(51,1000)
v=contrast*F(999,1000)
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
hi=cost*(var/(blocks*mid**2)+((1-low)/(2*mid))**2+16*blocks*empty)
q=F(33,100)
a=F(4,15)
assert (q/a)**33*((1-q)/(1-a))**67>2
lo=cost*(4/(N*P*q*F(8,7)+1536)-sea)
print('upper ceil ppm',int(hi*10**6)+1,'lower floor ppm',int(lo*10**6))
assert hi<lo
pmax=(F(702,1000)+delta)**2
assert pmax**2+noise<P
print('common channel effective transmission ceiling ppm',int((pmax**2+noise)*10**6)+1)
