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
    def bin_tail(n,p):
        a,d=p.numerator,p.denominator
        counts=[comb(n,i)*a**i*(d-a)**(n-i) for i in range(n+1)]
        for i in range(n-1,-1,-1):counts[i]+=counts[i+1]
        return [F(x,d**n) for x in counts]
    def search(m,rate):
        for n in range(20,301):
            penalty=(1+3*rate)**(n+1)
            live=bin_tail(n,F(9,10)**(m+1))
            for h in range(n,10,-1):
                if live[h]<=F(499,500):continue
                correct=bin_tail(h,F(99,100)**(m+1))
                risk=bin_tail(h,F(1,m+1))
                for r in range(h,h//2,-1):
                    if penalty*risk[r]>v:break
                    u=1-live[h]*correct[r]
                    if u<F(1,500):return n,h,r,penalty*risk[r],u
        raise AssertionError
    for m in (1,2,3):
      for rate in (F(0),F(1,100),F(1,20)):
        n,h,r,risk,u=search(m,rate)
        print('controls,cut failure,rows,quota,agreement',m,rate,n,h,r)
        print('risk per trillion upper',int(risk*10**12)+1,'failure upper ppm',int(u*10**6)+1)
        L=(4+m)*n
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


# Fixed number of failures, exact exponential reset time bounds and common event.
from math import factorial
base_risk=bin_tail(36,F(1,3))[31]
assert base_risk*4<=v<base_risk*16
def exp_enclosure(x):
    s=sum(x**j/factorial(j) for j in range(25))
    return s,s+x**25/factorial(25)/(1-x/26)
assert exp_enclosure(F(4605,1000))[1]<100<exp_enclosure(F(4606,1000))[0]
assert 1-(1-F(19,8000))**22>F(1,20)+tv
print('one fixed failed cut certified; log 100 between 4.605 and 4.606; 22-pair common failure crosses size')
