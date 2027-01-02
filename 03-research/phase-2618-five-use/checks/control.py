from fractions import Fraction as F
q=F(96,625)
c=F(625,1568)
def grid(n):
    for j in range(n):
        r=2*j+1
        a,b,d=4*n*n-r*r,4*n*r,4*n*n+r*r
        yield a,b,d
        yield -b,a,d
def envelope(z,w):
    x,y,A=z; u,v,B=w
    L=A*B
    d=25*L+2*x*B
    dot=x*u+y*v
    plus=x*u-y*v
    cross=x*v-y*u
    best=0
    for s in (-1,1):
        D=d+s*2*(A*u+dot)
        # B vector denominator 625 L
        bx=50*(L+x*B+s*A*u)+2*s*(plus+2*dot)
        by=50*(y*B+s*A*v)+2*s*(x*v+y*u)
        den=(25*D)**2-bx*bx-by*by
        # U=z versus U=1+w; triple term z*w, conj(z)*w, z*conj(w)
        N=-y*B+s*cross
        g=40000
        for px,py,n in [(25*x*B+s*plus,25*y*B+s*(x*v+y*u-2*cross),N),
                        (25*(L+s*A*u)+2*s*dot,25*s*A*v+2*s*cross,-N)]:
            num=(py*D+bx*n)**2+(px*D-by*n)**2
            div=D*D*den
            g=max(g,(62500000*num+div-1)//div)
        assert g<=730000
        best+=g*D
    return (best+2*d-1)//(2*d)
n=256
points=list(grid(n))
peak=max(envelope(z,w) for z in points for w in points)
print('third hit grid',len(points)**2,peak)
assert F(peak,100000)+F(60,n)<3
for k in range(400):
    D=F(8304,10000)+F(4,100)*F(k,100)**2
    b=F(8,100)*F(k+1,100)+F(384,10000)
    for i in range(5):
        P=i+F(48,100)
        N=i*(4-i)+F(24,100)
        assert (P+b*N/D)**2<30*(D*D-b*b)
for i in range(4):
    D,b=F(88,100),F(1,4)
    assert (i+F(24,100)+b*i*(3-i)/D)**2<15*(D*D-b*b)
print('last hit caps verified')
def future(x,y,same):
    # bounds after two signed hits with dot product in [x,y]
    d=1+F(2,25)*x
    top=1+F(2,25)*y
    b2=F(4,625)*(2+2*y)
    sine=1-max(x*x,y*y)
    P=2+2*y if same else 1-F(92,625)*sine/top**2
    G=P/(d*d-b2)
    W=F(0);V=F(0);U=F(0)
    out=[V]
    for j in range(3):
        V=(1-q)*V+q*max(0,G-c+W,U-c if same else 0)
        out.append(V)
        U=(1-q)*U+q*(15-c)+(q*q*(30-c) if j else 0)
        W=(1-q)*W+q*((8 if same else 3)-c)+(q*q*(30-c) if j else 0)
    return out
m=2000
best=[F(0)]*4
for same in (False,True):
    for k in range(m):
        x,y=F(k,m),F(k+1,m)
        h=future(x,y,same);g=future(-y,-x,same)
        r=0 if same else (1-x*x)/(1-F(4,625)*y*y)
        for j in range(4):
            bound=r+((1+F(2,25)*y)*h[j]+(1-F(2,25)*x)*g[j])/2
            best[j]=max(best[j],bound)
V=F(0)
for h in best:
    V=max(0,(1-q)*V+q*(h-c))
    print('one-hit continuation upper in millionths',int(V*10**6)+1)
    assert V<c
print('price lower in millionths',int(c*10**6))
