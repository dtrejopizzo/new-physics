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
    for K in [1,2,3,4,5,6,7,8,9,10]:
        m=L-4*n
        def risk(k):
            return F(sum(comb(n,i)*comb(m,k-i) for i in range(max(j,k-l),min(n,k)+1)),comb(n+m,k))
        v=risk(j+l)
        assert v==max(map(risk,range(n+m+1)))
        v=K*v/(1+(K-1)*v)
        G=(84*L+99)//100
        W=L//100
        assert W<=l
        u=F(sum(comb(G,i)*comb(L-G,n-i) for i in range(j+W)),comb(L,n))
        u=K*u/(1+(K-1)*u)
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
        print("ratio",K)
        print('failure ppb, wrong per trillion',int(u*10**9)+1,int(v*10**12)+1)
        print('power lower and visible upper ppm',int(power*10**6),int(ceiling*10**6)+1)
        print('physical pointers',4*L*N)
        assert (power>ceiling)==(K<=8)
