from fractions import Fraction as F
from math import isqrt,comb,factorial
def sqrt(x):
    return F(isqrt(int(x*10**30))+1,10**15)
def root(x,k):
    if k not in (2,4,8,16):
        assert 0<=x<=1
        a,b=0,10**15
        while a+1<b:
            m=(a+b)//2
            if F(m,10**15)**k>=x:b=m
            else:a=m
        return F(b,10**15)
    while k>1:
        x=sqrt(x)
        k//=2
    return x
def expneg(x):
    return 1/sum(x**j/factorial(j) for j in range(101))
q=F(17,20)
def costs(n,T):
    # absolute moment envelope by partitions without singletons
    P=[F(1),F(0)]
    for k in range(2,17):
        P.append(sum(comb(k-1,j-1)*2**(j-2)*n*P[k-j] for j in range(2,k+1)))
    def norm(k,dim=1):
        x=P[k]/(n*v)**k
        for i in range(0,k,2):
            x*=F(dim+i,1+i)
        u=root(x,k)
        assert u**k>=x
        return u
    def angle(k):
        return norm(k)+F(13,10)*norm(2*k,6)**2
    g=F(855,1000)
    bias=(F(19,1000)*angle(2)+F(874,1930)*norm(8,6)**2*angle(4))/g+angle(6)**3/6
    mu=T*q/18
    x=n*d*d
    assert mu>n and x>18
    fail=18*expneg((mu-n)**2/(2*mu))+(x/18)**9*expneg((x-18)/2)
    m=(100000-T)*q/3
    return bias**2+(1/m+3/m**2)/g**2+4*(fail+expneg(m))
v=F(89*94,10000)
d=F(3,10)
assert d/v<F(36,100)
assert 2*(1-F(93,100))<(3-F(14,10)-sqrt(F(128,100)))/2
upper=costs(900,24000)
lower=1/(1+100000*q*F(91,100)**2*F(7,45))
print('storage upper, classical lower in billionths',-(-upper*10**9//1),lower*10**9//1)
print('guaranteed reduction percent',100*(1-upper/lower)//1)
