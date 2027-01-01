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
    def search(m,factor):
        for n in range(20,301):
            penalty=factor**(n+1)
            live=bin_tail(n,F(9,10)**(m+1))
            for h in range(n,10,-1):
                if live[h]<=F(499,500):continue
                correct=bin_tail(h,F(99,100)**(m+1))
                risk=bin_tail(h,F(1,m+1))
                for r in range(h,h//2,-1):
                    if penalty*risk[r]>v:break
                    u=1-live[h]*correct[r]
                    if u<F(1,500):return n,h,r,penalty*risk[r],u
        return None
    m=2
    for root in (F(1,250),F(1,100),F(1,40),F(1,20),F(1,10)):
        factor=(1+4*root)**2
        result=search(m,factor)
        if result is None:
            print("no design through 300 rows at",root**2)
            continue
        n,h,r,risk,u=result
        print('accessible probability,factor,rows,quota,agreement',root**2,factor,n,h,r)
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



from math import factorial
risk=bin_tail(36,F(1,3))[31]
def fits(j):
    return risk*(1+4*F(j,10**7))**130<=v
lo,hi=0,10**7
while hi-lo>1:
    mid=(lo+hi)//2
    if fits(mid):lo=mid
    else:hi=mid
assert fits(lo) and not fits(hi)
print('64-row amplitude boundary in 1e-7',lo,hi)
beta=F(1,100000)
def exp_bounds_clock(t):
    y=sum(t**j/factorial(j) for j in range(65))
    return y,y+t**65/factorial(65)/(1-t/66)
for j in range(10000,16000):
    if beta+(1-beta)/exp_bounds_clock(F(j,1000))[0] <= F(lo,10**7)**2:
        break
assert beta+(1-beta)/exp_bounds_clock(F(j-1,1000))[1]>F(hi,10**7)**2
print('guard bracket in thousandths',j-1,j)
assert beta+(1-beta)/exp_bounds_clock(F(j,1000))[0]<=F(lo,10**7)**2
assert F(47390,10**7)**2>F(2245,10**8)
assert F(47391,10**7)**2<F(2246,10**8)
# The same residual survival, two different bath collections.
assert (1+4*F(1,250))**2<25
assert (1+4)**2==25
print('isolation floor bracket 22.45 to 22.46 ppm')
