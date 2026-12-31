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
    # Half the trials pinch in each balanced imaginary plane.
    def avg(a,b,c):
        return L*a+(1-L)*(2*a+b+c)/4
    s,c,r=avg(s,c,r), (1-L)*(s-c)/4+c, (1-L)*(s-r)/4+r
    cr,sc,sr=avg(cr,sc,sr), (1-L)*(cr-sc)/4+sc, (1-L)*(cr-sr)/4+sr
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
def fisher(e,S,L,x):
    global u,j
    f=e/2
    u=f*S
    j=u*u
    a=b=c=d=F(0)
    for v,t,p in [(1,1,f*f),(-f/(1-f),-f/(1-f),(1-f)**2),(1,-f/(1-f),2*f*(1-f))]:
        k=1 if v==t else 2
        def law(X,Y,l=L):
            return dist(v,t,F(X),F(Y),l)
        def jac(X,Y):
            return list(zip(law(X,Y),
                    [(m-n)/2 for m,n in zip(law(X+1,Y),law(X-1,Y))],
                    [(m-n)/2 for m,n in zip(law(X,Y+1),law(X,Y-1))],
                    [m-n for m,n in zip(law(X,Y,1),law(X,Y,0))]))
        for X in (x,-x):
            for h,hx,hy,hl in jac(X,0):
                assert h>0
                a+=p*hx**2/h/4
                b+=p*hy**2/h/k/4
                c+=p*hx*hl/h*(X/x)/4
                d+=p*hl**2/h/4
        # y=physical coordinate / sqrt(k). Average both signs exactly.
        w=x*x/k
        for row in zip(jac(0,0),jac(0,1),jac(0,-1)):
            def parts(z,m,n):
                return z+w*((m+n)/2-z),(m-n)/2
            (h,g),dx,dy,dl=[parts(*col) for col in zip(*row)]
            den=h*h-w*g*g
            assert h>0 and den>0
            def even(pair):
                u0,u1=pair
                return ((u0*u0+w*u1*u1)*h-2*w*u0*u1*g)/den
            a+=p*even(dy)/k/2
            b+=p*even(dx)/2
            c+=p*x/k*((dy[0]*dl[1]+dy[1]*dl[0])*h-(dy[0]*dl[0]+w*dy[1]*dl[1])*g)/den/2
            d+=p*even(dl)/2
    return a,b,c,d
S=F(99,100)
L0=F(997,1000)
Lmin=F(994,1000)
tx,ty,A,B,bias,ms=certificate(S,F(1,1000),L0,1-L0)
assert A+max(0,B)<F(383,100)<F(10125,2546)
print('scaled disk risk below 3.83')
def at_null(L):
    z=tables(eta,S,L)
    return [row[0] for row in z]
null=at_null(1)
info=sum((x-y)**2/y for x,y in zip(at_null(0),null))
assert 0<info<F(1,100)
eps=N*(1-Lmin)**2*info
assert eps/(1-eps)<4*F(7,100)**2
print('null visibility information at one',info,'TV < 7/100')
# Direct conditional pair identity averaged over axis exchange and signs.
for v in (F(1),F(-2,3)):
    for a0,b0 in ((F(0),F(0)),(F(3,5),F(-4,5)),(F(1,3),F(1,4))):
        for L in (F(0),L0,F(1)):
            q=F(0)
            for X,Y in ((a0,b0),(-a0,-b0),(b0,-a0),(-b0,a0)):
                row=dist(v,v,X,Y,L)
                assert sum(row)==1 and min(row)>=0
                q+=row[2]/(8*j)
            assert q==(5-L)/16-(1+7*L)*v*v*(a0*a0+b0*b0)/32
print('pair identity checked')
a,b,c,d=fisher(eta,S,L0,F(1,2))
assert a*d>c*c and b>0
assert 1/a+1/b<F(351,100)
assert 1/(a-c*c/d)+1/b>F(629,100)
print('local trace known < 3.51 and unknown > 6.29')
u=eta*S/2
j=u*u
bound=(j/2)**2*F(2,3)*(1/(u-3*j/2)+2/j)
assert bound<F(2,25)
p=N*(1-Lmin)**2*bound
assert p<1 and p/(1-p)<4*F(21,100)**2
print('arbitrary passive storage basis null chi coefficient',bound,'TV < 21/100')
def peak(h,c):
    assert c<h<4*c
    return (h-c)**2*(F(4,9)/h+F(2,9)/c)
opt=peak(u-j,u-3*j/2)+peak(j,j/2)
p=N*(1-Lmin)**2*opt
assert opt<bound and p/(1-p)<4*F(17,100)**2
print('sharp center coefficient',opt,'TV < 17/100')
