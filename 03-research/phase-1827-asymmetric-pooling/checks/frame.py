from fractions import Fraction as F
def solve(y,real):
    def cost(t):
        c,d,e,v,w=t
        b=1-c
        return ((c+e)**2+(b+d)**2)/2+2*((c-w/2)**2+(b-v/2)**2)+real*((d+e)**2/2+2*((d-w/2)**2+(e-v/2)**2)+2*(v+w)**2)+(1-y)/y*(F(43,25)*b*b+F(68,25)*e*e+F(4,5)*e*w+F(113,75)*w*w)
    z=[F(0)]*5
    u=[[F(i==j) for j in range(5)] for i in range(5)]
    M=[[(cost([a+b for a,b in zip(x,y)])-cost(x)-cost(y)+cost(z))/2 for y in u]+[(cost([-a for a in x])-cost(x))/4] for x in u]
    for i in range(5):
        assert M[i][i]>0
        M[i]=[a/M[i][i] for a in M[i]]
        for j in range(5):
            if i!=j:M[j]=[a-M[j][i]*b for a,b in zip(M[j],M[i])]
    t=[r[-1] for r in M]
    c,d,e,v,w=t
    return t,cost(t)
def coeff(T,r):
    c,d,e,v,w=T
    b=1-c
    return (r*8*d*d-(1-r)*(2*d*d+2*v*v),
            r*8*e*e-(1-r)*(2*e*e+2*w*w),
            r*(4*d*e-8*(d*w+e*v)),
            r*(12*d*e+8*(d*w+e*v))-(1-r)*(4*d*e+4*v*w))
def terms(T):
    c,d,e,v,w=T
    b=1-c
    return 2*(c*e+b*d)-4*(c*w+b*v)
def raw(T,r,p,q,l,s):
    c,d,e,v,w=T
    b=1-c
    k=2*r
    A,B,C,D=coeff(T,r)
    base=(d*d+e*e+v*v+w*w)/2+r*((d+e)**2/2+2*((d-w/2)**2+(e-v/2)**2)+2*(v+w)**2)
    return (10*c*c*(F(1,4)-p*p)+b*b*(10+2*k*k*q*q)*(F(1,4)-q*q)-20*c*b*l*l+
            s*s*(base+A*p*p+B*q*q+C*p*q+D*l*l+terms(T)/2))
def act(x,i,create=False):
    if (x>>i)&1==create:return x,0
    return x^(1<<i),(-1)**bin(x%(1<<i)).count('1')
def audit(U,T,r):
    c,d,e,v,w=T
    a,b=U
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    assert dot(a,a)==dot(b,b)==1 and dot(a,b)==0
    p,q,l=dot(a[:2],a[:2])-F(1,2),dot(b[:2],b[:2])-F(1,2),dot(a[:2],b[:2])
    s=4*(a[0]*b[1]-a[1]*b[0])*(a[2]*b[3]-a[3]*b[2])
    assert s>=0
    W={0:F(1,8),3:F(1),12:F(1),**{1<<i:F(1,4) for i in range(4)}}
    G={}
    def add(x,y,t):
        if not t:return
        if x>y and y in W:x,y,t=y,x,t*(2*r-1)
        if x==y and not r:return
        G[x,y]=G.get((x,y),0)+t
    for u,C,D,V in zip(U,[c,1-c],[d,e],[v,w]):
        for i in range(4):
            A=3 if i<2 else 12
            sign=1 if i<2 else 2*r-1
            j=i%2
            tilt=1+(2*q*r*(1 if i<2 else -1) if u is b else 0)
            # C acts on the other intact input, D on the same one.
            for x,y,t in [(15-A,A^(1<<i),C*tilt*(1 if i>=2 else 2*r-1)*(-1)**j),
                          (A,A^(1<<i),D*s*sign*(-1)**j),(1<<i,0,V*s*sign/2)]:
                for h,f in enumerate(u):
                    z,m=act(y,h,True)
                    add(x,z,t*m*u[i]*f)
                    z,m=act(x,h)
                    add(z,y,-t*m*u[i]*f)
    assert G.pop((3,12))==1+4*r*(1-c)*q*q
    value=sum(t*t/(W[x]+(W.get(y,0) if x!=y else 0)) for (x,y),t in G.items())
    assert value==raw(T,r,p,q,l,s),(value,raw(T,r,p,q,l,s),p,q,l,s,r)
def frames():
    for x,y in [(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(0),F(1))]:
        for u,v in [(F(4,5),F(3,5)),(F(12,13),F(5,13)),(F(1),F(0))]:
            for a,b in [(F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),-F(12,13))]:
                yield [[a*x,b*u,a*y,b*v],[-b*x,a*u,-b*y,a*v]]
for r in (0,1):
    T,C=solve(F(1,2),r)
    for U in frames():audit(U,T,r)
print("54 signed frame checks")
def price(d,v):
    return F(68,25)*d*d+F(4,5)*d*v+F(113,75)*v*v
def bound():
    mean=P=Q=L=U=V=0
    for r in (0,1):
        T,C=solve(F(1,2),r)
        c,d,e,v,w=T
        b=1-c
        R=F(43,25)
        gap=F(5,2)*(c*c+b*b)+R*b*b-C
        assert gap>0 and -terms(T)/4==gap
        A,B,H,J=coeff(T,r)
        den=(1+2*C)**2
        mean+=C/(1+2*C)
        P+=(4*gap-10*c*c+max(0,A+abs(H)/2))/den
        Q+=(4*gap-10*b*b+max(0,B+abs(H)/2)+r*((2+12*R)*b*b-8*C*b))/den
        L+=(8*gap-20*c*b+max(0,J))/den
        U+=(R*c*c+price(d,v))/den
        V+=(R*b*b*(1+3*r)+price(e,w))/den
    assert max(P,Q,L)<0
    assert P<-F(1295,10000) and Q<-F(470,10000) and L<-F(212,10000)
    print("mean",mean,"slack per p^2,q^2,l^2 exceeds",*(-int(x*10000) for x in (P,Q,L)),"/10000")
    assert mean<F(693,1000)
    print("lift coefficients",int(1000*U)+1,int(1000*V)+1,"/1000")
    return mean,U,V
mean,U,V=bound()
assert U<F(350,1000) and V<F(129,1000)
edge=mean+U/F(499)+V*F(2,499)
assert edge<F(5,18)*(4-F(1503,1000))
print("box margin",F(5,18)*(4-F(1503,1000))-edge)
y=F(3,10)
trial=sum(C/(1+2*C) for _,C in (solve(y,r) for r in (0,1)))
assert trial>F(5,18)*(3-y)
print("balanced relaxation obstruction",trial)
def primal(y,r):
    def quadratic(t):
        b,c,a,d,f,h=(t+[F(0)]*4)[:6]
        # c=c2, d=d1, h=d2, c1=h-a, e1=f-d, e2=b+c
        l,z,u=d-a-c,(f-h-b-c)/2,f-d-b-h+a
        D,V,K=F(68,25),F(113,75),F(2,5)
        return (b*b+c*c+(h-a)**2+a*a+((f-d)**2+(b+c)**2+d*d+h*h)/4+f*f/16+
                y/(2*(1-y))*((V*l*l-2*K*l*z+D*z*z)/(D*V-K*K)+u*u/F(43,25)))
    n=6 if r else 2
    U=[[F(i==j) for i in range(n)] for j in range(n)]
    M=[[(quadratic([a+b for a,b in zip(i,j)])-quadratic(i)-quadratic(j))/2 for j in U]+[i[0]] for i in U]
    for i in range(n):
        assert M[i][i]>0
        M[i]=[x/M[i][i] for x in M[i]]
        for j in range(n):
            if j!=i:M[j]=[x-M[j][i]*z for x,z in zip(M[j],M[i])]
    return M[0][-1]
for y in [F(1,2),F(3,10)]:
    for r in (0,1):
        T,C=solve(y,r)
        assert primal(y,r)==2*C/(1+2*C)
print("four primal-dual equalities OK")
