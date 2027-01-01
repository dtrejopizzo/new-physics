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
    for k in range(2,25):
        P.append(sum(comb(k-1,j-1)*2**(j-2)*n*P[k-j] for j in range(2,k+1)))
    def norm(k,dim=1):
        x=P[k]/(n*v)**k
        for i in range(0,k,2):
            x*=F(dim+i,1+i)
        return root(x,k)
    def rho(k):return norm(2*k,6)**2/2+F(21,20)*norm(3*k,6)**3
    def angle(k):
        return norm(k)+rho(k)
    # projected frame errors
    selfh=(F(18,100)*angle(8)**2+norm(8)*angle(8))*angle(4)
    otherh=(F(1,2)*angle(4)**2+norm(4)*angle(4))*angle(2)
    hprod=(selfh+2*otherh)/3
    L=norm(8,3)*sqrt(F(1,3))+F(8,5)*norm(16,18)**2/3
    g0=F(T,1000)
    main=sqrt(F(1,3))*sqrt(1+F(4,n))/(n*v*v)
    rem=rho(4)*norm(4)*sqrt(F(1,3))
    A=g0-F(689,1000)
    B=V*b/a
    principal=sqrt(A*A/(n*v*v)+B*B*main**2+4*A*B/(n*n*v**3))
    residual=(principal+A*rho(2)+B*(rem+hprod)+V*F(8,5)*L**2*angle(4))/g0+angle(6)**3/6
    x=n*d*d
    mu=10000*q/3
    fail=9*expneg((mu-2*n)**2/(2*mu))+(x/18)**9*expneg((x-18)/2)
    m=6*n/q
    var=m*(3/q-1)
    R=100000-3*m
    inv=(1/R+3*sqrt(2*var)/R**2+27*var/(70000*R**2))*3/q+3/(70000*q/3)**2
    risk=inv/g0**2+residual**2+4*(fail+expneg(70000*q/3))
    lower=1/(1+100000*q*v*v*F(7,45))
    assert 697<=T<=720 and 0<2*n<10000*q/3
    return risk,lower,inv/g0**2,residual**2,4*fail,3*m+3*sqrt(2*var)

def ceil(x):
    return -(-x.numerator//x.denominator)
a0=F(36,100)
assert 1/(3*(1-a0))<F(522,1000)
assert (2-a0)/(2*(1-a0)**2)<F(201,100)
assert a0**2/(1-a0)**2<F(1,3)
assert F(4,27)*F(201,100)**3/(F(201,100)-F(522,1000))<F(95,100)**2
assert a0**3/(8*(1-a0)**6)<F(1,10)
assert (b+a0)/2<F(1,2)
assert v*v*F(3,5)>F(689,1000)**2 and V*V*F(3,5)<F(705,1000)**2
assert a*a<F(3,5) and b*b>F(2,5)
assert a0*sqrt(F(1,3))+F(8,5)*a0*a0/3<F(28,100)
assert b/(2*a*(a-F(28,100)))+F(52,100)/a<F(8,5)
print('quota gain_milli upper lower variance bias pilot_failure_cost (risk units 1e-12) mean_pilot_cap')
for n,g in [(840,697),(840,703),(800,703),(880,706)]:
    U,L,var,bias,fail,time=costs(n,g)
    print(n,g,ceil(U*10**12),int(L*10**12),ceil(var*10**12),ceil(bias*10**12),ceil(fail*10**12),ceil(time))
U,L,*_=costs(840,703)
assert U<L
print('relative minimax saving floor ppm',int((1-U/L)*10**6))
