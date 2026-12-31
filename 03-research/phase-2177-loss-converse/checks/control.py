from fractions import Fraction as F
from math import isqrt, factorial
N=40000
n=N//2
R=F(15,100)
e=F(98,100)
q=e*F(99,100)
l=F(47,100)
u=1-l
G=F(498,1000)
def root(x):
    return F(isqrt(x*10**30//1)+1,10**15)
rad=F(14,100)
def j(v,f):
    x=4*rad**2*f/v**2
    return (1+x/9+x*x/18)/v

from itertools import permutations
from functools import lru_cache
Q=10**10
prior=14/(rad**2*n)
@lru_cache(None)
def coeff(d,a):
    return int(j(d,(2*a*a+1)/3)*Q)+1
def test(M,B):
    h=[int(prior*Q)+1]*3+[0]*3
    h=[v*1600*4*441 for v in h]
    for i,(x,y) in enumerate(((1,1),(-1,-1),(1,-1),(-1,1))):
        u,v,w,t=M[i],M[i^1],B[i],B[i^1]
        for num,den,angle,weight in ((400*u+v+20*(w+t),441,19,441),(v,1,-21,361),(20*w+v,21,-1,399),(20*t+v,21,-1,399)):
            f=coeff(num/den,F(angle,21))*weight
            for k,r in enumerate((angle**2,angle**2,441,x*y*angle**2,x*angle*21,y*angle*21)):
                h[k]+=f*r
    # replace initial prior scale and multiply likelihood by q squared
    S=Q*1600*4*441*10**8
    for k in range(6):
        h[k]=h[k]*9702**2+(int(prior*Q)+1)*1600*4*441*(10**8-9702**2)*(k<3)
    a,b,c,d,e,f=h
    det=a*b*c+2*d*e*f-a*f*f-b*e*e-c*d*d
    assert det>0
    return 2*S*(a*b+a*c+b*c-d*d-e*e-f*f)*10**6//det
for slab in range(11):
    # T trace >= -1+i/20 and <= -1+(i+1)/20 except last slab
    floor=F(173,1000)
    if slab<10:
        r=1-F(slab+1,20)
        for k0 in range(1,151):
            x=F(k0,50)
            floor=max(floor,F(1,2)+x*r-root(1-4*x/3+4*x*x)/2)
    ds=[floor,max(floor,F(2,3)-floor)]
    for prefix in (F(5,3),F(8,3)):
        ds.append(max(ds[-1],prefix-sum(ds)))
    assert ds[1]==floor or sum(ds[:2])==F(2,3)
    assert sum(ds[:3])==F(5,3) and sum(ds)==F(8,3)

    t=max(F(45,1000),F(slab,20))
    total=F(8,3)+4*t/3
    third=F(5,3)+F(6,100)
    if slab<10:
        ds[3]+=F(4,3)*(F(6,10)-F(slab+1,20))
        third=max(third,total-1-F(slab+1,40))
    ms=[F(3,10),F(17,30)+F(3,100),third-F(13,15)-F(3,100),total-third]
    assert ms==sorted(ms)
    bound=min(test(M,B) for M in permutations(ms) for B in set(permutations(ds)))
    assert bound>=6616969
    print(slab,bound)
def inv(n,p):return (1+3/(n*p))/(n*p)
def upper(m,A,B):
    n=(20000-m)//2
    e=F(95,100)
    g=l/(1-u*e)
    c=(F(625,1000)*g+F(70,100))/2
    a=q*q*2*l*e*(1-l*e)
    L=(F(85,100)*inv(m,a)/c**2+((F(70,100)/c-1)/5)**2)*F(25,96)
    v0=F(35,100)+F(14,15)*2*g*(1-g)
    v1=F(35,100)
    vm=v1+F(14,15)
    top=A+B*F(7,10)*2*g*(1-g)
    bias=[]
    for i in range(100):
        x=g+i*(1-g)/100
        y=x+(1-g)/100
        lo=x*F(995,1000)*(A+B*F(61875,100000)*2*y*(1-y))
        hi=y*(A+B*F(7,10)*(2*x*(1-x)+(1-g)**2/2))
        bias.append(max((lo-1)**2,(hi-1)**2)+hi*L)
    out=[]
    for x in (l*e,u):
      for y in (l*e,u):
        p0,p1,pm=[q*q*f for f in ((1-x)*(1-y),x*y,x+y-2*x*y)]
        i,j,k=[inv(n,p) for p in (p0,p1,pm)]
        z=(F(38,100)**2*v0*i+F(41,100)**2*v1*j+F(21,100)**2*vm*k)/2
        X=(v0*i+v1*j)/2
        Z=(i+j)/4
        extra=R**2*i*(B**2/4+top*B*F(775,1000)-A**2*(2*g-1)**2/4)/2
        out.append(N*(z+top**2*X/2+extra+B**2*X*Z+R**2*(max(bias)+F(1,10**12))))
    return max(out)
U=upper(1800,F(1006,1000),F(75,100))
assert U<F(65478,10000)
print("ceiling millionths",int(U*10**6)+1)
