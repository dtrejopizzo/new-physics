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
    def lower(n,k,p):
        return F(sum(comb(n,i)*p**i*(100-p)**(n-i) for i in range(k)),100**n)
    def penalty_bound(n,r,lam):
        value=F(0)
        for s in range(2*n+1):
            den=min(4**(r-s),comb(2*r-s,r)) if s<r else 1
            value+=comb(2*n,s)*lam**s*(1-lam)**(2*n-s)/den
        return value
    def search(lam):
        for n in range(15,121):
            penalty={}
            for h in range(n,14,-1):
                short=lower(n,h,90)
                if short>F(1,100):continue
                for t in range(1,h//2):
                    r=h-t
                    if r not in penalty:penalty[r]=penalty_bound(n,r,lam)
                    risk=penalty[r]*comb(h,t)**2
                    if risk>v:break
                    u=2*(short+lower(h,h-t,99))
                    if u<F(1,500):
                        return n,h,t,risk,u
        raise AssertionError
    for lam in [F(0),F(1,50),F(1,20)]:
        n,h,t,risk,u=search(lam)
        print('access',lam,'size,quota,tolerance',n,h,t)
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

# Exhaust the split bound at the three chosen retained counts.
for r in (29,32,46):
    for s in range(r+1):
        den=min(4**(r-s),comb(2*r-s,r))
        assert den==min(4**max(0,2*r-i-j-s)*comb(i+j,i)
                        for i in range(r+1) for j in range(r+1))
assert F(1,1)-(1-F(19,1000))**3>F(1,20)
print('split minima and three-pair common-disclosure counterexample OK')
