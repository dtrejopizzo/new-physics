from fractions import Fraction as F
from math import comb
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
for N in (95000,100000):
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
    k=20
    def errors(j):
        dist={0:F(1)}
        for i in range(j+12):
            out={}
            for x,m in dist.items():
                for step,p in ((1,t),(-1,w),(0,1-t-w)):
                    y=x if abs(x)==100 else x+step
                    if i+1==j and abs(y)==j:y=100 if y>0 else -100
                    out[y]=out.get(y,0)+m*p
            dist=out
        assert sum(dist.values())==1
        return sum(m for x,m in dist.items() if x<j),sum(m for x,m in dist.items() if x<=-j)
    u,v=errors(8)
    U,V=errors(7)
    # A flagged pre-read erasure of each X register with probability <= .01.
    U+=F(1,100)
    avg=(2+2*R)*(8+12*(1-t**8))+2*(7+12*(1-t**7))+6*k*c
    cap=F(115)
    assert avg<cap and 2*N*(cap-avg)**2/(6*k)**2>10
    assert F(27,10)**10>20000
    over=F(1,20000)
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
    print('erased, abstain or wrong ceiling ppb',int(u*10**9)+1,int(U*10**9)+1)
    print('wrong ceiling per trillion',int(v*10**12)+1,int(V*10**12)+1)
    print('mean vote upper thousandths',int(avg*1000)+1,'physical pointer cap',2*cap*N+10000)
    print('power lower and visible upper millionths',int(power*10**6),int(ceiling*10**6)+1)
    assert power>ceiling

    def chernoff(x,y):
        return (y/x)**int(5000*x)*((1-y)/(1-x))**int(5000*(1-x))
    good=(F(99,100)**3*F(95,100))**2
    for i,j in [(82,2),(83,F(9,5))]:
        x,y=F(i,100),F(j,100)
        bad=max(chernoff(x,t),chernoff(y,w))
        miss=chernoff(x,good)+chernoff(y,F(1,100))
        if i==82: assert bad<a and (1-miss)*power>ceiling
        print(x,y,'false pass ppb',int(bad*10**9)+1,'miss ppb',int(miss*10**9)+1,'net ppm',int((1-miss)*power*10**6))
