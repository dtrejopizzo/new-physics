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
    def eligible(b,c,d):
        return min(d**b,d**c,comb(b+c,b))>=10**9
    def weights(n,p):
        return [comb(n,i)*p**i*(100-p)**(n-i) for i in range(n+1)]
    def count(n,m,d,p):
        a,b=weights(n,p),weights(m,p)
        for i in range(1,len(b)):b[i]+=b[i-1]
        j=m
        total=0
        for i,x in enumerate(a):
            while j>=0 and eligible(i,j,d):j-=1
            if j<0:break
            total+=x*b[j]
        return F(total,100**(n+m))
    for d in (2,4,6,8,16):
      for pointers,p in [(1,90),(2,81)]:
        for size in range(5,401):
            designs=[(n,size-4*n) for n in range(1,(size-1)//4+1)
                     if eligible(n,size-4*n,d) and 6*count(n,size-4*n,d,p)<=F(1,1250)]
            if designs:break
        assert designs
        n,m=designs[0]
        L=4*n+m
        e=6*count(n,m,d,p)
        assert e==6*F(sum(x*y for i,x in enumerate(weights(n,p)) for j,y in enumerate(weights(m,p))
                            if not eligible(i,j,d)),100**(n+m))
        print('alphabet,pointers,block,controls,lanes',d,pointers,n,m,L,'bad upper ppb',int(e*10**9)+1)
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
        print('pointer attempts, simultaneous rails',2*L*N*pointers,d*L*pointers)
        assert power>ceiling

assert comb(35,21)>10**9>2**14
for d in (2,4,6,8,16):
    for b in range(25):
        for c in range(25):
            assert min(d**(b+c-i-j)*comb(i+j,i) for i in range(b+1) for j in range(c+1))==min(d**b,d**c,comb(b+c,b))
print("corner checks",5*25*25,"single-bank example",comb(35,21),2**14)
