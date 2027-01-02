from fractions import Fraction as F
from math import comb,factorial
def tail(t):
    t=F(t)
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
N=15000
p=F('.7225')
for gap in [7,8,9,10]:
    y=tail(gap)+tail(39)+tail(39-F(3,2)*gap)/F('.6')
    d=4*y
    R=(p+d)/(p-d)
    a=p-d
    inv=1/((N+1)*a)+3/((N+1)*(N+2)*a*a)
    risk=max(1-lo**2/R,hi**2*R-1)**2+4*R*(J*(1+delta)+2*q)/J**2*inv+(1-a)**20
    print(gap,'edge upper billionths',-(-10**9*y//1),'risk upper millionths',-(-10**6*risk//1))
    if gap==9:
        assert isinstance(risk,F) and y<F('.000124') and risk<F('.019897')
end=T+2049*17+6
assert end==63641 and 20*end<2*700000 and F(end**2,4*700000**2)<F('.01')
v=2*tail(F(55))*(6*2049*39+2*(3*T+F(33,7)))
assert 4*N*v<F('.000001')
for size in range(2,24):
    for k in range(4*size):
        for wrong in (0,1):
            j=k%(2*size)
            pos=min(j,2*size-1-j)
            dest=pos+(1 if (pos-k-wrong)%2==0 else -1)
            j=(k+1-2*wrong)%(2*size)
            assert min(j,2*size-1-j)==(dest if 0<=dest<size else pos)
