from fractions import Fraction as F
from math import factorial
def tail(x):
    return 1/sum(x**k/factorial(k) for k in range(95))
n=1025
for i in range(n):
    u=i if i%2==0 else 2*n-1-i
    j=i
    visits=[0]*n
    for t in range(2*n):
        k=(u+t)%(2*n)
        assert j==min(k,2*n-1-k)
        visits[j]+=1
        step=j+(1 if (j-t)%2==0 else -1)
        if 0<=step<n:
            j=step
    assert min(visits)==max(visits)==2
T,N=28802,15000
end=T+4+2049*14
assert end==57492 and end+2048==59540
assert 20*end<700000*2 and F(end**2,4*700000**2)<F('.01')
v=4098*tail(F(39))+2*tail(F(55))*(6*2049*39+2*(3*T+F(22,7)))
assert 4*N*v<F(1,10**8) and F('.019824')+4*N*v<F('.020')
assert F(744,1025)>F('.7225') and 4*N*tail(F(2*141**2,1024))<F('.000001')
print('reflection checked for all 1025 inputs, 2050 stopping times')
print('risk surcharge below 1e-8, upstream risk above .999999')
assert 19-4==15 and 28690+2*19+2==28730 and F(225,4)/F('1.01')>55
