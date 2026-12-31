from fractions import Fraction as F
N=88000
m=1800
n=N-m
q=F(9702,10000)
a=F(17,100)
b=F(140,100)
t=F(1006,1000)
slope=F(16,10)
inter=F(-3,100)
def inv(p):
    z=1/(n*q*q*p)
    return z+3*z*z
def box(p,P,e,E,h):
    x,X=p*e,P*E
    y,Y=p*(1-E),P*(1-e)
    v=min((1-e)**2,(E-F(95,100))**2)*P**2
    r=min(2*x*(1-x),2*X*(1-X))
    R=F(1,2)+2*v
    w,W=1-a*R,1-a*r
    d=max(0,(2*y*(1-a*X)-2*a*v)/W)
    D=2*Y*(1-a*x)/w
    B=Y*Y/w
    j=2*(1-P)*((1-a)*x-Y)/W
    J=2*(1-p)*((1-a)*X-y)/w
    u,U=min((2*x-1)/w,(2*x-1)/W),max((2*X-1)/w,(2*X-1)/W)
    k,K=(3*h-F(7,10))/2,F(7,10)
    V=1-h+F(4,3)*K*(D+J/100)
    c=t+b*k*(d-2*B+j/100)
    C=t+b*(K*(D+J/100))
    c0=t+b*(K*D)
    low=c*(1-D)*F(99498,100000)
    high=c0*(1-d)
    g=1-(2*Y*X+2*v)/r
    G=1-2*y*x/R
    anglo=F(1,2)+min(u/(1-D)*F(503,1000),u*F(499,1000))
    anghi=F(1,2)+max(U/(1-D)*F(503,1000),U*F(499,1000))
    ll=slope*x+inter
    l=slope*X+inter
    varl=slope*slope*inv(F(m,n))/8
    err=max(abs(anglo-l*K*G),abs(anghi-ll*k*g*F(149,150)))/5
    L=(l*l+varl)*F(85,100)*inv(a*r)+varl*F(49,2500)
    pi=(x*x-v)/W
    assert pi>F(1,5)
    S=(1+3*h)/4
    Z=S*(1-S)*((1+3/(5000*pi))/pi-2)+F(1,4)
    m2=(1-D)**2*F(99,100)
    dot=(1-D)*F(99,100)-F(22,10000)
    extra=F(225,10000)*max(0,-t*t*m2+b*b*Z+2*b*C*max(0,F(775,1000)-S*dot))
    f=1/((n//2)*q*q*w)
    f=f+3*f*f
    var=(V*(2*C*C+1)+extra)*f/2+2*b*b*V*Z*f*f
    bias=max((1-low)**2,(high-1)**2)
    return 2*N*var+F(1,10**9)+F(45,1000)*N*(bias+high*(L+err**2))
def test(n,h):
    out=[]
    for i in range(n):
        p=F(47,100)+F(6*i,100*n)
        for j in range(n):
            e=F(95,100)+F(5*j,100*n)
            out.append((box(p,p+F(6,100*n),e,e+F(5,100*n),h),i,j))
    x,i,j=max(out)
    print(int(h*1000),int(x*10**6)+1,i,j)
    return x
def floor(r):
    x=(r/F(15,100))**2
    W=F(10,3)+F(300,179)+F(1200,969)+F(400,409)
    C=F(40,9)
    a=F(16,100)
    T=(W-C)/(F(5,3)+a)
    h=F(5,3)+a
    s=next(F(i,100) for i in range(100,0,-1) if h*x*F(i,100)**2<=a)
    def mom(k):
        return F(105,8)*sum(c*(1-s**(3+k+j))/(3+k+j) for j,c in ((0,1),(2,-2),(4,1)))
    # bound positive part by h*x*(t²-s²)
    extra=T*h*x*(mom(2)-s*s*mom(0)+x/(1-x)*(mom(4)-s*s*mom(2)))
    I=W+C*(x/3+5*x*x/(33*(1-x)))+extra
    return 18/(q*q*F(3,4)*I+42/(N*r*r))
lower=floor(F(52,1000))
print("scaled floor millionths",int(lower*10**6))
full=test(76,F(686,1000))
strong=test(76,F(700,1000))
assert full<lower
Q=10**24
def law(n,p):
    a,b=p.numerator,p.denominator-p.numerator
    k=(n+1)*a//(a+b)
    mass=[0]*(n+1)
    mass[k]=Q
    for j in range(k,0,-1):
        mass[j-1]=mass[j]*j*b//((n-j+1)*a)
    for j in range(k,n):
        mass[j+1]=mass[j]*(n-j)*a//((j+1)*b)
    D=F(max(abs(i-j) for i,j in zip([0]+mass,mass+[0]))+2*n,sum(mass))
    norm=sum(mass)
    def f(x):
        j=int(x)
        return (sum(mass[j:])-(x-j)*mass[j])/norm
    return D,f
s=F(7645,10000)
r=F(54,1000)
d=F(7,10)
e=F(775,1000)-s
A=d*(r+F(1,100))
gap=e+2*e*(e-2*A)/d
def variance(S):
    def var(p):return p*(1-p)
    p=var(S-A)/15500
    z=var(S-2*r*d)/17500
    H=F(85,100)/2960
    return z+2*(1+2*max(0,S-s)/d)**2*p+4*p*p/d**2+(2*d*d/25*H+H**2)/(4*d*d)
v=variance(F(74,100))
V=variance(F(775,1000))
from math import factorial
def expminus(x):
    assert x>0
    return 1/sum(x**j/factorial(j) for j in range(55))
K=16000
b=F(11,100)
cut=F(1232390,100)
def penalty(D,var):
    return D*(K*K*b*b*var+F(1,4))/2+F(1,10**12)
D,f=law(K,s)
E,g=law(K,s+e)
assert 2*K*(K+1)*10**12<Q
size=f(cut)+penalty(D,v)
power=g(cut-K*b*gap)-penalty(E,V)
gate=F(752,1000)
assert expminus(2*K*(gate-F(74,100))**2)<F(1,20)
power-=expminus(2*K*(s+e-gate)**2)
def miss(mu,k):
    assert mu>k
    return expminus((mu-k)**2/(2*mu))
single=q*q*F(95,100)*F(47,100)*F(53,100)
bad=miss(N*q*q*F(4465,10000)**2,K)+miss(N*q*q*F(47,100)**2,17500)
bad+=2*miss(N*single*(1-a),15500)+2*miss(n*single*a,2960)
print("side gap millionths",int(gap*10**6))
print("variance ceilings trillionths",*[int(w*10**12)+1 for w in (v,V)])
print("curvature ceilings trillionths",*[int(w*10**12)+1 for w in (D,E)])
print("size ceiling, count failure ceiling, power floor in billionths",
      int(size*10**9)+1,int(bad*10**9)+1,int((power-bad)*10**9))
print("conditional risk ceiling millionths",int(strong/(power-bad)*10**6)+1)
assert size<F(1,20) and power-bad>F(95,100)
assert strong/(power-bad)<lower and full<lower
# Relax size for a putative randomized simulator of the full record.
def ideal(n,num,den):
    a,b=3058**n,3100**n
    budget=num*4000**n
    used=power=0
    j=n
    while den*(used+a)<=budget:
        used+=a
        power+=b
        a=a*j*942//((n-j+1)*3058)
        b=b*j*900//((n-j+1)*3100)
        j-=1
    return F(den*power*a+(budget-den*used)*b,den*4000**n*a)
nu=N*q*q*F(4465,10000)**2
cap=17100
assert nu<cap
spill=expminus((cap-nu)**2/(2*cap))
for num in (500,515):
    ceiling=ideal(cap,num,10000)+spill
    print("restricted size ten-thousandths / power ceiling billionths",num,int(ceiling*10**9)+1)
    assert ceiling+F(num-500,10000)<power-bad
