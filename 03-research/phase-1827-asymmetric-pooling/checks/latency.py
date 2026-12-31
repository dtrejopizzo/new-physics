from fractions import Fraction as F
u=F(2,5)
j=u*u
def dist(v,t,x,y,mix=True):
    # order mixed flags such that site two is negative. y scaled by sqrt(2) on mixed.
    A=1+v*x
    B=1+t*x
    C=1-v*x
    D=1-t*x
    s=u*(A+B)/2
    c=u*C
    r=u*D
    sc=j*C*B/2
    sr=j*A*D/2
    cr=j*C*D
    null=1-s-c-r+sc+sr+cr
    s,c,r=s-sc-sr,c-sc-cr,r-sr-cr
    if not mix:
        return [null,s,c,r,sc,sr,cr]
    if v==t:
        plus=c+j*v*t*y*y/2
        minus=c-j*v*t*y*y/2
        pm=sc+j*v*t*y*y/2
        sp=sc-j*v*t*y*y/2
        return [null,minus,sp]+[(s+plus)/2+i*(u-j*D)*v*y for i in (-1,1)]+[(pm+cr)/2+i*j*v*D*y for i in (-1,1)]
    return [null,c,sr]+[(s+r)/2+i*(u-j*C)*t*y for i in (-1,1)]+[(sc+cr)/2-i*j*t*C*y for i in (-1,1)]
def tables(eff,storage):
    global u,j
    u=eff*storage/2
    j=u*u
    ans=[]
    f=eff/2
    for v,t,p in [(1,1,f*f),(-f/(1-f),-f/(1-f),(1-f)**2),(1,-f/(1-f),2*f*(1-f))]:
        def sample(x,y):
            return dist(v,t,F(x),F(y))
        k=1 if v==t else 2
        for h,l,m,n,o in zip(sample(0,0),sample(1,0),sample(-1,0),sample(0,1),sample(0,-1)):
            ans.append((p*h,p*(l-m)/2,p*(n-o)/2,p*((l+m-2*h)+(n+o-2*h)/k)/4,k))
    return ans
eta=F(4,5)
def T(s):
    return sum((x*x+y*y/k)/h for h,x,y,q,k in tables(eta,s))
N=50000
def curvature(s):
    global u,j
    u=eta*s/2
    j=u*u
    f=eta/2
    total=F(0)
    for v,t,p in [(1,1,f*f),(-f/(1-f),-f/(1-f),(1-f)**2),(1,-f/(1-f),2*f*(1-f))]:
        def sample(x,y):
            return dist(v,t,F(x),F(y))
        k=1 if v==t else 2
        for h,l,m,n,o,z in zip(sample(0,0),sample(1,0),sample(-1,0),sample(0,1),sample(0,-1),sample(1,1)):
            x=(l-m)/(2*h)
            y=(n-o)/(2*h)
            a=(l+m)/(2*h)-1
            b=((n+o)/(2*h)-1)/k
            c=(z-l-n+h)/(2*h)
            total+=p*h*((2*a-x*x)**2+(2*b-y*y/k)**2+2*(2*c-x*y)**2/k)
    return total
def cap(s,R):
    v=T(s)
    e=R*R/(1-R*R)
    return v*(1+e/4)+R**2/8*(1+R**2)/(1-R)**4*((1+e)*curvature(s)+(e+e*e)*4*v)+24/(N*R**2)
s0=F(962,1000)
base=tables(eta,s0)
trace=T(s0)
def moments(e,s):
    a=b=c=F(0)
    for (h,x,y,_,k),(p,l,r,q,_) in zip(base,tables(e,s)):
        w=(x*x+y*y/k)/h**2
        a+=w*p
        b+=w*q
        c+=(x*l+y*r/k)/h
    return a,b,c
def coefficients(vals):
    out=[F(0)]*len(vals)
    p=[F(1)]
    for k in range(len(vals)):
        for i,c in enumerate(p):
            out[i]+=c*vals[0]
        vals=[b-a for a,b in zip(vals,vals[1:])]
        p=[(x-k*y)/(k+1) for x,y in zip([0]+p,p+[0])]
    return out
width=F(1,10000)
def bounds(ds):
    vals=[[moments(eta+width*i,s0+ds*k) for k in range(3)] for i in range(5)]
    def error(idx):
        rows=[coefficients([v[idx] for v in row]) for row in vals]
        return sum(abs(x) for col in zip(*rows) for x in coefficients(col))-abs(vals[0][0][idx])
    a,b,c=map(error,range(3))
    return (4*(trace+a)/trace**2,4*(vals[0][0][1]+b)/trace**2-(1-c/trace)**2+N*(c/trace)**2)
risk,radial=bounds(F(1,1000))
assert radial<0 and risk<F(3975,1000)<F(10125,2546)
print('survival [961,963]/1000: n risk < 3.975 and radial term < 0')
lo,hi=eta-width,eta+width
m=hi*(2-hi)+width**2
a=F(6,11)
b=1-a
upper=4*(a*a*hi*m+b*b*m*m)/eta**4
bias=(hi**2/eta**2-1)**2
assert N*bias<(a*a+b*b)*(lo/eta)**4 and upper<F(41,10)
print('independent n risk < 4.1')
s1=F(918,1000)
R=F(17,100)
lower=4/cap(s1,R)
assert lower>F(411,100)
print('survival <= 918/1000: n risk > 4.11')
# Bounds for -log(1-x)
for x,l,h in [(1-s0,F(3874,100000),F(3875,100000)),(1-s1,F(8555,100000),F(8556,100000))]:
    y=sum(x**i/i for i in range(1,7))
    assert l<y and y+x**7/(7*(1-x))<h
    print('loss exponent bracket',l,h)
