from functools import lru_cache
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
for N in (100000,):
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
    B=0
    v=F(1,10**9)
    @lru_cache(None)
    def lower(n,k,p):
        return F(sum(comb(n,i)*p**i*(100-p)**(n-i) for i in range(k)),100**n)
    def search(tau):
        for n in range(15,401):
            for h in range(n,14,-1):
                short=lower(n,h,90)
                if short>=F(1,1000):continue
                for t in range(1,h//2):
                    u=2*(short+lower(h,h-t,99))
                    if u>=F(1,500):continue
                    r=h-t
                    risk=4*tau*comb(h,t)**2*max(tau**r,F(1,comb(2*r,r)))
                    if risk<=v:return n,h,t,risk,u
                    break
        raise AssertionError
    for q in [F(3,10),F(11,20),F(3,5)]:
        beta=(1-q)/3
        tau=q/(1-(q-beta)/10)
        n,h,t,risk,u=search(tau)
        print('q,upper,size,quota,tolerance',q,tau,n,h,t)
        print('risk per trillion upper',int(risk*10**12)+1,'failure upper ppm',int(u*10**6)+1)
        L=5*n
        U,V=u+F(1,100),v
        over=F(0)
        alpha=a-4*N*v-tv
        assert f*f<alpha<a
        s=R*g*c*exp_bounds(c)[0]*(1-2*u)
        other=power_bound(1-s,N-B-1,True)
        exception=B*c*other+C*(2*b+g*(R*2*u+f*(2*u+2*U)))*other
        wrong=N*(4*v+2*V)*other
        attenuation=(1-alpha/f)*other
        multi=N*c*c/2
        tail=C*C/F(2*comb(N//4,2))
        assert 1-c-2*u-2*U>F(3,4) and B<=N//100
        base=(1-alpha)*exp_bounds(F(5,8))[1]**8
        power=1-base-exception-wrong-attenuation-multi-tail-F(1,10**12)-over-tv
        print('power lower and visible upper ppm',int(power*10**6),int(ceiling*10**6)+1)
        print('pointer attempts, simultaneous rails',2*L*N,4*L)
        assert power>ceiling


q=F(99,100)
p=q*F(99,100)+(1-q)/300
assert 1-(1-F(19,20)*p**131/4)**3>F(1,20)+tv
print('strong memory failure retained')
for r in (33,106,166):
    for tau in (F(45,149),F(55,96),F(90,143)):
        # The maximum for each total uses an endpoint of the feasible split.
        best=max(tau**(2*r-a)/comb(a,min(a,r)) for a in range(2*r+1))
        assert best==max(tau**r,F(1,comb(2*r,r)))
print('split envelopes checked')
