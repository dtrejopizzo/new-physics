from fractions import Fraction as F
pi=F(22,7)
eta=F(99,100)
df=4*pi*pi/3
dg=(F(37,10)+pi/8)**2/(1-F(2,36))**2
assert df<F(37,10)**2 and (df+dg)/2<F(42,10)**2
x=F(21,10)
s=t=F(1)
for i in range(1,25):
    t*=x/i
    s+=t
upper=s+t*x/(25-x)
p=(1+eta*(upper-1)/(upper+1))/2
assert eta**2*p*p*F(708,1000)<F(55,100)
h=F(662607015,10**42)
kb=F(1380649,10**29)
w=h/(F(314,100)*kb*F(3,10))
rate=eta*F(2,3)/(1-eta+eta*(F(1,4)-2/(3*pi)))/w
print('score cap millionths',-(-10**6*eta**2*p*p*F(708,1000)//1))
print('W upper femtoseconds',-(-w*10**15//1))
print('peak lower per ns',rate//10**9)
assert w<F(52,10**12) and rate>260*10**9
