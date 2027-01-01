from fractions import Fraction as F
from math import comb, factorial
a=F(1,20)
R=1-a

C=5
b=F(1,100)
def exp_bounds(x):
    assert 0<=x<1
    total=term=F(1)
    for j in range(1,7):
        term*=-x/j
        total+=term
    return total-term,total
Q=10**22
def power_bound(x,n,up):
    v=(x.numerator*Q+(x.denominator-1 if up else 0))//x.denominator
    y=Q
    while n:
        if n%2:y=(y*v+(Q-1 if up else 0))//Q
        n//=2
        v=(v*v+(Q-1 if up else 0))//Q
    return F(y,Q)
from math import isqrt
for N in (93720,94980):
    print("signal pairs",N)
    c=F(C,N)
    f=1-R
    g=1-2*b
    def moment(j,up):
        w=R*exp_bounds(j*c)[int(up)]+f*exp_bounds(j*b*c)[int(up)]
        return power_bound(w,N,up)
    mu=moment(1,False)
    variance=moment(2,True)-mu**2
    cov=F(isqrt(int(variance*a*(1-a)*Q**2))+1,Q)
    ceiling=1-(1-a)*mu+cov
    tv=F(11,5000000000)
    t=F(79,100)
    w=F(3,100)
    def mass(n,t,w):
        dist={0:F(1)}
        for _ in range(n):
            out={}
            for x,m in dist.items():
                for step,p in ((1,t),(-1,w),(0,1-t-w)):
                    out[x+step]=out.get(x+step,0)+m*p
            dist=out
        assert sum(dist.values())==1
        return dist
    def bound(dist,k):
        return sum(m for x,m in dist.items() if x<=k)
    good=(F(99,100)**3*F(95,100))**2
    train=bound(mass(20,F(3,4),F(1,50)),0)
    over=F(0)
    for n in range(8,17):
        dist=mass(n,t,w)
        for j in range(1,n+1):
            ratio=F(64**n,comb(64,n)*factorial(n))
            u=ratio*bound(dist,j-1)
            v=ratio*bound(dist,-j)
            U,V=u+F(1,100),v
            if u>F(1,20) or 4*N*v>=a-f*f-tv:continue
            alpha=a-4*N*v-tv
            assert f*f<alpha<a
            s=R*g*c*exp_bounds(c)[0]*(1-2*u)
            other=power_bound(1-s,N-1,True)
            exception=C*(2*b+g*(R*2*u+f*(2*u+2*U)))*other
            wrong=N*(4*v+2*V)*other
            attenuation=(1-alpha/f)*other
            multi=N*c*c/2
            tail=C*C/F(2*comb(N//4,2))
            assert 1-c-2*u-2*U>F(3,4)
            base=(1-alpha)*exp_bounds(F(5,8))[1]**8
            power=1-base-exception-wrong-attenuation-multi-tail-F(1,10**12)-over-tv
            if power>ceiling:
                print('certified before qualification',n,j,int(power*10**6))
            if n==16 and j==5:
                selected=power
                print('failure ppb and wrong per trillion',int(u*10**9)+1,int(v*10**12)+1)
    def tail(x,y):
        return (y/x)**int(5000*x)*((1-y)/(1-x))**int(5000*(1-x))
    x,y=F(82,100),F(2,100)
    false=max(tail(x,t),tail(y,w))
    miss=tail(x,good)+tail(y,F(1,100))+64*train
    net=(1-miss)*selected
    assert false<a and net>ceiling
    print('qualification false pass and total miss upper ppb',int(false*10**9)+1,int(miss*10**9)+1)
    print('net lower and visible upper ppm',int(net*10**6),int(ceiling*10**6)+1)
    print('pointers',2*(6*16*N+5000+64*20))
