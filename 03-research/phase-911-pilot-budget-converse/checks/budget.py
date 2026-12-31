from fractions import Fraction as F
from math import factorial
def atan(d,n):
    return sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n))
lo,hi=F(314159,100000),F(314160,100000)
assert lo < 16*atan(5,8)-4*atan(239,9)
assert hi > 16*atan(5,9)-4*atan(239,8)
def cos(x,n):
    return sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(n))
upper=F(54,100)*cos(lo/19,5)*cos(lo/7,5)
c=cos(hi/21,4)
d_upper=(hi/21)**2/(21*c)
lower=F(4,5)*F(899,1000)*cos(hi/7,4)*(3*c-d_upper)/4
assert upper<F(48,100)<lower
m=F(532,1000)
assert lower/cos(hi/7,4)>m
assert m*(1-F(8,100)**2/2)>F(53,100)
v=F(72,100)-m*m
from math import comb,isqrt
n=26
V=v/(n*F(53,100)**2)
U=(4*n*v+3*n*(n-1)*v*v)/(n*F(53,100))**4
sigma=F(15,100000)
def exp_lower(x):
    return sum(x**j/factorial(j) for j in range(41))
tail=4/exp_lower(F(1,1000)**2/(2*sigma**2))
d=V/2+3*U/2+F(2501+n,2)*sigma*V+sigma**2*sum(i*i for i in range(n+1,2501))/(2*(2500-n))+tail
assert 2*(2500*3*10**6)**2 < exp_lower(F(2*8500**2,121*2500))
score=F(2500-n,2500)*(m-F(54,100)*d)-F(1,10**6)
print('paid pilots',40*n,'lower millionths',score*10**6//1)
assert score>F(48,100)
S=10**7
# fractional time bins: each bin contains at most ceil(N/B) attempts
B=200
def envelope(k,u,w):
    if k==0: return 0
    # sigma times elapsed bin width = 15/B
    x=min(w,u+1)
    a=5*k*(15*x)**2+4*B**2
    b=(15*(2*w-x))**2
    if a>5*k*b: a,b=5*k,1
    return isqrt(S*S*a//(a+b))+1
dp=[0]*B
for j in range(1,11):
    weights=[comb(j,k)*18**k*7**(j-k) for k in range(j+1)]
    nxt=[0]*B
    best=0
    for u in range(B):
        val=dp[u]
        for w in range(u,B):
            nxt[w]=max(nxt[w],val)
            val+=sum(weights[k]*envelope(k,u,w) for k in range(1,j+1))//25**j+1
        best=max(best,val)
    dp=nxt
    bound=F(54*best,100*B*S)
    print(j,'pilot upper millionths',-((-bound*10**6)//1))
    if bound>=F(48,100):break
assert j==6
