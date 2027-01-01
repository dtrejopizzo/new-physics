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
    def quota(n,h,r,m,eta):
        A,D=eta.numerator,eta.denominator
        return sum(comb(n,i)*A**i*(D-A)**(n-i)*
                   (bin_tail(h-i,F(1,m+1))[r-i] if i<r else 1)
                   for i in range(n+1))/D**n
    for m,n,h,r in [(2,64,36,31),(3,62,29,24),(3,60,28,23)]:
        print('controls,rows,quota,agreement',m,n,h,r)
        base=bin_tail(h,F(1,m+1))[r]
        assert quota(n,h,r,m,F(0))==base and quota(n,h,r,m,F(1))==1
        for name,func in [
            ('complete amplitude',lambda x:base*(1+4*x)**(2*(n+1))),
            ('local number intensity',lambda x:base*(1+16*x)**(n+1)),
            ('basis intensity',lambda x:base*(1+4*x)**(n+1)),
            ('anchor intensity',lambda x:quota(n,h,r,m,x))]:
            lo,hi=0,10**9
            while hi-lo>1:
                mid=(lo+hi)//2
                if func(F(mid,10**9))<=v:lo=mid
                else:hi=mid
            assert func(F(lo,10**9))<=v<func(F(hi,10**9))
            print(name,'boundary ppb',lo,hi)
        u=1-bin_tail(n,F(9,10)**(m+1))[h]*bin_tail(h,F(99,100)**(m+1))[r]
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
def clock(t):
    y=sum(t**j/factorial(j) for j in range(40))
    return y,y+t**40/factorial(40)/(1-t/41)
beta=F(1,100)
for j in range(5000,5200):
    if beta+(1-beta)/clock(F(j,1000))[0]<=F(16088172,10**9):break
assert beta+(1-beta)/clock(F(j-1,1000))[1]>F(16088173,10**9)
assert beta+(1-beta)/clock(F(j,1000))[0]<=F(16088172,10**9)
print('three-control guard bracket at one percent bath collection in thousandths',j-1,j)
eta=F(1,100)
risk=quota(62,29,24,3,eta)
naive=bin_tail(29,eta+(1-eta)/4)[24]
assert naive<risk<v
print('one percent survival, selective and preselected risk upper per quadrillion',int(risk*10**15)+1,int(naive*10**15)+1)
