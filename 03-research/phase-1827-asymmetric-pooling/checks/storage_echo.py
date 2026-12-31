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
# Equal and unequal shared weights. Units of 1/25.
def one(a):
    h=F(6)
    C=2+4*a
    x=(4+2*a,6-2*a)
    y=(-C,4*a)
    return sum((C*z-h*w)**2 for z,w in zip(x,y))-4*a*h*h*h*C
def L(a):
    return 8+(2+4*a)+(4+2*a)**2/6+(4*(1-a))**2/(6-4*a)+(2*(1-a))**2/3
for i in range(5):
    a=F(i,4)
    assert one(a)==(1-a)**2*(544+1024*a+128*a*a)
assert (L(F(0))+L(F(1)))*2/75==F(44,45)
assert 4*L(F(1,2))/75==F(14,15)
print('fixed basis trace maximum 44/45, balanced 14/15')
tx,ty,A,B,bias,maxsq=certificate(F(99,100),F(1,1000),F(1),F(0))
assert A<F(381,100) and B<0 and bias<F(15,10000) and maxsq<16
d=F(9,1000)
delta=8*d*d
cap=A+32*d*d+2*delta*(1+bias)+N*(2*delta*bias+delta**2)
assert cap<F(395,100)<F(10125,2546)
print('echo scaled risk cap',cap)
R=6
assert F(1,6*R**2)+F(1,20*4*R)+F(1,500)<d
print('dimensionless slot witness',R,'cycles')
target=F(30002,28125)
static=F(44,45)
needed=(target-static)/(2*F(901,1125)-static)
print('necessary no-jump fraction to match HF',needed)
pi_up=F(22,7)
omega=1200
slew=2000000
slot=F(1,500)
assert 4*pi_up*36/3<omega and 4*pi_up**2*36**2/3<slew
assert 2*F(omega,slew)<slot and omega*(slot-F(omega,slew))>pi_up/2
print('speed and slew upper budgets verified')
