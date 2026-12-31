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
for s,L,target in [(980,990,3967),(970,992,3940),(980,991,3897)]:
    tx,ty,A,B,bias,maxsq=certificate(F(s,1000),F(1,1000),F(1000+L,2000),F(1000-L,2000))
    assert A+max(B,0)<F(target,1000)<F(10125,2546)
    print('nominal survival',s,'minimum visibility',L,'(thousandths), n risk <',F(target,1000))
p=F(1,25000)
assert bias<F(33,10000) and maxsq<16
upper=F(3897,1000)+16*p+N*(10*F(33,10000)*p+25*p*p)
assert upper<F(10125,2546)
upper+=2*p*(5+F(33,10000))
assert upper<F(3967,1000)
print('pulse jump bound',upper)
x,y,*_=certificate(F(1),F(0),F(1),F(0))
assert x+y==F(30002,28125)
floor=2/x+2/(x+y)
assert floor>5
print('center trace pieces',x,y,'asymptotic lower',floor)
lo=eta-width
hi=eta+width
m=hi*(2-hi)+width**2
assert hi**4/2+2*hi**2-2*(2-eta)*lo**2-lo**4<0
assert (hi*m+m*m)/lo**4<F(207,50)
print('independent asymptotic upper < 4.14')
