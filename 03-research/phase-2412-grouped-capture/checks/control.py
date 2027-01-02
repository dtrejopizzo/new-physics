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
from math import factorial
q=F(T,10**8)
lo=(1-q)*(1-delta/2-delta**2/2)-q*L
hi=1+delta/2+q*L
bias=max(1-lo**2,hi**2-1)**2
assert 0<delta<1 and (1-delta/2-delta**2/2)**2<=1-delta
scale=10**15
c=D//2
choose={i:comb(D,i) for i in range(c-100,c+101)}
fact={i:factorial(i)*factorial(n-i) for i in range(D-200,D+201)}
den=factorial(n+1)
def evaluate(h,width):
    bins={}
    for i in range(c-width*h-width//2,c+width*h+width//2+1):
        j=(abs(i-c)+(width-1)//2)//width
        if i<c:j=-j
        bins.setdefault((j,i%2),[]).append(i)
    assert len(bins)==2*(2*h+1)
    lower=0
    for A in bins.values():
        for C in bins.values():
            num=sum(choose[i] for i in A)*sum(choose[i] for i in C)
            mass=sum(choose[i]*choose[j]*fact[i+j] for i in A for j in C)
            lower+=scale*num**2*den//(((n+1)*B)**2*mass)
    J=F(lower,scale)
    risk=4*(J*(1+delta)+2*q)/(15000*F('.85')**2*J**2)+bias
    print(len(bins)+1,width,'ppm retained',int(10**6*J/I),'risk upper millionths',-(-risk*10**6//1))
    return risk,J/I
_,ratio=evaluate(7,6)
J=ratio*I
p=F('.85')**2
N=15000
K=700000
assert 20*(T+4)<K and F((T+4)**2,4*K*K)<F('.01')
assert F(225,4)/F('1.01')>55
penalty=16*N*tail(F(55))*(3*T+F(22,7))
inv=1/((N+1)*p)+3/((N+1)*(N+2)*p*p)
v=4*(J*(1+delta)+2*q)/J**2
assert (1-p)**20<F(1,10**10)
risk=bias+v*inv+penalty+F(1,10**10)
assert risk<F('.020') and bias+v/10800<F('.020')
assert 1025-91==934 and T+38==28840
print('flag-normalized risk upper millionths',-(-risk*10**6//1))
print('aperture risk penalty upper trillionths',-(-penalty*10**12//1))
