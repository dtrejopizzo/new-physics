from fractions import Fraction as F
from math import factorial
eta=F('.9')
gap=1-eta
moment=4*2*(F(1,3)+F(1,5))*2
assert moment<9
D2=eta*144*(88**2+F(144**2,12)+9)/F('6.28')
assert D2<200000
assert 4*200000/gap<15**6
assert 200000/gap<1415**2
assert 2*1415<3000
assert sum(F(7,3)**n/factorial(n) for n in range(10))>10
theta=F(1,1000)
assert 56+theta**2*200000/gap<=58
assert 15+theta*3000<=18
err=F(1,10000)
assert F(3,2)*F(1,15000)<=err
tau=F(64,10**6)
assert F('.00759')**2>=eta*tau
t=(F('.00759')+7*err)**2
assert 7**2>48
D=F('.801')
C=D*F(15,4)/F('.19996')+3*D**2+D**3
delta=F(4,7*4**7)
assert F('1.415')**2>2
eps=F('.000048')+2*delta+F('1.415')*C/32**3+F('.0001415')+(t+2*err)/eta
W=F(40,31)
mu=F('.187')
beta=F('.18')
bias=F(5,4)*(F(3,32768)+W*eps)
V=F(25,16)*W**2*(eta+2*err+3*t+t*t)/eta**2
risk=4*(V/((1-beta)*mu**2*50001)+bias**2/(beta*(2-beta)*mu**2))
assert risk<F('.01')
print("ceilings in ppm: background, error, joint MSE")
print(*[-(-v*10**6//1) for v in (t,eps,risk)])
