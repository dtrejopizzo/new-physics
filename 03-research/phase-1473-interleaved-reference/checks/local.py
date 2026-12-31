from fractions import Fraction as F
N=100000
m=4500
s=N-m
v=F(88,100)
assert F(9,10)*(1-F(28,100)**2/4)>=v
# Population variance bound uses 0 <= visibility <= 1
inflation=F(N*N,s*(N-1))-1+F(m*m,s*(N-1))
cal=(1-v*v+F(1,100)+inflation*v*(1-v))/m
assert cal<F(74,10000)**2
bias=F(5,1000)
risk=(F(112,s)+(F(74,10000)+bias)**2)/v**2
parity=F(7324,3*s)
assert parity<F(16,100)**2
H=F(1,25)
C=F(199,1250)
assert 2*(F(1,3)-F(2,10))<F(52,100)**2
lower=4/(N*2*H**2/C*(1+H*F(26,100)/(C-H*F(3,4)))+80)
assert lower>F(177,100000)>F(172,100000)>risk
print('reference centered MSE bound',cal)
print('disk upper',risk,'passive lower',lower)
print('parity MSE upper',parity)
assert F(1,400)>F(199,N)

