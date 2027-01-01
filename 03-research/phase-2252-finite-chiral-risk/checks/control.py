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
v,V=F(89,100),F(91,100)
q=F(17,20)
a,b=F(7745,10000),F(633,1000)
d=F(32,100)
assert d/v<F(36,100)
assert 2*(1-F(93,100))<(3-F(6,10)-sqrt(F(448,100)))/2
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
    # average vector correction
    h=F(1,2)*angle(8)**2+norm(8,6)*angle(8)
    L=norm(8,3)*sqrt(F(1,3))+F(8,5)*norm(16,18)**2/3
    g0=F(697,1000)
    main=sqrt(F(1,3))*sqrt(1+F(4,n))/(n*v*v)
    rem=F(13,10)*norm(8,6)**2*norm(4)*sqrt(F(1,3))
    gainprod=b/a*(main+rem+h*angle(4))+F(8,5)*L**2*angle(4)
    # combine constant and linear gain using the third centered moment
    A=F(8,1000)
    B=V*b/a
    principal=sqrt(A*A/(n*v*v)+B*B*main**2+4*A*B/(n*n*v**3))
    residual=(principal+A*F(13,10)*norm(4,6)**2+V*(gainprod-b/a*main))/g0+angle(6)**3/6
    mu=T*q/18
    assert mu>n
    x=n*d*d
    fail=18*expneg((mu-n)**2/(2*mu))+(x/18)**9*expneg((x-18)/2)
    return residual**2,fail
def run(N,n,T):
    bias,fail=costs(n,T)
    mu=(N-T)*q/3
    upper=(1/mu+3/mu**2)/F(697,1000)**2+bias+4*(fail+expneg(mu))
    lower=1/(1+N*q*v*v*F(7,45))
    print(N,n,T,*[int(x*10**10)+1 for x in [bias,4*fail,upper]],int(lower*10**10))
    return upper<lower
print('N quota pilot bias_up pilot_fail_cost_up plus_up minus_down (risk units 1e-10)')
for params in [(100000,900,23700),(150000,1070,27840),(175000,1200,30900),(200000,1300,33360),(225000,1400,35700),(250000,1450,36900),(300000,1600,40500),(500000,2200,54600)]:
    assert params[2]%6==0
    ans=run(*params)
    if params[0]>=200000:assert ans
assert v*v*F(3,5)>F(689,1000)**2 and V*V*F(3,5)<F(705,1000)**2
assert a*a<F(3,5) and b*b>F(2,5)
t=F(36,100)
assert t*t<1-F(93,100)**2
assert t*sqrt(F(1,3))+F(8,5)*t*t/3<F(28,100)
assert b/(2*a*(a-F(28,100)))+F(52,100)/a<F(8,5)
assert 1/(2*(1-t)**2)<F(13,10) and t*t/(1-t)**2<F(1,3)
assert F(1,2)*F(17,16)/(1-t)**2<F(13,10)
