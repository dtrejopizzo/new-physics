from fractions import Fraction as F
P=F(1,4)
k=F(3,4)
N=100000
n=N//2
g=F(1499,1500)
m=23
D=1-F(999,1000)**2
r=F(1,2*(m+2))
s=r/(m+3)
lo=(2-k*r/2)**2/(N*P*k*(1-2*D/3+41*s/24+5*D*r+5*D*D)+F(8*m*(m+1),m-1)+6*k+9*k*k*r/4)
assert (1-g)**2*n<=(1+g)**2 and 112**2>n*P+1
hi=2/(k*g*g)*(1/((n+1)*P)-2/((n*P+1)*112)+12/((n+1)*(n+2)*P**2))
assert F(20940,10**8)<lo<hi<F(21001,10**8)
assert hi/lo-1<F(288,100000)
for i in range(101):
    q=F(i,100)
    assert q*q+2*q*(1-q)==1-(1-q)**2
    assert 4*q-4*q*(1-q)/k==F(16,3)*q*(q-F(1,4))
print('oracle lower',lo,'unknown upper',hi,'relative upper',hi/lo-1)
