from fractions import Fraction as F
u=F(2,5)
j=u*u
def dist(v,t,x,y,L):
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
    if v==t:
        plus=c+L*j*v*t*y*y/2
        minus=c-L*j*v*t*y*y/2
        pm=sc+L*j*v*t*y*y/2
        sp=sc-L*j*v*t*y*y/2
        return [null,minus,sp]+[(s+plus)/2+i*L*(u-j*D)*v*y for i in (-1,1)]+[(pm+cr)/2+i*L*j*v*D*y for i in (-1,1)]
    return [null,c,sr]+[(s+r)/2+i*L*(u-j*C)*t*y for i in (-1,1)]+[(sc+cr)/2-i*L*j*t*C*y for i in (-1,1)]
def tables(eff,storage,L):
    global u,j
    u=eff*storage/2
    j=u*u
    ans=[]
    f=eff/2
    for v,t,p in [(1,1,f*f),(-f/(1-f),-f/(1-f),(1-f)**2),(1,-f/(1-f),2*f*(1-f))]:
        def sample(x,y):
            return dist(v,t,F(x),F(y),L)
        k=1 if v==t else 2
        for h,l,m,n,o in zip(sample(0,0),sample(1,0),sample(-1,0),sample(0,1),sample(0,-1)):
            ans.append((p*h,p*(l-m)/2,p*(n-o)/2,p*((l+m-2*h)+(n+o-2*h)/k)/4,k))
    return ans
eta=F(4,5)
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
N=50000
def moments(base,table):
    a=b=c=F(0)
    for (h,x,y,_,k),(p,l,r,q,_) in zip(base,table):
        w=(x*x+y*y/k)/h**2
        a+=w*p
        b+=w*q
        c+=(x*l+y*r/k)/h
    return a,b,c
def certificate(s,ds,L,dl):
    base=tables(eta,s,L)
    tx=sum(x*x/h for h,x,y,q,k in base)
    ty=sum(y*y/(k*h) for h,x,y,q,k in base)
    T=tx+ty
    assert moments(base,base)[0]==moments(base,base)[2]==T
    def grid(z):
        return [[moments(base,tables(eta+width*i,s+ds*k,z)) for k in range(3)] for i in range(5)]
    data=[grid(L),grid(L+dl)]
    def error(idx):
        ans=F(0)
        for layer in (0,1):
            rows=[coefficients([data[layer][i][k][idx]-(data[0][i][k][idx] if layer else 0) for k in range(3)]) for i in range(5)]
            ans+=sum(abs(x) for col in zip(*rows) for x in coefficients(col))
        return ans-abs(data[0][0][0][idx])
    a,b,c=map(error,range(3))
    assert c<T
    A=4*(T+a)/T**2
    B=4*(data[0][0][0][1]+b)/T**2-(1-c/T)**2+N*(c/T)**2
    return tx,ty,A,B,c/T,max(4*(x*x+y*y/k)/(p*p*T*T) for p,x,y,q,k in base)
def bare(x):
    f=eta/2
    for v,t,p in [(1,1,f*f),(-f/(1-f),-f/(1-f),(1-f)**2),(1,-f/(1-f),2*f*(1-f))]:
        A,B,C,D=1+v*x,1+t*x,1-v*x,1-t*x
        u=f*F(99,100)
        j=u*u
        sc,sr,cr=j*C*B/2,j*A*D/2,j*C*D
        s,c,r=u*(A+B)/2,u*C,u*D
        for z in (1-s-c-r+sc+sr+cr,s-sc-sr,c-sc-cr,r-sr-cr,sc,sr,cr):
            yield p*z
T=K=F(0)
for h,l,r in zip(bare(F(0)),bare(F(1)),bare(F(-1))):
    b=(l-r)/(2*h)
    z=(l+r)/(2*h)-1
    T+=h*b*b
    K+=h*(2*z-b*b)**2
R=F(17,100)
e=R*R/(1-R*R)
cap=T*(1+e/4)+R**2/8*(1+R**2)/(1-R)**4*((1+e)*K+(e+e*e)*4*T)+24/(N*R**2)
print('static center trace',T,'curvature',K)
assert 4/cap>F(419,100)
print('bare n risk > 4.19')
tx,ty,A,B,bias,maxsq=certificate(F(99,100),F(1,1000),F(99,100),F(1,1000))
assert A<F(3841,1000) and B<-F(348,1000)
assert maxsq<16 and bias<F(183,100000)
amplitude=F(21,10)
slope=F(1,20)
cycles=16
duty=F(14,1000)
switch=F(1,1000)
rate=F(1,100)
# alternating exponential enclosure for hold survival
x=(1-duty)*rate
assert 1-x>=F(989,1000) and 1-x+x*x/2<=F(991,1000)
epsilon=amplitude**3/(6*cycles**2)+slope/(4*cycles)+amplitude*switch
jump=amplitude*(duty+switch)
cost=epsilon**2+x*jump**2
fault=rate*(duty+switch)
shift=8*cost+(5+bias)*fault
intercept=A+32*cost+16*fault
radial=B+2*(1+bias)*shift+N*(2*bias*shift+shift**2)
assert intercept+max(0,radial)<F(393,100)<F(10125,2546)
print('mixed n risk < 3.93')
pi=F(22,7)
w=duty/(6*cycles)
speed=29000
slew=630000000
assert 4*pi/(3*w)<speed and 4*pi*pi/(3*w*w)<slew
assert switch>=2*F(speed,slew)
assert speed*(switch-F(speed,slew))>pi/2
assert 2*pi/3<amplitude
occupation=F(1,100)*(1+switch)
assert 1-occupation>=F(989,1000) and 1-occupation+occupation**2/2<=F(991,1000)
print('waiting pulses',6*cycles,'duty',duty,'pulse width',w)
