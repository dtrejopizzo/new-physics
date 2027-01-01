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
    L,n,j,l,B=192,30,18,2,300
    def transmission(x,y,r):
        assert 0<x<=y<=1 and 0<=r<=1
        if r*y<=x:return x*x
        return x*x*y*y*(1-r*r)/(x*x+y*y-2*x*y*r)
    x,y=F(97,100),F(99,100)
    assert transmission(x,y,1)==0 and transmission(x,x,1)==x*x
    K,B=1,0
    r=F(99,100)
    pi_hi=F(22,7)
    assert F(2**48,comb(48,24))<9
    assert (24*pi_hi/160)**48<F(1,10**15)
    assert 64*3>160 and 128*3>320
    eps=F(1,10**7)
    assert eps**2>4*F(1,10**15)
    assert F(43,10)**2>18
    assert 43*88*pi_hi+F(43**3,2)<52000
    assert r*y>x
    for eta in [F(99,100)]:
        top=transmission(x,y,r)
        q=eta*(1-eps)**2*top
        a0,a1=F(96262,100000),F(96264,100000)
        assert a0*a0<=q<=a1*a1
        assert y*y-q<=F(232,1000)**2
        assert x*x+y*y-2*x*y*r<=F(141,1000)**2
        m=L-4*n
        for h in [0,10,20,30,40,49,50,51,52,53,54,55,60,70,80]:
            d=F(h,1000)
            lo=a0*(1-d*d/2)-F(232,1000)*d
            hi=a1+F(232,1000)*d
            assert 0<lo<=hi<1
            width=2*hi*F(141,1000)*d
            assert hi**2-width>F(1,2)
            odds=1+width/((hi**2-width)*(1-hi**2))
            def risk(k):
                row=[comb(n,i)*comb(m,k-i)*odds**i for i in range(max(0,k-m),min(n,k)+1)]
                return sum(row[max(j,k-l)-max(0,k-m):])/sum(row)
            v=max(map(risk,range(n+m+1)))
            q=lo**2
            u=sum(comb(n,i)*(q*q)**i*(1-q*q)**(n-i) for i in range(j))
            print('bank erasure upper ppb',int(u*10**9)+1)
            if u>=F(1,20):
                raise AssertionError('outside proof envelope')
                continue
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
            print("drive thousandths",h,"odds upper ppm",int(odds*10**6)+1,"survival lower ppm",int(q*10**6))
            print('failure ppb, wrong per trillion',int(u*10**9)+1,int(v*10**12)+1)
            print('power lower and visible upper ppm',int(power*10**6),int(ceiling*10**6)+1)
            print('physical pointers',4*L*N)
            assert (power>ceiling)==(h<=50)
            print("bound clears comparator",power>ceiling)
from math import factorial
assert sum(F(461,100)**k/factorial(k) for k in range(20))>100
assert F(23,1000)**2*F(461,100)<F(1,20)**2
print('common gain guaranteed per thousand',23)
