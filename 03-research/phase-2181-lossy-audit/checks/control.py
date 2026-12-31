from fractions import Fraction as F
from math import isqrt, factorial
Q=10**15
def root(x):
    return F(isqrt(x.numerator*Q**2//x.denominator),Q)
x=F(456,1000)
def law(p,z,h):
    assert F(47,100)<=p<=F(53,100) and F(95,100)<=x/p<=1
    r=(p-x)/(1-x)
    k=(3*h-z)/2
    assert 0<k<=z<=F(7,10)
    out=[]
    for n,w in enumerate((x*x,2*x*(1-x),(1-x)**2)):
        v=2*k*(1-2*r)**n
        out.extend(w*t/4 for t in (1+z+v,1+z-v,2-2*z))
    return out
p0,p1=F(476,1000),F(48,100)
h0,h1=F(686,1000),F(7,10)
def moments(a,b):
    assert len(a)==len(b) and sum(a)==sum(b)==1 and min(a+b)>0
    A=sum(root(i*j) for i,j in zip(a,b))
    D=max(abs(i-j)/(2*min(i,j)) for i,j in zip(a,b))
    H=(1-A)/A
    return H,D*H/3
full=moments(law(p0,F(694,1000),h0),law(p1,h1,h1))
route=moments([x,p0-x,1-p0],[x,p1-x,1-p1])
occ=moments([p0,1-p0],[p1,1-p1])
eff=moments([x/p0,1-x/p0],[x/p1,1-x/p1])
def bound(n,m=0,cal=route):
    H=n*full[0]+m*cal[0]
    M=n*full[1]+m*cal[1]
    t=H+root(2*H+M*M)+F(1,Q)
    return sum((-t)**i/factorial(i) for i in range(20))
def last(cal):
    a,b=0,1000000
    while b-a>1:
        m=(a+b)//2
        if bound(20000,m,cal)>F(1,10):a=m
        else:b=m
    assert bound(20000,a,cal)>F(1,10)>=bound(20000,b,cal)
    return a
def report(name,r):
    print(name,"total error floor / power ceiling in millionths",int(r*10**6),1050000-int(r*10**6))
report("all pairs",bound(20000))
assert bound(20000)>F(1,10)
for name,cal in (("extra pair",full),("flag",route),("occupation",occ),("efficiency",eff)):
    print(name,"last extra count excluded by bound",last(cal))
def testpower(n,h):
    # null and alternative share denominator
    A,B=1000+3*h,3100
    d=4000
    budget=d**n
    a,b=A**n,B**n
    size=power=0
    j=n
    while 20*(size+a)<=budget:
        size+=a
        power+=b
        a=a*j*(d-A)//((n-j+1)*A)
        b=b*j*(d-B)//((n-j+1)*B)
        j-=1
    return j,F(20*power*a+(budget-20*size)*b,20*budget*a)
q=F(9702,10000)
j,power=testpower(18400,686)
mu=20000*q*q
assert (mu-18400)**2/(2*(20000-mu+mu-18400))>20
assert F(27,10)**20>10**8
print("revealed occupations",j,int(power*10**6),int(power*10**6)+1)
assert power-F(1,10**8)>F(95,100)
def curve(t):
    return law(p1-F(4,1000)*t,h1-F(6,1000)*t,h1-F(14,1000)*t)
laws=[curve(F(i,3)) for i in range(4)]
def polynomial(y):
    a,b,c,d=y
    third=F(9,2)*(d-3*c+3*b-a)
    second=F(9,2)*(c-2*b+a)-third
    first=d-a-second-third
    assert all(a+first*t+second*t*t+third*t**3==v for t,v in zip((0,F(1,3),F(2,3),1),y))
    return a,sum(map(abs,(first,second,third)))
poly=[polynomial(y) for y in zip(*laws)]
assert all(a>u for a,u in poly)
C=sum(u*u/(8*(a-u)) for a,u in poly)
D=max(u/(2*(a-u)) for a,u in poly)
uniform=(C/(1-C),D*C/(3*(1-C)))
print("family coefficients upper trillionths",*[int(y*10**12)+1 for y in uniform])
for n in (20000,23000,24000):
    report("family "+str(n),bound(0,n,uniform))
assert bound(0,23000,uniform)>F(1,10)
assert last(full)>=5859
j,power=testpower(18200,686)
m=100000*q*q*F(4465,10000)**2
assert (m-18200)**2/(2*m)>8
assert F(27,10)**8>2500
assert power-F(1,2500)>F(95,100)
print("100000 pairs double click",j,int(power*10**6),int(power*10**6)+1)
