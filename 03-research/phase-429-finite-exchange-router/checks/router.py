from fractions import Fraction as F
# Characteristic polynomial of the path adjacency matrix for seven taps.
p,q=[1],[0,1]
for k in range(2,8):
    t=[0]+q
    for i,x in enumerate(p):
        t[i]-=x
    p,q=q,t
assert q==[0,-4,0,10,0,-6,0,1]
# 4 cos^2(pi/8)=2+sqrt(2).
lo=F(1414213,10**6)
assert lo**2<2
B=8/(2+lo)
beta=F(4,9)
pi=F(22,7)
n=30000
tau=F(1,100)
bad=F(1,1000)
phase=F(1,10)
delay=F(1,10000)
tv=2*pi*F(5,2)*delay
def risk(R):
    L=R-1-delay
    p=F(314,100)
    lost=2*(1/L+5/(p*beta*L**2))/(beta*p*p)
    mu=32000*(1-lost)
    assert mu>n and (mu-n)**2/(2*mu)>12
    bias=(tau+phase**2+2*B*(bad+tv)+(1+B)*lost)/(1-lost)
    V=96*B**2*(F(1,2)+bad+tv)/(1-lost)
    return lost,V/n+12*bias**2+2/F(27,10)**12
for R in (20,24,32,40,48,64,96,128):
    print(R,*[-(-x*10**6//1) for x in risk(R)])
assert risk(32)[1]<F(103,1000)
assert risk(64)[1]<F(50,1000)
# Fourier averages via coefficients modulo seven for cos powers.
a=[F(1)]+[F(0)]*6
for moment in (0,F(1,2),0):
    a=[(a[(i-1)%7]+a[(i+1)%7])/2 for i in range(7)]
    assert a[0]==moment
print('path polynomial and cubic Fourier moments passed')
