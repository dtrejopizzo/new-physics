from fractions import Fraction as F
from math import comb,factorial
def tail(t):
    assert t>0
    return 1/sum(t**j/factorial(j) for j in range(75))
D=1024
n=2*D
B=comb(n,D)
I=F(comb(2*n,n),(n+1)*B**2)
L=F('6.1')
assert L**2>F((n+1)*B,4**D)
C=F(2**n,(n+1)*B)
assert C*C/(1-F(1,(n+1)**2))<I/10
T=28802
m,M=6250,6912
assert F('.24')*(T-2)==M and 29*T<840877
x=(F(6,D)/F('.24'))**2
a,b=2*x/(1+4*x),24*x*x
loss=[3*a/2-b,a-3*b/8,3*a/2-9*b/8,4*a-21*b/2]
count=[5,9,sum(2*j+1 for j in range(6,16,2)),sum(2*j+1 for j in range(16,n+1,2))]
assert sum(count)==sum(2*j+1 for j in range(2,n+1,2))
delta=sum(c*(tail(m*r)+tail(F((M-m)**2,2*M))) for c,r in zip(count,loss))
print('relative discrepancy upper millionths',-(-delta*10**6//1))
for power,cap in [(7,'.027'),(8,'.020')]:
    q=F(T,10**power)
    lo=(1-q)*(1-delta/2-delta**2/2)-q*L
    hi=1+delta/2+q*L
    assert 0<delta<1 and (1-delta/2-delta**2/2)**2<=1-delta
    assert lo>0
    risk=4*(I*(1+delta)+2*q)/(15000*F('.85')**2*I**2)+max(1-lo**2,hi**2-1)**2
    print(power,'risk upper millionths',-(-risk*10**6//1))
    assert risk<F(cap)
