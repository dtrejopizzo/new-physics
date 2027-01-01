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
    B=500
    v=F(1,10**9)
    def mass(k,p):
        return [comb(k,i)*p**i*(1-p)**(k-i) for i in range(k+1)]
    def fail(n,m,p):
        a,b=mass(n,p),mass(m,p)
        return sum(x*y for i,x in enumerate(a) for j,y in enumerate(b) if comb(i+j,i)<10**9)
    def count(n,m):
        # Common denominator 100**(n+m). Count failed live splits.
        a=[comb(n,i)*81**i*19**(n-i) for i in range(n+1)]
        b=[comb(m,i)*81**i*19**(m-i) for i in range(m+1)]
        for i in range(1,len(b)):b[i]+=b[i-1]
        j=m
        total=0
        for i,x in enumerate(a):
            while j>=0 and comb(i+j,i)>=10**9:j-=1
            if j<0:break
            total+=x*b[j]
        return F(total,100**(n+m))
    designs=[]
    for size in range(5,193):
        designs=[(n,size-4*n) for n in range(1,(size-1)//4+1)
                 if 6*count(n,size-4*n)<=F(1,1250)]
        if designs:break
    print('first passing designs',designs)
    assert designs
    for n,m in [(30,72),*designs]:
        L=4*n+m
        e=6*fail(n,m,F(81,100))
        print(n,m,L,'bad upper ppb',int(e*10**9)+1)
        assert e==6*count(n,m) and e<=F(1,1250)
        u=F(0)
        U,V=F(1,100),v
        assert 3*N*e/B<F(1,2)
        over=F(1,2**B)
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
        print('pointers and occupation checks',4*L*N)
        assert power>ceiling
