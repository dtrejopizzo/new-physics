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
    def search(eps):
        p=1-eps
        grid=[]
        for j in range(240,381,10):
            z=F(j,100)
            if 3*eps*z*z>p*(4-z)**2:continue
            W=p+3*eps*z/(4-z)
            grid.append((z,W))
        for n in range(15,151):
            factors=grid
            for h in range(n,14,-1):
                short=lower(n,h,90)
                if short>=F(1,1000):continue
                for t in range(1,h//2):
                    u=2*(short+lower(h,h-t,99))
                    if u>=F(1,500):continue
                    r=h-t
                    risk,z=min((comb(h,t)**2*W**(2*n-2*r)/min((z/W)**r,comb(2*r,r)),z) for z,W in factors)
                    if risk<=v:return n,h,t,risk,u,z
                    break
        raise AssertionError
    for eps in [F(1,1000),F(1,100),F(1,50)]:
        n,h,t,risk,u,z=search(eps)
        print('epsilon,tilt,size,quota,tolerance',eps,z,n,h,t)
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

# Unambiguous filtering on 100 independent states versus one forced guess
assert F(99,100)<1 and 3*F(1,100)<F(18,100)**2
assert 1-F(74,75)**100>F(7,10)>(1+F(18,100))**2/4
# Exact tilted product comparison at epsilon=1/100 and z=3
p=F(99,100)
z=3
W=p+F(9,100)
abstain=p-F(27,100)
assert (W-abstain)/W==F(1,3)
mode=F(comb(99,33)*2**66,3**99)
assert mode>=F(1,100)
print('99 sites, 33 required, product to dual ratio ppm floor',int(mode*10**6))
