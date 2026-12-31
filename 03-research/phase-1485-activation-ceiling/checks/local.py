from fractions import Fraction as F
H=F(1,25)
C=F(199,1250)
P=F(56,625)
Q=C-P
k=(P-Q)/C
J=2*H*H/C
rho=H/P
R=C/P
t=F(1,10)
loss=t*(1-t)/(1+t)*(R-1)**2/R
cap=1+t*(R-1)-loss
assert 1<cap<1+t*(R-1)
print('flagged',1+t*(R-1),'loss',loss,'hidden',cap)
print('leading risk lower',199/cap)
a=(16*rho*H+2*rho*rho)/J
b=2*t*(1-k)/(1+k)
print('area coefficients',a,b)
print('area needed for 4 percent',F(1,25)/b,'minimum shortfall', (F(1,25)/a)**2/2)
assert cap<F(21,20)
n=100000
for width in [F(1,2),F(3,5),F(7,10)]:
    m=2*width**2*(F(1,3)-2/F(987,100))
    m4=2*width**4*(F(1,5)-4/F(987,100)+24/F(986,100)**2)+m*m/2
    def inflate(x):return 1+x*x*m+x**4*m4/(1-2*x*x*width*width)
    lower=4/(n*J*((1-t)*inflate(H/C)+t*R*inflate(rho))+F(1974,100)/width**2)
    print('width and risk lower',width,lower)
assert lower>F(1792,10**6)>F(9,10)*F(199,n)
assert 1-1/cap<F(48,1000)
print('certified finite and leading exclusions')

