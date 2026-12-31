from fractions import Fraction as F
k=F(3,4)
P=F(1,4)
N=100000
n=N//2
m=22
g=F(1499,1500)
assert (1-g)**2*n<=(1+g)**2
r=F(1,2*(m+2))
s=r/(m+3)
lo=(2-k*r/2)**2/(N*P*k*(1+2*s)+F(8*m*(m+1),m-1)+6*k+9*k*k*r/4)
assert 112**2>n*P+1
hi=2/(k*g*g)*(1/((n+1)*P)-2/((n*P+1)*112)+12/((n+1)*(n+2)*P**2))
print(lo,hi)
assert F(20912,10**8)<lo<hi<F(21010,10**8)<F(16,75000)
